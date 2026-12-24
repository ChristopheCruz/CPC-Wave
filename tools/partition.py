"""partition.py : l'écriture musicale de la démo (tools/gen_noel.py la joue).

Quatre voix, plus des réglages :
    mélodie    le synthé (voie B de la puce) : ses 16 sons, ses molettes, son filtre
    basse      un carré, voie A
    batterie   voie C ; et quand elle se tait :
    accords    trois ou quatre notes jouées à tour de rôle, très vite (voie C)

Le temps s'écrit en tics : 12 par noire.  Les notes : « B4q » = si 4, une noire.
    w h q e s t    ronde, blanche, noire, croche, double croche, croche de triolet
    .              pointée (B4q.)          -q    un silence
    '              piquée : relâchée à la moitié      _   liée à la suivante
    >              accentuée
"""
import re

TICS = 12
VALEURS = dict(w=48, h=24, q=12, e=6, s=3, t=4, x=2)
NOTES = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
PAIRE_MS = 0.128                              # l'unité de temps de la démo

# --- ce que jouent les voies A et C ------------------------------------------------------------
PLUS_GRAVE, PLUS_AIGUE = 24, 103              # notes de la table des périodes
ACCORD_0 = 47                                 # un demi-ton sous la plus grave racine d'un accord
OU_ECARTS = 2 + 2 * (PLUS_AIGUE - PLUS_GRAVE + 1)      # dans la même page : les accords, les frappes
OU_FRAPPES = OU_ECARTS + 32
SORTES = {"": (0, 4, 7, 12), "m": (0, 3, 7, 12), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10), "4": (0, 5, 7, 12), "5": (0, 7, 12, 7),
          "1": (0, 0, 0, 0), "8": (24, 24, 24, 24)}
RANG_SORTE = {n: i for i, n in enumerate(SORTES)}


def periode(note):
    return int(round(62500 / (440 * 2 ** ((note - 69) / 12))))


def offset_note(note):
    """La place d'une note dans la page des périodes."""
    assert PLUS_GRAVE <= note <= PLUS_AIGUE, note
    return 2 + 2 * (note - PLUS_GRAVE)


def ton(f):
    """Une fréquence -> l'octet des tables de batterie : la période, ou 128 + sa valeur / 16."""
    p = 62500 / f
    return int(round(p)) if p < 127.5 else 128 + min(127, int(round(p / 16)))


def coup(volumes, tons=None, bruits=None, lent=False):
    """Une frappe : (volume et mélangeur, hauteur, bruit) toutes les 8 ms (33 ms : lent)."""
    r, n = [len(volumes) | lent << 7], len(volumes)
    for i, v in enumerate(volumes):
        f = tons[min(i, len(tons) - 1)] if tons else None
        b = bruits[min(i, len(bruits) - 1)] if bruits else None
        r += [v | (f is None) << 6 | (b is None) << 5, ton(f) if f else 0, b or 0]
    return r


GROSSE = [225, 160, 119, 90, 74, 63, 57, 52, 50, 48, 47]
FRAPPES = {
    "K": coup([15, 15, 15, 14, 13, 12, 11, 9, 7, 4], GROSSE, [6, None]),                      # grosse caisse
    "S": coup([15, 14, 13, 12, 11, 10, 9, 8, 7, 5, 4, 3, 2, 1], [230, 185, None], [12, 9, 8, 7, 6]),   # caisse claire
    "h": coup([9, 6, 3, 1], None, [1]),                                                       # charleston fermé
    "o": coup([10, 9, 9, 8, 8, 7, 6, 6, 5, 4, 3, 2, 1], None, [1, 2]),                        # charleston ouvert
    "g": coup([8, 5, 9, 7, 5, 4, 2, 1], None, [2, 1]),                                        # grelots
    "c": coup([13, 5, 12, 4, 13, 11, 9, 8, 6, 5, 3, 2, 1], None, [5]),                        # mains
    "T": coup([14, 14, 13, 12, 11, 10, 8, 6, 4, 2], [330, 270, 225, 190, 165, 150, 140, 130], [9, None]),   # tom aigu
    "t": coup([15, 14, 13, 13, 12, 11, 9, 7, 5, 3], [210, 170, 140, 118, 102, 92, 85, 80], [9, None]),      # tom grave
    "C": coup([14, 13, 12, 11, 11, 10, 9, 9, 8, 8, 7, 7, 6, 6, 5, 5, 4, 4, 3, 3, 2, 2, 1, 1], None, [3, 4, 5], lent=True),   # cymbale
    "R": coup([2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14], None,
              list(range(28, 4, -1)), lent=True),                                             # montée
    "H": coup([5, 8, 10, 10, 9, 7, 5, 3, 1], None, [7, 6, 5]),                                # le souffle de « ho »
    "V": coup([2, 3, 4, 5, 6, 7, 7, 8, 8, 7, 7, 6, 5, 5, 4, 3, 3, 2, 2, 1], None, [24, 22, 20, 18, 17, 16, 17, 18, 20, 22, 24], lent=True),     # vent
}
RANG_FRAPPE = {n: i for i, n in enumerate(FRAPPES)}
NB_DEFAUTS = 8                                # réglages remis à zéro au début d'un air
CASES = 32                                    # une enveloppe : 32 volumes, un toutes les 16 ms ; le dernier reste


