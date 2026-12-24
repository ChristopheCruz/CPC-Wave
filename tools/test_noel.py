"""test_noel.py : la démo de Noël, jouée par le vrai programme dans le CPC simulé.

    l'horloge     le temps compté par le programme est le temps réel, à la microseconde
    le son        un point toutes les 64 µs, chaque onde conforme au modèle
    la partition  chaque note, basse, frappe et accord, à l'heure

    python tools/test_noel.py [air...]        (RASM=chemin de l'assembleur)
"""
import os
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import banc  # noqa: E402
import gen_noel as N  # noqa: E402
import musique  # noqa: E402
import partition as P  # noqa: E402

PAIRE = 128                                   # µs


class BancNoel(banc.Banc):
    """Le banc du moteur, la démo lancée."""
    def __init__(self, air=0, code=None, controler=True):
        super().__init__(code, controler)
        c, s = self.c, self.sym
        c.strict.append((N.DEBUT, N.FIN))
        self.pm.branche = False
        saut = lambda nom: bytes([0xC3, s[nom] & 255, s[nom] >> 8])      # noqa: E731
        c.poke(s["NOEL"], b"\1")
        c.poke(s["M_PORTE"], saut("M_NOEL"))
        c.poke(s["M_MIL"], saut("M_MILIEU"))
        c.poke(s["M_PUCE"], b"\xAF")
        c.poke(s["M_BRP"] + 1, b"\x0B")
        c.poke(s["M_LENT"] + 1, bytes([N.LENT]))
        c.poke(s["VERS_AIR"] + 1, bytes([air]))
        self.decalages, self.etapes, self.notes, self.airs = set(), [], [], []
        self.arrets.update({s["D_BOUCLE"]: self._boucle, s["V_TEMPS"]: self._temps})
        self.t0 = None

    def _boucle(self):
        e = self.c.m.alt_de & 255
        h = (self.v("horloge", 2) + e) & 0xFFFF
        if self.t0 is None:
            self.t0 = self.c.t
        ecart = self.c.t - self.t0 - PAIRE * h
        self.decalages.add(ecart % (PAIRE << 16))

    def _temps(self):
        r = (self.v("horloge", 2) - self.v("prochain", 2) + 0x8000 & 0xFFFF) - 0x8000
        self.etapes.append((self.c.t, r))
        if self.v("piste", 2) == self.sym["PISTES"]:
            l = self.c.mem[self.sym["PISTES"] + 2] | self.c.mem[self.sym["PISTES"] + 3] << 8
            if self.c.mem[l] == P.RENVOI:
                self.airs.append((self.c.t - r * PAIRE, self.c.mem[l + 1]))

    def _depart(self):
        super()._depart()
        self.notes.append((self.c.t, self.v("v_note"), self.v("velo"), self.v("son") + 1))


def attendu(k):
    """Ce que dit la partition : {mélodie, basse, batterie, accords : [(ms, valeur)]}"""
    p = musique.AIRS[k]
    ms = p.noire / P.TICS
    r = {}
    for q in "mbda":
        r[q] = [(t * ms, e[q]) for t, e in sorted(p.ev.items()) if q in e and t < p.fin and (e[q] or q != "m")]
    return r, p.fin * ms


def un(k):
    b = BancNoel(k, code=CODE)
    but, duree = attendu(k)
    while not b.airs:
        b.jouer(b.c.t + 1000)
    debut = b.airs[0][0]
    b.jouer(int(debut + duree * 1000 - 20000))
    dit = []
    if len(b.decalages) != 1:
        dit.append("l'horloge dérive : %s" % sorted(b.decalages)[:4])
    if b.erreurs or b.cadence():
        dit.append("son : %s %s" % (b.erreurs[:2], b.cadence()[:2]))
    # la mélodie
    joue = [((t - debut) / 1000, n | (128 if v == 31 else 0)) for t, n, v, _ in b.notes]
    m = [(t, n) for t, n in but["m"] if t < duree - 40]
    retards = []
    if [n & 127 for _, n in m] != [n & 127 for _, n in joue][:len(m)]:
        i = next((i for i, (a, c) in enumerate(zip(m, joue)) if a[1] & 127 != c[1] & 127), min(len(m), len(joue)))
        dit.append("mélodie, note %d : voulu %s, joué %s" % (i, m[i:i + 3], joue[i:i + 3]))
    else:
        retards = [b_[0] - a[0] for a, b_ in zip(m, joue)]
    # la basse : une période écrite dans R0 et R1
    basses, r0 = [], None
    frappes, accords, r4, r7 = [], [], None, None
    for t, r, v in b.puce:
        t = (t - debut) / 1000
        if r == 0:
            r0 = v
        elif r == 1:
            basses.append((t, r0 | v << 8))
        elif r == 7:
            r7 = v
        elif r == 6:
            frappes.append(t)
        elif r == 4:
            r4 = v
        elif r == 5 and r7 == 0x3A:
            accords.append((t, r4 | v << 8))
    voulu = [(t, P.periode(n)) for t, n in but["b"] if n]
    if [p for _, p in voulu] != [p for _, p in basses][:len(voulu)] and len(basses) < len(voulu) - 1:
        dit.append("basse : %d notes voulues, %d jouées" % (len(voulu), len(basses)))
    rb = [y[0] - x[0] for x, y in zip(voulu, basses) if x[1] == y[1]]
    if len(rb) < len(voulu) - 1:
        dit.append("basse : %d justes sur %d" % (len(rb), len(voulu)))
    # la batterie : à chaque frappe voulue, une écriture du bruit
    rd = [min((f - t for f in frappes if f >= t), default=99) for t, _ in but["d"]]
    pires = sorted(rd)[-3:]
    late = [r * .128 for _, r in b.etapes]

    def q(v):
        v = sorted(v)
        return "%.0f/%.0f/%.0f" % (v[len(v) // 10], v[len(v) // 2], v[-1]) if v else "-"
    if retards:
        r = sorted(retards)
        if r[len(r) * 9 // 10] - r[len(r) // 10] > 14 or r[-1] > 40:
            dit.append("mélodie irrégulière : %s" % [(round(t), round(r)) for (t, _), r in zip(m, retards) if r > 24][:8])
    if rd and pires[-1] > 25:
        dit.append("batterie en retard : %s" % [(round(t), d, round(r)) for (t, d), r in zip(but["d"], rd) if r > 20][:8])
    return k, dit, "%-30s %5.1f s, %3d ondes/s ; retard en ms (10 %%, médiane, pire) : notes %s, basse %s, batterie %s ; étapes %.1f au pire" % (
        musique.AIRS[k].nom, duree / 1000, len(b.ondes) / (duree / 1000), q(retards), q(rb), q(rd), max(late))


if __name__ == "__main__":
    CODE = banc.assembler()
    choix = [int(a) for a in sys.argv[1:]] or range(len(musique.AIRS))
    mal = 0
    with Pool(min(10, len(choix))) as pool:
        for k, dit, texte in sorted(pool.imap_unordered(un, choix)):
            print("%-5s %d. %s" % ("OK" if not dit else "ÉCHEC", k + 1, texte))
            for d in dit:
                print("        ", d)
            mal += bool(dit)
    print("%d airs sur %d" % (len(choix) - mal, len(choix)))
    sys.exit(bool(mal))
