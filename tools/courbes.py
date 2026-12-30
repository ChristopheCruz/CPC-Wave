"""courbes.py : les tables qui font vivre les notes (enveloppes, LFO, hauteurs).

Le moteur calcule une onde par « ligne ».  Une ligne dure plus longtemps quand
l'onde a plus de points (de 8 à 28 ms) : les vitesses en tiennent compte, pour
que les enveloppes et le LFO aillent à la même allure sur tout le clavier.

    vitesse r : l'avance d'une phase de 16 bits à chaque ligne est X[r + logT],
                X[i] = 2^(i/8), 0 sous 32 ; logT = le temps passé depuis la ligne
                d'avant, à la même échelle ; r = 0 arrête la phase
    volumes   : en pas de 0,75 dB (64 = silence)
    hauteurs  : 512 par demi-ton ; la table en a 8 par demi-ton
"""
import numpy as np

FE = 1_000_000 / 64           # points par seconde, à pleine cadence
T0 = 4.0                      # ms : la durée de ligne où logT = 0
FIXES = 95                    # tranches d'une ligne ordinaire en plus des 3 par point
SANS_ECRAN = 92               #   et sans ce que prend l'écran (mesuré : tools/test_moteur.py, temps)
PAS_DB = 0.75
DEMI, PLEIN = (35, 65), (47, 96)       # notes de chaque table (mi-cadence, pleine cadence)
MARGE = 3                     # demi-tons de plus de chaque côté : molette et vibrato
BASCULE = 50                  # à partir de cette note : pleine cadence


def octets(a):
    return bytes((np.asarray(a).astype(int) & 255).tolist())


def freq(n):
    return 440 * 2 ** ((n - 69) / 12)


# --- le temps -------------------------------------------------------------------------
def duree_ligne(M):
    """ms"""
    return (FIXES + 3 * M) * 0.064


def base(M):
    """La durée d'une ligne sans l'écran, en pas de 256 µs."""
    return int(round((SANS_ECRAN + 3 * M) / 4))


# Pour le programme : A = la durée de la ligne d'avant, en pas de 256 µs
TEMPS_PASSE = "ld a,(passe) : srl a : ld hl,base : add a,(hl)"


def vitesse(ms):
    """La vitesse d'une phase qui fait un tour en tant de millisecondes."""
    r = int(round(8 * np.log2(65536 * T0 / ms)))
    assert 32 <= r <= 144, "de 1 ms à 16 s : %s ms" % ms
    return r


def table_x():
    """(octets faibles, octets forts)"""
    x = [0 if i < 32 else min(65535, int(round(2 ** (i / 8)))) for i in range(256)]
    return bytes(v & 255 for v in x), bytes(v >> 8 for v in x)


# --- les courbes ------------------------------------------------------------------------
def table_carres():
    """x²/128, x signé : a.b/32 = carre[a+b] - carre[a-b]"""
    return bytes(min(255, (x if x < 128 else x - 256) ** 2 >> 7) for x in range(256))


def attaque():
    """L'amplitude monte tout droit : l'atténuation correspondante."""
    return bytes(int(np.clip(round(-20 * np.log10((p + 1) / 256) / PAS_DB), 0, 64)) for p in range(256))


def inverse_attaque():
    """Où reprendre l'attaque quand le son n'est pas éteint (65 atténuations)."""
    a = attaque()
    return bytes(0 if v == 64 else min(p for p in range(256) if a[p] <= v) for v in range(65))


def declin():
    """L'atténuation croît régulièrement : le son décroît comme une corde."""
    return bytes(p >> 2 for p in range(256))


def expo(k=4.0):
    """63 -> 0, vite puis lentement."""
    p = np.arange(256) / 255
    return octets(np.round(63 * (np.exp(-k * p) - np.exp(-k)) / (1 - np.exp(-k))))


LFO = ["sinus", "triangle", "monte", "descend", "carre", "hasard"]