def descente(*points):
    """(case, volume)... -> 32 volumes ; entre deux points, une droite."""
    r = []
    for i in range(CASES):
        a = max((p for p in points if p[0] <= i), key=lambda p: p[0])
        b = min((p for p in points if p[0] >= i), key=lambda p: p[0], default=a)
        r.append(int(round(a[1] if a == b else a[1] + (b[1] - a[1]) * (i - a[0]) / (b[0] - a[0]))))
    return r


ENVELOPPES = {                                # basse et accords
    "muette": [0] * CASES,
    "pizz": descente((0, 13), (4, 10), (12, 3), (16, 0), (31, 0)),
    "ronde": descente((0, 12), (6, 11), (31, 8)),
    "tenue": descente((0, 12), (31, 11)),
    "chant": descente((0, 13), (3, 12), (31, 10)),
    "plaque": descente((0, 10), (4, 8), (12, 4), (18, 0), (31, 0)),
    "nappe": descente((0, 9), (31, 6)),
    "harpe": descente((0, 9), (6, 7), (31, 1)),
}
RANG_ENV = {n: 32 * i for i, n in enumerate(ENVELOPPES)}
assert len(ENVELOPPES) <= 8 and RANG_ENV["muette"] == 0


# --- l'écriture ----------------------------------------------------------------------------------
def note(texte):
    """« F#4 », « Bb3 » -> numéro MIDI (do 4 = 60)"""
    m = re.fullmatch(r"([A-G])([#b]?)(-?\d)", texte)
    assert m, texte
    return NOTES[m.group(1)] + {"#": 1, "b": -1, "": 0}[m.group(2)] + 12 * (int(m.group(3)) + 1)


