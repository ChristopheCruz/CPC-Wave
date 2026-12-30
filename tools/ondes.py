"""ondes.py : les tables du moteur (ondes, filtre, saturation, sortie).

Une onde est une image de 256 points signés (-63 à 63) qui contient un cycle.
Une table d'ondes en a 32, qui se fondent l'une dans l'autre.

Banques de mémoire du 6128 (fenêtre #4000-#7FFF) :
    banque 4   images  0 à 31 : sinus, triangle, scie, carré, impulsion
               images 32 à 63 : modulation de fréquence, de plus en plus forte
    banque 5   les 32 tables du filtre
    banque 6   images  0 à 31 : voyelles a é i o ou
               images 32 à 39 : scie, de moins en moins d'harmoniques (une par quinte)
               images 40 à 47 : les mêmes à l'envers ; la différence des deux est une
                                impulsion dont la largeur dépend du décalage
               images 48 à 51 : 4 cycles, 5 et 6 cycles (accord majeur) ; 2 cycles, 3 cycles
               images 52 à 55 : orgue, de plus en plus de tirettes
               images 56 à 63 : cloche (2 cycles), de plus en plus de partiels

Le modèle (tools/modele.py) et le Z80 lisent les mêmes tables : ils donnent donc
exactement les mêmes ondes.
Il faut numpy.
"""
import numpy as np

from ay_render import DAC

NP = 256                      # points par image
FE = 1_000_000 / 64           # points par seconde : 15 625
AMP = 24                      # amplitude à l'entrée du filtre
NF, NQ = 32, 16               # réglages du filtre ; le dernier = grand ouvert


def signe(b):
    return b - 256 if b > 127 else b


V8 = np.array([signe(b) for b in range(256)])


def octets(a):
    return bytes((np.asarray(a).astype(int) & 255).tolist())


# --- les ondes --------------------------------------------------------------------
def cycle(amps, ph=None):
    n = np.arange(NP) / NP
    k = np.arange(1, len(amps) + 1)[:, None]
    p = np.zeros(len(amps)) if ph is None else ph
    return (np.asarray(amps)[:, None] * np.sin(2 * np.pi * k * n + p[:, None])).sum(0)


def normer(x, crete=63):
    x = x - x.mean()
    return np.clip(np.round(x / np.abs(x).max() * crete), -crete, crete).astype(int)


def lisse(H):
    return np.sinc(np.arange(1, H + 1) / (H + 1))


def formes_base(H):
    k = np.arange(1, H + 1)
    s = lisse(H)
    return dict(sinus=(k == 1) * 1.0,
                triangle=np.where(k % 2 == 1, 8 / np.pi**2 / k**2 * np.where(k % 4 == 1, 1, -1), 0),
                scie=2 / np.pi / k * s,
                carre=np.where(k % 2 == 1, 4 / np.pi / k, 0) * s,
                impulsion=4 / np.pi / k * np.sin(np.pi * k * 0.12) * s)


def fondu(etapes, n=32, ph=None):
    T = []
    for i in range(n):
        p = i / (n - 1) * (len(etapes) - 1)
        a = min(int(p), len(etapes) - 2)
        T.append(normer(cycle(etapes[a] * (1 - (p - a)) + etapes[a + 1] * (p - a), ph)))
    return T


def table_base(H=60):
    b = formes_base(H)
    return fondu([b["sinus"], b["triangle"], b["scie"], b["carre"], b["impulsion"]])


def table_voix(f0=110, H=60, essais=400):
    """a é i o ou.  Phases choisies pour une onde peu pointue (elle sonne plus fort)."""
    V = [((700, 1.0, 110), (1220, .60, 120), (2600, .35, 160)), ((400, 1.0, 90), (2000, .65, 140), (2600, .45, 160)),
         ((280, 1.0, 80), (2290, .60, 140), (3010, .45, 170)), ((450, 1.0, 90), (850, .65, 100), (2500, .15, 160)),
         ((310, 1.0, 80), (750, .35, 100), (2300, .10, 160))]
    k = np.arange(1, H + 1)
    E = []
    for v in V:
        E.append(sum(g / (1 + ((k * f0 - f) / b) ** 2) for f, g, b in v) + 0.06 / np.sqrt(k))
    rng, mieux = np.random.default_rng(3), None
    for _ in range(essais):
        ph = rng.uniform(0, 2 * np.pi, H)
        c = max(np.abs(x).max() / x.std() for x in (cycle(e, ph) for e in E))
        if mieux is None or c < mieux[0]:
            mieux = (c, ph)
    return fondu(E, ph=mieux[1])


