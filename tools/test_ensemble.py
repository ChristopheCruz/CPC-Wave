"""test_ensemble.py : toute la chaîne.  Des octets MIDI entrent dans le vrai programme du Pro
Micro (.hex, dans un ATmega32U4 simulé) ; il parle par BUSY et STROBE au vrai programme du CPC,
lu sur la disquette ; la puce sonore reçoit ses points.

    parties        un jeu au hasard, jusqu'à 400 notes par minute : accords, trilles, molettes,
                   pédale, programmes, horloge MIDI mêlée au reste
    plaqués        trois à huit touches enfoncées d'un coup : la dernière joue, et elle seule l'arrête
    accords        les sons à accords : chaque touche arrive, dans l'ordre, et les trois voix suivent le modèle
    programmes     un changement de son et un accord dans le même souffle, d'un genre à l'autre
    débranché      le Pro Micro perd son alimentation en plein jeu, puis la retrouve
    sans clavier   il joue do mi sol tout seul : de quoi vérifier le montage

    AVR8JS=... RASM=... python tools/test_ensemble.py [nom d'un essai...]     (après build.sh)
"""
import os
import random
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import banc  # noqa: E402
import banques as B  # noqa: E402
import promicro as P  # noqa: E402
import test_accords  # noqa: E402
import test_disque  # noqa: E402
import test_ecran  # noqa: E402
import test_liaison  # noqa: E402
import test_moteur  # noqa: E402

MS = 1000


class Ensemble:
    def __init__(self, allume=0.0, controler=True):
        """allume : combien de temps le Pro Micro a tourné avant le programme du CPC (µs)"""
        code = banc.assembler()
        cpc = test_disque.charger()
        test_disque.demarrer(cpc, code[1]["MOTEUR"])
        self.b = b = banc.Banc(code, controler, cpc=cpc)
        b.pm = self.pm = P.ProMicro()
        self.t0 = cpc.t - allume                       # le temps du Pro Micro commence là
        c = b.c
        c.pro_micro = lambda z: self.pm.impulsion(z.t + 3 - self.t0)
        c.ligne_busy = lambda t: self.pm.busy(t + 2 - self.t0)
        self.departs = []                              # (instant, note, son)
        ancien = b._depart

        def depart():
            ancien()
            self.departs.append((c.t, b.v("v_note"), b.v("son")))
        b.arrets[b.sym["M_DEP1"]] = depart

    def midi(self, t, octets):
        return self.pm.midi(t - self.t0, octets) + self.t0

    def relie(self, limite=700 * MS):
        t = self.b.c.t
        while not self.b.v("lien_ok"):
            self.b.jouer(self.b.c.t + 500)
            assert self.b.c.t < t + limite, "pas reconnu"
        return (self.b.c.t - t) / MS