def formes_lfo():
    """Six pages, de -63 à 63 ; elles partent de 0 (ou du bord pour carré et scies)."""
    p = np.arange(256) / 256
    rng = np.random.default_rng(7)
    h = np.repeat(np.round(rng.permutation(np.linspace(-63, 63, 16))), 16)
    return [octets(np.round(x)) for x in (63 * np.sin(2 * np.pi * p), 63 * (1 - 4 * np.abs((p + .25) % 1 - .5)),
                                          -63 + 126 * p, 63 - 126 * p, np.where(p < .5, 63, -63), h)]


def repli():
    """La note jouée, ramenée par octaves entre 35 et 96 (indice : octet signé)."""
    r = []
    for b in range(256):
        n = b if b < 192 else b - 256         # 128 à 191 : au-dessus de 127
        while n < DEMI[0]:
            n += 12
        while n > PLEIN[1]:
            n -= 12
        r.append(n)
    return bytes(r)


def table_crc():
    """Contrôle des messages : r = T[T[b0 ^ #5A] ^ b1] (CRC-8, polynôme 7)."""
    T = []
    for r in range(256):
        for _ in range(8):
            r = (r << 1 ^ 0x107) & 255 if r & 0x80 else r << 1
        T.append(r)
    return bytes(T)


# --- les hauteurs ---------------------------------------------------------------------------
def cycle(f, cadence):
    """Le cycle qui convient : (périodes, points, écart en centièmes de demi-ton).
    Juste d'abord, court ensuite."""
    mieux = None
    for K in range(1, 21):
        for M in (int(K * cadence / f), int(K * cadence / f) + 1):
            if 20 <= M <= 128:
                c = abs(1200 * np.log2(K * cadence / M / f))
                cout = 20 * max(0, c - 2.5) + M + K
                if mieux is None or cout < mieux[0]:
                    mieux = (cout, K, M, c)
    return mieux[1:]


def entrees(demi):
    """Une entrée tous les huitièmes de demi-ton : (périodes, points, écart)."""
    a, b = DEMI if demi else PLEIN
    E = []
    for i in range((b - a + 2 * MARGE) * 8 + 1):
        n = max(a, a - MARGE + i / 8)         # plus grave : le cycle serait trop long
        E.append(cycle(freq(n), FE / 2 if demi else FE))
    return E


def reglage(K, M, sub):
    """8 octets pour les boucles : 256 - M, pas de l'oscillateur, phase de départ,
    période de la sous-basse, durée de la ligne.  Le calcul va par quatre points :
    d points de trop au début, et le premier de l'onde tombe à la phase 0."""
    deb = 256 - M
    pas = int(round(K * 65536 / M))
    depart = -((deb & 3) + 1) * pas & 0xFFFF
    return bytes([deb & 255, pas & 255, pas >> 8, depart & 255, depart >> 8, sub & 255, sub >> 8, base(M)])


def table_hauteurs(demi):
    """16 octets par entrée : l'onde normale, puis la première onde d'une note, à
    mi-cadence : le même cycle sur deux fois moins de points.  Un nombre impair est
    arrondi (cette onde est alors fausse d'un tiers de demi-ton au plus, pendant moins
    de 15 ms) ; s'il est petit, l'onde contient plutôt deux fois plus de périodes."""
    r = b""
    for K, M, _ in entrees(demi):
        cadence = FE / 2 if demi else FE
        sub = int(round(2 * 62500 / (K * cadence / M)))       # un carré, une octave plus bas
        court = (K, M) if demi else (2 * K, M) if M % 2 and M < 48 else (K, (M + 1) // 2)
        r += reglage(K, M, sub) + reglage(*court, sub)
    return r


if __name__ == "__main__":
    for d in (1, 0):
        E = entrees(d)
        c = np.array([e[2] for e in E])
        t = np.array([duree_ligne(e[1]) for e in E])
        print("%s : %d entrées, écart moyen %.1f, au pire %.1f centièmes ; ligne de %.0f à %.0f ms ; %d %% de cycles impairs"
              % ("mi-cadence    " if d else "pleine cadence", len(E), c.mean(), c.max(), t.min(), t.max(),
                 100 * np.mean([e[1] % 2 for e in E])))