def table_fm(H=52):
    n = np.arange(NP) / NP * 2 * np.pi
    T = []
    for i in range(32):
        ind = 5.5 * (i / 31) ** 1.3
        X = np.fft.rfft(np.sin(n + ind * 0.8 * np.sin(2 * n) + ind * 0.35 * np.sin(3 * n)))
        X[H + 1:] = 0
        X[1:H + 1] *= lisse(H)
        T.append(normer(np.fft.irfft(X, NP)))
    return T


def scies_ensemble(*voix, H=14):
    """Plusieurs scies dans une image : (nombre de cycles, phase)."""
    x, n = np.zeros(NP), np.arange(NP) / NP
    for h, a in enumerate(formes_base(H)["scie"], 1):
        for m, ph in voix:
            x = x + a * np.sin(2 * np.pi * h * m * n + ph)
    return normer(x)


HARMONIQUES = (60, 40, 28, 20, 14, 10, 7, 5)          # une image de moins toutes les six notes


def table_scies():
    s = [normer(cycle(formes_base(H)["scie"])) for H in HARMONIQUES]
    return s + [-x for x in s]


def table_orgue():
    """Les tirettes : 8', puis 16' et 4', puis la quinte, puis tout."""
    T = []
    for tirettes in ({2: 1.0, 1: .35}, {2: 1.0, 1: .7, 4: .5}, {2: 1.0, 1: .8, 4: .6, 3: .5, 8: .25},
                     {2: 1.0, 1: .8, 4: .8, 3: .6, 6: .4, 8: .5, 10: .25, 12: .25, 16: .3}):
        a = np.zeros(16)
        for h, v in tirettes.items():
            a[h - 1] = v
        T.append(normer(cycle(a, np.arange(16) * 2.4)))
    return T


def table_cloche():
    """Deux cycles par image : le modulateur est à 3,5 fois la note, les partiels sont étrangers à la gamme."""
    n = np.arange(NP) / NP * 2 * np.pi
    return [normer(np.sin(2 * n + 2.6 * (i / 7) ** 1.2 * np.sin(7 * n))) for i in range(8)]


SCIE, FM = 16, 32                                     # dans la banque 4
SCIES, SCIES_INV, RACINE, ACCORD, DEUX, TROIS, ORGUE, CLOCHE = 32, 40, 48, 49, 50, 51, 52, 56      # dans la banque 6


def banques():
    """{banque : images}"""
    b = {4: table_base(60) + table_fm(),
         6: table_voix() + table_scies() + [scies_ensemble((4, 0)), scies_ensemble((5, .3), (6, .7)),
                                            scies_ensemble((2, 0), H=24), scies_ensemble((3, .5), H=18)] + table_orgue() + table_cloche()}
    assert all(len(x) == 64 for x in b.values())
    return b


# --- le filtre ----------------------------------------------------------------------
# Passe-bas résonant à deux intégrateurs.  f : coupure (0 à 30), q : résonance (0 à 14).
#
# Le calcul tient sur 8 bits.  Trois règles l'empêchent de déborder, quels que soient
# le son, la note et les molettes (tools/test_filtre.py essaie les pires signaux) :
#   - l'amortissement augmente quand la résonance devient forte (FREIN), comme avec
#     les diodes d'un filtre analogique ;
#   - la résonance est plafonnée tout en haut (plafond_q), sauf pour les notes graves,
#     qui n'ont là que des harmoniques faibles ;
#   - au-dessus de SOMMET, le filtre s'ouvre complètement (f = q = 1 : tout passe).
COUPE = 0.0045 * 2 ** (np.arange(NF - 1) / (NF - 2) * 5.95)      # coupure / cadence


def coef_f(i):
    return 1.0 if i == NF - 1 else 2 * np.sin(np.pi * COUPE[i])


def amort(i):
    return 1.0 if i == NQ - 1 else 0.12 ** (i / (NQ - 2))


FREIN = 40, 90, 0.5           # à partir de 40, et 0,5 au moins à l'amplitude 90
SOMMET, OUVERT, SEUIL = 52, 62, 56            # demi-index : le plus haut ; ouvert ; à partir de


def table_coupure():
    """La coupure demandée (demi-index, 0 à 127) -> celle du filtre."""
    return bytes(min(c, SOMMET) if c < SEUIL else OUVERT for c in range(128))


def plafond_q(i):
    """La résonance permise à cette coupure."""
    return 14 if i <= 22 else 6 if i <= 24 else 5


def table_resonance(graves):
    """16 résonances x 32 coupures -> la table d'amortissement ; graves : notes à mi-cadence."""
    return bytes(NQ - 1 if i == NF - 1 else min(q, 14 if graves else plafond_q(i)) for q in range(16) for i in range(NF))