def lire(texte):
    """« B4q A4q. -e » -> [(note ou None, tics, signes)]"""
    r = []
    for mot in texte.replace("|", " ").split():
        m = re.fullmatch(r"(-|[A-G][#b]?\d)([whqestx]+)(\.?)([_'>]*)", mot)
        assert m, mot
        d = sum(VALEURS[c] for c in m.group(2))
        r.append((None if m.group(1) == "-" else note(m.group(1)), d * 3 // 2 if m.group(3) else d, m.group(4)))
    return r


class Partie:
    """Un air : des évènements à des instants comptés en tics."""
    def __init__(self, nom, noire):
        self.nom, self.noire = nom, noire     # durée de la noire, en ms
        self.ev, self.fin = {}, 0

    def _met(self, t, quoi, valeur):
        assert t == int(t) and t >= 0, t
        e = self.ev.setdefault(int(t), {})
        if quoi == "r":
            e.setdefault("r", {}).update(valeur)
        else:
            e[quoi] = valeur
        self.fin = max(self.fin, int(t))

    def melodie(self, t, texte, dec=0, porte=1.0, voix="m"):
        """porte : la partie de sa durée où la touche reste enfoncée.  Rend la fin."""
        suite = lire(texte)
        for k, (n, d, signes) in enumerate(suite):
            if n is not None:
                self._met(t, voix, (n + dec) | (128 if ">" in signes and voix == "m" else 0))
                p = 0.5 if "'" in signes else 1.0 if "_" in signes else porte
                libre = k + 1 == len(suite) or suite[k + 1][0] is None
                if p < 1 or (libre and "_" not in signes):
                    lacher = t + max(1, int(round(d * p)))
                    if "m" not in self.ev.get(lacher, {}) or voix != "m":
                        self._met(lacher, voix, 0)
            t += d
        self.fin = max(self.fin, t)
        return t

    def basse(self, t, texte, dec=0, porte=1.0):
        return self.melodie(t, texte, dec, porte, "b")

    def batterie(self, t, motif, pas=3, fois=1):
        """Une lettre tous les pas tics ; « . » : rien."""
        for _ in range(fois):
            for c in motif.replace(" ", ""):
                if c != ".":
                    self._met(t, "d", c)
                t += pas
        self.fin = max(self.fin, t)
        return t

    def accord(self, t, nom):
        """« G », « Am », « D7 », « - » (silence) ; « /5 » : une octave plus haut."""
        if nom == "-":
            return self._met(t, "a", 0)
        m = re.fullmatch(r"([A-G][#b]?)(m7|m|7|4|5|1|8|)(\+?)", nom)
        assert m, nom
        r = note(m.group(1) + "3") - ACCORD_0 + 12 * len(m.group(3))
        v = (r % 32) << 3 | RANG_SORTE[m.group(2)]
        assert 0 < v < 256 and r < 32, nom
        self._met(t, "a", v)

    def accords(self, t, texte, temps=(0,), mesure=48):
        """Un accord par mesure (ou « G/D7 » : deux par mesure), frappé à ces instants."""
        for mot in texte.replace("|", " ").split():
            parts = mot.split("/")
            for x in temps:
                self.accord(t + x, parts[min(len(parts) - 1, x * len(parts) // mesure)])
            t += mesure
        self.fin = max(self.fin, t)
        return t

    def regle(self, t, **champs):
        """Des variables du moteur : son=1..16, coupure, resonance, molette (0-127), pliage (128 = rien)..."""
        r = {}
        for k, v in champs.items():
            if k == "son":
                r["ctl+2"] = v - 1
            elif k in REGLAGES:
                r[REGLAGES[k]] = v
                r["regles"] = 1
            elif k == "pliage":
                r["ctl"] = v
            elif k in ("basse", "accord"):
                r["n_" + k] = RANG_ENV[v]
            elif k == "force":
                r["n_velo"] = v
            else:
                r[k] = v
        self._met(t, "r", r)

    def pas(self):
        """[(évènements, tics jusqu'au suivant)]"""
        temps = sorted(self.ev)
        assert temps and temps[0] == 0, self.nom
        return [(self.ev[t], (temps[i + 1] if i + 1 < len(temps) else self.fin) - t) for i, t in enumerate(temps)]


REGLAGES = dict(molette="ctl+1", volume="ctl+3", coupure="ctl+4", resonance="ctl+5")


# --- la mise en octets -----------------------------------------------------------------------------
def durees(partie, pas):
    """Huit durées au plus : les autres attentes sont coupées en morceaux."""
    voulues = [d for _, d in pas if d]
    compte = {d: voulues.count(d) for d in set(voulues)}
    table = sorted(compte, key=lambda d: (-compte[d], d))[:8]

    def couper(d):
        if d in table:
            return [d]
        mieux = None
        for x in sorted(table, reverse=True):
            if x < d:
                r = [x] + couper(d - x)
                if mieux is None or len(r) < len(mieux):
                    mieux = r
        assert mieux, (partie.nom, d, table)
        return mieux
    while True:
        try:
            morceaux = {d: couper(d) for d in compte}
            break
        except (AssertionError, RecursionError):              # il manque une petite durée
            table[-1] = min(set(range(1, 49)) - set(table))
    table.sort()
    limite = 32000 * PAIRE_MS / partie.noire * TICS
    assert max(table) < limite, (partie.nom, max(table))
    return table, morceaux


def octets_pas(e, rang):
    """Une étape : une liste d'octets, écrits comme en assembleur."""
    t = rang
    r = []
    for bit, quoi in ((7, "m"), (6, "b"), (5, "d"), (4, "a")):
        if quoi in e:
            t |= 1 << bit
            v = e[quoi]
            if quoi == "d":
                v = OU_FRAPPES + 2 * RANG_FRAPPE[v]
            elif quoi == "b" and v:
                v = offset_note(v)
            r.append("%d" % v)
    if e.get("r"):
        t |= 8
        r.append("%d" % len(e["r"]))
        for champ, v in e["r"].items():
            r += ["lo(%s)" % champ, str(int(v) & 255)]
    assert t != 255, "étape interdite"
    return tuple(["%d" % t] + r)


DEFAUTS = {"ctl": 128, "ctl+1": 0, "ctl+4": 64, "ctl+5": 64, "regles": 1, "n_velo": 22, "n_basse": RANG_ENV["ronde"],
           "n_accord": RANG_ENV["plaque"]}
assert len(DEFAUTS) == NB_DEFAUTS


def compiler(parties):
    """Tous les airs à la suite -> (lignes d'assembleur, taille).  Les passages déjà
    écrits deviennent des renvois ; après le dernier air, le premier."""
    etapes, tables, debuts, durees_de = [], [], [], []
    for p in parties:
        pas = p.pas()
        table, morceaux = durees(p, pas)
        ms = tuple(int(round(d * p.noire / TICS / PAIRE_MS)) for d in table)
        if ms not in tables:
            tables.append(ms)
        durees_de.append(tables.index(ms))
        debuts.append(len(etapes))
        for e, d in pas:
            suite = morceaux[d] if d else []
            assert suite, (p.nom, "deux étapes au même instant")
            for j, x in enumerate(suite):
                etapes.append(octets_pas(e if j == 0 else {}, table.index(x)))
        etapes.append(("255", str(len(debuts) % len(parties)), "0"))
    # les renvois : à chaque étape, le plus long passage déjà écrit tel quel
    n = len(etapes)
    ecrit = [False] * n                       # cette étape est écrite en toutes lettres
    sortie, cibles, i = [], set(), 0
    vus = {}
    while i < n:
        mieux, ou = 0, None
        for j in vus.get(etapes[i], []):
            l = 0
            while i + l < n and l < 255 and j + l < i and ecrit[j + l] and etapes[j + l] == etapes[i + l] and etapes[i + l][0] != "255":
                l += 1
            gain = sum(len(x) for x in etapes[i:i + l]) - 4
            if gain > mieux:
                mieux, ou, longueur = gain, j, l
        if ou is not None and mieux > 0:
            sortie.append(("renvoi", i, ou, longueur))
            cibles.add(ou)
            i += longueur
        else:
            sortie.append(("etape", i, etapes[i]))
            ecrit[i] = True
            vus.setdefault(etapes[i], []).append(i)
            i += 1
    lignes, taille = [], 0
    for x in sortie:
        if x[1] in debuts:
            k = debuts.index(x[1])
            lignes.append("air_%d:                        ; %s" % (k, parties[k].nom))
        if x[0] == "etape":
            if x[1] in cibles:
                lignes.append("p_%d:" % x[1])
            lignes.append("        db " + ",".join(x[2]))
            taille += len(x[2])
        else:
            lignes.append("        db 255,lo(p_%d),hi(p_%d),%d" % (x[2], x[2], x[3]))
            taille += 4
    for k, ms in enumerate(tables):
        lignes.append("durees_%d: dw %s" % (k, ",".join(str(v) for v in ms)))
        taille += 2 * len(ms)
    lignes.append("airs:     dw %s" % ",".join("durees_%d,air_%d" % (d, k) for k, d in enumerate(durees_de)))
    lignes.append("d_defauts: db " + ",".join("lo(%s),%d" % x for x in DEFAUTS.items()))
    return lignes, taille + 4 * len(parties) + 2 * len(DEFAUTS)


def tables(page_env, page_notes):
    """Une page d'enveloppes ; une page : périodes, accords, adresses des frappes ; puis les frappes."""
    l = ["        org #%04X" % (page_env << 8)]
    l += ["        db " + ",".join(map(str, e)) + "     ; " + n for n, e in ENVELOPPES.items()]
    l += ["        org #%04X" % (page_notes << 8), "        db 0,0"]
    l += ["        dw " + ",".join(str(periode(n)) for n in range(PLUS_GRAVE, PLUS_AIGUE + 1))]
    l += ["        db " + ",".join(str(2 * x) for s in SORTES.values() for x in s)]
    l += ["        dw " + ",".join("f_%d" % i for i in range(len(FRAPPES)))]
    return l + ["f_%d: db %s     ; %s" % (i, ",".join(map(str, f)), n) for i, (n, f) in enumerate(FRAPPES.items())]
