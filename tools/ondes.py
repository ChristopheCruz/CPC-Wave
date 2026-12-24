"""ondes.py : les tables du moteur (ondes, filtre, saturation, sortie).

Une onde est une image de 256 points signés (-63 à 63) qui contient un cycle.
Une table d'ondes en a 32, qui se fondent l'une dans l'autre.

Banques de mémoire du 6128 (fenêtre #4000-#7FFF) :
    banque 4   images  0 à 31 : sinus, triangle, scie, carré, impulsion
               images 32 à 63 : modulation de fréquence, de plus en plus forte
    banque 5   les 32 tables du filtre (calculées par le Z80 au démarrage)
    banque 6   images  0 à 31 : voyelles a é i o ou
               images 32 à 34 : scies douces, et l'accord majeur (tierce, quinte)

Tout est en entiers, avec les mêmes formules que src/tables.asm : le modèle
(tools/modele.py) et le Z80 donnent donc exactement les mêmes ondes.
Il faut numpy.
"""
import numpy as np

from ay_render import DAC

NP = 256                      # points par image
FE = 1_000_000 / 64           # points par seconde : 15 625
AMP = 30                      # amplitude visée à la sortie du filtre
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


def onde_accord(H=14):
    """La tierce et la quinte (5 et 6 cycles) : l'accord majeur, avec 4 cycles de l'autre oscillateur."""
    x, n = np.zeros(NP), np.arange(NP) / NP
    for h, a in enumerate(formes_base(H)["scie"], 1):
        for m, ph in ((5, .3), (6, .7)):
            x = x + a * np.sin(2 * np.pi * h * m * n + ph)
    return normer(x)


SCIE, FM = 16, 32                                     # dans la banque 4
SCIE_DOUCE, SCIE_ACCORD, ACCORD = 32, 33, 34          # dans la banque 6


def banques():
    """{banque : images}"""
    return {4: table_base(60) + table_fm(),
            6: table_voix() + [table_base(20)[16], table_base(14)[16], onde_accord()]}


# --- le filtre ----------------------------------------------------------------------
# Passe-bas résonant à deux intégrateurs.  f : coupure (0 à 30), q : amortissement.
COUPE = 0.0045 * 2 ** (np.arange(NF - 1) / (NF - 2) * 5.95)      # coupure / cadence


def coef_f(i):
    return 1.0 if i == NF - 1 else 2 * np.sin(np.pi * COUPE[i])


def amort(i):
    return 1.0 if i == NQ - 1 else float(1.3 * (0.12 / 1.3) ** (i / (NQ - 2)))


def f_max(q):
    """Coupure la plus haute où le filtre reste stable avec cet amortissement."""
    return max(i for i in range(NF - 1) if coef_f(i) ** 2 + 2 * coef_f(i) * amort(q) < 3.4)


def f_pour(hz, cadence, q):
    r = max(COUPE[0], hz / cadence)
    return int(np.clip(round(np.log2(r / COUPE[0]) / 5.95 * (NF - 2)), 0, f_max(q)))


def pas_f(i):
    """Coefficient de la table f, 32 bits : 2^24 = 1."""
    return int(round(coef_f(i) * 2**24))


def pas_q(i):
    return int(round(amort(i) * 2**16))


def table_f(i):
    """coefficient x (v + 0,5) x 256, arrondi : (octets faibles, octets forts)"""
    c = pas_f(i)
    r = [((c * (2 * int(v) + 1) >> 1) + 0x8000 >> 16) & 0xFFFF for v in V8]
    return bytes(x & 255 for x in r), bytes(x >> 8 for x in r)


def table_q(i):
    """- amortissement x (v + 0,5), arrondi vers le bas, borné à -128..127"""
    c = pas_q(i)
    return bytes(max(-128, min(127, -c * (2 * int(v) + 1) >> 17)) & 255 for v in V8)


# --- la saturation et la sortie --------------------------------------------------------
def table_forme(mode="droite", drive=1.0):
    v = V8 / 126
    y = {"droite": v, "sature": np.tanh(v * drive) / np.tanh(drive), "replie": np.sin(v * drive * np.pi / 2)}[mode]
    return octets(np.clip(np.round(y * AMP), -AMP, AMP))


def table_sortie(gain=1.0, baisse=0.0):
    """Valeur du filtre -> niveau de la puce (0 à 15) et erreur, reportée au point suivant.
    baisse (dB) : tout le signal diminue, son milieu aussi, comme quand on ôte 1 au
    niveau (3 dB) ; un son qui s'éteint descend donc sans à-coups."""
    niv, err, s = [], [], 10 ** (-baisse / 20)
    for v in V8:
        y = s * (0.5 + v * gain / (2 * AMP))
        n = int(np.argmin(np.abs(DAC - np.clip(y, 0, s))))
        niv.append(n)
        err.append(int(np.clip(round(v - (DAC[n] / s - 0.5) * 2 * AMP / gain), -128, 127)) if 0 <= y <= s else 0)
    return octets(niv), octets(err)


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