def pas_f(i):
    """Coefficient de la table f, 32 bits : 2^24 = 1."""
    return int(round(coef_f(i) * 2**24))


def table_f(i):
    """coefficient x (v + 0,5) x 256, arrondi : (octets faibles, octets forts)"""
    c = pas_f(i)
    r = [((c * (2 * int(v) + 1) >> 1) + 0x8000 >> 16) & 0xFFFF for v in V8]
    return bytes(x & 255 for x in r), bytes(x >> 8 for x in r)


def table_q(i):
    """- amortissement x (v + 0,5), et le frein"""
    a, s = np.abs(V8 + 0.5), np.sign(V8 + 0.5)
    k = 0 if i == NQ - 1 else max(0, (FREIN[2] - amort(i)) * FREIN[1] / (FREIN[1] - FREIN[0]))
    return octets(np.clip(np.floor(-s * (amort(i) * a + k * np.maximum(0, a - FREIN[0]))), -128, 127))


# --- la saturation et la sortie --------------------------------------------------------
def table_forme(mode="droite", drive=1.0):
    v = V8 / 126
    y = {"droite": v, "sature": np.tanh(v * drive) / np.tanh(drive), "replie": np.sin(v * drive * np.pi / 2)}[mode]
    return octets(np.clip(np.round(y * AMP), -AMP, AMP))


# La puce n'a que 16 niveaux de volume, très écartés vers le haut (DAC).  L'arrondi fait
# donc un bruit, et tout l'art est de le rendre discret (essais sur 93 sons riches, avec un
# modèle de l'oreille, à volume égal : 85 avant ces trois réglages, 58 après) :
#   REPORT   la part de l'erreur d'arrondi que reçoit le point suivant.  Reportée en
#            entier (1), elle chasse le bruit vers les aigus, où l'oreille est la plus
#            fine, et son motif change à chaque onde calculée : le son grésille.  À -0,5,
#            le bruit va vers les graves, sous la note, et son motif bouge peu ;
#   USAGE    la part des ondes jouées à chaque atténuation (0, 3, 6 dB...).  Le moteur
#            ôte 1 au niveau par 3 dB, mais les pas de la puce font de 1,4 à 4,4 dB :
#            un niveau est donc choisi pour convenir à toutes ces atténuations à la fois ;
#   ECHELLE  rend la force que ces deux réglages enlèvent au signal.
REPORT = -0.5
USAGE = [.13, .26, .24, .11, .06, .04, .03, .03]
ECHELLE = 1.2


def table_sortie(gain=1.0, baisse=0.0):
    """Valeur du filtre -> niveau de la puce (0 à 15), et ce que reçoit le point suivant.
    baisse (dB) : tout le signal diminue, son milieu aussi, comme quand on ôte 1 au
    niveau (3 dB) ; un son qui s'éteint descend donc sans à-coups."""
    s, pente = 10 ** (-baisse / 20), gain * ECHELLE / (2 * AMP)
    y = 0.5 + V8 * pente
    cout, vaut = np.zeros((256, 16)), np.zeros(16)
    for n, part in enumerate(USAGE):          # ce que vaut chaque niveau, une fois n ôté et le volume remis
        d = np.where(np.arange(16) >= n, DAC[np.maximum(np.arange(16) - n, 0)], 0) * 10 ** (3 * n / 20)
        cout += part * (d[None] - s * np.clip(y, 0, 1)[:, None]) ** 2
        vaut += part * d / sum(USAGE)
    niv = cout.argmin(1)
    reste = np.round(REPORT * (V8 - (vaut[niv] / s - 0.5) / pente))
    return octets(niv), octets(np.where((y >= 0) & (y <= 1), np.clip(reste, -128, 127), 0))


FORMES = [("droite", 1.0), ("sature", 1.6), ("sature", 3.0), ("replie", 2.0)]
GAINS = [0.60, 0.85, 1.10]


# --- la justesse --------------------------------------------------------------------------
def accorder(f, mmax=128, demi=None):
    """Le cycle qui tombe le plus juste : (périodes, points, demi-cadence, écart en centièmes de demi-ton)."""
    choix = []
    for d in ((0, 1) if demi is None else (demi,)):
        cad = FE / (2 if d else 1)
        for K in range(1, 9):
            M = int(round(K * cad / f))
            if 24 <= M <= mmax:
                c = abs(1200 * np.log2(K * cad / M / f))
                choix.append((round(max(0, c - 4)), M, K, d, c))
    m = min(choix)
    return m[2], m[1], m[3], m[4]