def partie(graine, vite, duree=3e6):
    rng = random.Random(graine)
    e = Ensemble(allume=rng.uniform(20, 900) * MS)
    b, voix = e.b, test_liaison.Voix()
    lien = e.relie()
    t = e.midi(b.c.t + 1 * MS, (0x90, 60, 100))        # (que chaque cadre de l'écran soit tracé en entier)
    b.jouer(t + 900 * MS)
    b.jouer(e.midi(b.c.t + 1 * MS, (0x80, 60, 0)) + 100 * MS)
    e.departs.clear()
    base = b.c.t + 10 * MS
    J = [(base + a, base + z, m, o) for a, z, m, o in test_liaison.jeu(rng, duree, vite)]
    for a, _, _, o in J:
        e.midi(a, o)
    b.jouer(J[-1][1] + 400 * MS)
    demandes = []                                      # (instant où la note est connue, note)
    for _, z, m, _ in J:
        if voix.message(*(list(m) + [0])[:3]) == "note":
            demandes.append((z, m[1]))
    # chaque départ est la note la plus récente ; une note sans départ a été dépassée aussitôt
    retards, k, avant = [], 0, None
    for t, n, son in e.departs:
        ici = [j for j in range(k, len(demandes)) if demandes[j][0] < t - 5 * MS and demandes[j][1] == n]
        if ici:
            for j in range(k, ici[-1]):
                assert demandes[j + 1][0] - demandes[j][0] < 32 * MS, ("note oubliée", demandes[j])
            retards.append((t - demandes[ici[-1]][0]) / MS)
            k = ici[-1] + 1
        else:                                          # (un changement de son relance la note tenue)
            assert son != avant, ("note inventée", t - base, n)
        avant = son
    assert k == len(demandes), ("la dernière note n'est pas partie", k, len(demandes))
    # au bout du compte : même note, même touche, mêmes réglages
    assert bool(b.v("porte")) == bool(voix.porte) and b.v("note") == voix.note, (b.v("porte"), voix.porte, b.v("note"), voix.note)
    for r, v in voix.reglages.items():
        assert b.c.mem[b.sym["CTL"] + r] == v, ("réglage", r)
    if 2 in voix.reglages:
        assert b.v("son") == voix.reglages[2] & 127
    test_moteur.verifier(b)
    test_ecran.comparer(b)
    retards.sort()
    return ("%3d notes (une toutes les %5.1f ms), %3d parties, les autres dépassées aussitôt ; de la touche au son %.1f ms, 9 fois sur 10 "
            "sous %.1f, au pire %.1f ; reconnu en %.0f ms" % (len(demandes), vite / 1000 + .5, len(retards), retards[len(retards) // 2] + .96,
                                                             retards[len(retards) * 9 // 10] + .96, retards[-1] + .96, lien))


def plaques(graine, fois=40):
    """Jusqu'à huit notes pendant un seul échange : le compteur de la liaison (deux bits) a fait le tour."""
    rng = random.Random(graine)
    e = Ensemble()
    b = e.b
    e.relie()
    for k in range(fois):
        notes = rng.sample(range(36, 97), rng.randrange(3, 9))
        octets = [0x90] + [x for n in notes for x in (n, 100)]            # (statut implicite : deux octets par note)
        t = e.midi(b.c.t + rng.uniform(1, 9) * MS, octets)
        b.jouer(t + 45 * MS)
        assert b.v("porte") and b.v("v_note") == notes[-1] == e.departs[-1][1], (k, notes, b.v("v_note"), e.departs[-1])
        for n in notes[:-1]:
            t = e.midi(b.c.t, (0x80, n, 0))
            b.jouer(t)
        assert b.v("porte"), (k, "arrêtée par une autre touche")
        t = e.midi(b.c.t + 1 * MS, (0x80, notes[-1], 0))
        b.jouer(t + 40 * MS)
        assert not b.v("porte"), (k, "pas relâchée")
    test_moteur.verifier(b)
    return "%d accords de trois à huit touches : la dernière enfoncée joue, elle seule arrête le son" % fois


class Accords(Ensemble):
    """La même chaîne, avec le modèle des trois voix ; et ce que le programme du CPC a compris de chaque touche."""
    def __init__(self, *a):
        super().__init__(*a)
        self.dites, self.programmes = [], []
        self.suivi = test_accords.Suivi(self.b)
        suite = self.b.arrets[self.b.sym["M_TOUCHE"]]

        def touche():
            de = self.b.c.m.de
            n, d = de & 255, de >> 8
            self.dites.append((self.b.c.t, (n, 0, 0) if d == 64 else ("tout",) if d == 65 else (n, 1, d - 32)))
            suite()
        self.b.arrets[self.b.sym["M_TOUCHE"]] = touche

    def suivre(self, fin):
        """Joue jusque-là ; -> quand chaque voix s'est mise à sonner."""
        k0 = len(self.b.puce)
        self.b.jouer(fin)
        return self.b.puce[k0:]

    def verifier(self):
        test_accords.verifier(self.b)
        assert not self.b.erreurs, self.b.erreurs[:3]


def accords(graine, vite, duree=2.5e6):
    rng = random.Random(3000 + graine)
    e = Accords(rng.uniform(20, 900) * MS)
    b, modele = e.b, test_liaison.Touches()
    e.relie()
    b.jouer(e.midi(b.c.t + 1 * MS, (0xC0, 96)) + 100 * MS)             # (le son le plus simple : attaque immédiate)
    assert b.v("poly") and b.v("son") == 96
    e.dites.clear()
    base = b.c.t + 10 * MS
    J = [(base + a, base + z, m, o) for a, z, m, o in test_liaison.jeu(rng, duree, vite) if m[0] != 0xC0]
    for a, _, _, o in J:
        e.midi(a, o)
    connues = {}
    for _, z, m, _ in J:
        modele.message(*m)
        if m[0] == 0x90 and m[-1]:
            connues.setdefault((m[1], m[2] >> 2), []).append(z)
    b.jouer(J[-1][1] + 500 * MS)
    faux = test_liaison.suivre(modele.ordre, [x for _, x in e.dites])
    assert faux is None, faux
    assert test_accords.muette(b) and not modele.sonne
    retards = sorted((t - connues[x[0], x[2]].pop(0)) / MS for t, x in e.dites if x[1])
    e.verifier()
    return "%3d touches (une toutes les %4.1f ms), toutes jouées dans l'ordre ; de la touche à la voix %.1f ms, 9 fois sur 10 sous %.1f, au pire %.1f" % (
        len(retards), vite / 1000 + .5, retards[len(retards) // 2], retards[len(retards) * 9 // 10], retards[-1])


def programmes(graine):
    """Les 128 programmes au hasard, chacun suivi d'un accord dans le même envoi MIDI."""
    rng = random.Random(4000 + graine)
    e, n = Accords(), [0, 0]
    b = e.b
    e.relie()
    ctl, veille = b.sym["CTL"] + 2, b.sym["VEILLE"]

    def aveugle():                                     # une fois sur deux, le pire : l'échange suivant serait « à l'aveugle »
        if k % 2 and b.c.mem[ctl] != b.v("son"):
            b.c.mem[veille] = 2
    b.arrets[b.sym["M_CTL"]] = aveugle
    genres = [bool(s.get("accords")) for s in B.tous()]
    for k in range(26):
        genre = rng.random() < .55
        prog = rng.choice([i for i in range(128) if genres[i] == genre])
        notes = rng.sample(range(40, 90), 3)
        e.dites.clear(), e.departs.clear()
        t = e.midi(b.c.t + rng.uniform(1, 12) * MS, [0xC0, prog, 0x90] + [x for n_ in notes for x in (n_, 100)])
        b.jouer(t + 90 * MS)
        assert b.v("son") == prog and bool(b.v("poly")) == genres[prog], (k, prog, b.v("son"))
        if genres[prog]:
            assert [x for _, x in e.dites if x[0] != "tout"] == [(x, 1, 25) for x in notes], (k, prog, notes, e.dites)
            assert {v["note"] for v in b.suivi_voix() if v["et"] in (1, 2)} == set(notes)
        else:
            assert b.v("porte") and b.v("v_note") == notes[-1] == e.departs[-1][1], (k, prog, notes, e.departs)
        n[genres[prog]] += 1
        t = e.midi(b.c.t, [0x90] + [x for n_ in notes for x in (n_, 0)])
        b.jouer(t + 50 * MS)
        assert not b.v("porte") and not any(v["et"] in (1, 2) for v in b.suivi_voix()), (k, prog)
    e.verifier()
    return "%d changements de son suivis aussitôt d'un accord (%d à accords) : rien de perdu" % (sum(n), n[1])


def debranche():
    e = Ensemble()
    b = e.b
    e.relie()
    t = e.midi(b.c.t + 1 * MS, (0x90, 48, 100))
    b.jouer(t + 300 * MS)
    assert e.departs[-1][1] == 48
    e.pm.rebrancher()                                  # il redémarre : il a tout oublié, et parle comme à MIDITEST
    t = b.c.t
    b.jouer(t + 900 * MS)
    assert not b.v("porte"), "la note d'avant reste tenue"
    r = []
    for note in (55, 60, 64):
        t = e.midi(b.c.t + 1 * MS, (0x90, note, 90))
        b.jouer(t + 60 * MS)
        r.append(e.departs[-1][1])
        t = e.midi(b.c.t + 1 * MS, (0x80, note, 0))
        b.jouer(t + 60 * MS)
        assert not b.v("porte")
    assert r == [55, 60, 64] and b.v("lien_ok"), r
    test_moteur.verifier(b)
    b.jouer(e.midi(b.c.t + 1 * MS, (0xC0, 100)) + 100 * MS)           # la même chose sur un accord
    e.midi(b.c.t + 1 * MS, (0x90, 48, 100, 52, 100, 55, 100))
    b.jouer(b.c.t + 100 * MS)
    voix = lambda: [x for x in (b.c.mem[test_accords.A.VOIX + 32 * k + 1] for k in range(3)) if x in (1, 2)]     # noqa: E731
    assert len(voix()) == 3
    e.pm.rebrancher()
    b.jouer(b.c.t + 900 * MS)
    assert not voix(), "l'accord d'avant reste tenu"
    e.midi(b.c.t + 1 * MS, (0x90, 50, 100, 53, 100))
    b.jouer(b.c.t + 60 * MS)
    assert len(voix()) == 2
    return "Pro Micro coupé en plein jeu puis rallumé, sur une note et sur un accord : reconnu, les notes suivantes passent"


def sans_clavier():
    e = Ensemble()
    e.b.jouer(e.b.c.t + 2200 * MS)
    assert [n for _, n, _ in e.departs] == [60, 64, 67], e.departs
    test_moteur.verifier(e.b)
    return "do mi sol tout seul"


ESSAIS = dict([("partie %d" % g, lambda g=g, v=v: partie(g, v)) for g, v in enumerate((8000, 8000, 8000, 2000, 2000, 30000, 30000, 80000, 80000, 15000))]
              + [("plaqués %d" % g, lambda g=g: plaques(g)) for g in range(2)] + [("débranché", debranche), ("sans clavier", sans_clavier)]
              + [("accords %d" % g, lambda g=g, v=v: accords(g, v)) for g, v in enumerate((8000, 8000, 3000, 30000, 80000))]
              + [("programmes %d" % g, lambda g=g: programmes(g)) for g in range(2)])


def lancer(nom):
    t = time.time()
    try:
        return nom, True, ESSAIS[nom](), time.time() - t
    except Exception as e:                             # noqa: BLE001
        import traceback
        return nom, False, "".join(traceback.format_exception(e)[-3:]).strip(), time.time() - t


if __name__ == "__main__":
    noms = [n for n in ESSAIS if not sys.argv[1:] or any(n == a or n.startswith(a + " ") for a in sys.argv[1:])]
    bons = 0
    with Pool(min(12, len(noms))) as p:
        for nom, bon, texte, duree in p.imap_unordered(lancer, noms, chunksize=1):
            bons += bon
            print("%-5s %-12s %s (%.0f s)" % ("OK" if bon else "FAUTE", nom, texte, duree), flush=True)
    print("%d essais sur %d" % (bons, len(noms)))
    sys.exit(bons != len(noms))
