"""serre.py : une compression plus serrée que lz.py, pour les images de la démo de Noël.

Un flux de bits (poids fort d'abord), mêlé d'octets entiers :
    au début        des octets bruts : leur nombre, puis eux-mêmes
    puis            0 : (après une copie) des octets bruts
                    0 : (après des octets bruts) une copie, à la même distance que la précédente
                    1 : une copie, à une nouvelle distance
    un nombre n     ses bits après le premier, chacun annoncé par un 0 ; un 1 à la fin
    une distance    1 + (d - 1) // 128 (un nombre ; 256 : c'est fini), puis un octet :
                    2 * (127 - (d - 1) % 128), + 1 si la longueur est 2 ; sinon la longueur - 1 suit

Le découpage est le meilleur possible parmi les distances les plus utiles : on
garde, à chaque octet et pour chaque distance, la suite de choix la plus courte.
"""
import numpy as np


def bits(n):
    """Longueur d'un nombre écrit."""
    return 2 * np.log2(n).astype(int) + 1 if isinstance(n, np.ndarray) else 2 * (int(n).bit_length() - 1) + 1


def distances(d, combien):
    """Les distances qui servent le plus : celles des plus longues répétitions."""
    n, score = len(d), {}
    for k in range(1, min(n, 32640)):
        e = d[k:] == d[:-k]
        if not e.any():
            continue
        b = np.flatnonzero(np.diff(np.concatenate(([0], e.view(np.int8), [0]))))
        l = b[1::2] - b[::2]
        l = l[l > 1]
        score[k] = int(np.minimum(l, 400).sum() + 2 * len(l)) if len(l) else 0
    return np.array(sorted({1} | set(sorted(score, key=lambda k: -score[k])[:combien])))


def serrer(data, combien=1500):
    d = np.frombuffer(bytes(data), np.uint8)
    n = len(d)
    D = distances(d, combien)
    m, INF = len(D), 1 << 28
    cout_dist = 8 + bits((D - 1) // 128 + 1)
    gamma = np.concatenate(([0], bits(np.arange(1, n + 2))))
    # pour chaque distance : la dernière copie et les derniers octets bruts qui l'ont eue
    mb, mi, lb, li = np.full(m, INF), np.zeros(m, int), np.full(m, INF), np.zeros(m, int)
    longueur = np.zeros(m, int)
    opt = np.full(n + 1, INF)                 # le mieux pour les i premiers octets
    opt_k = np.zeros(n + 1, int)              # (distance, 0 : fini par une copie ; 1 : par des octets bruts)
    opt_l = np.zeros(n + 1, np.uint8)
    T, ML, LL = np.zeros((n + 1, m), np.uint8), np.zeros((n + 1, m), np.uint16), np.zeros((n + 1, m), np.uint16)
    un = int(np.flatnonzero(D == 1)[0])
    mb[un], mi[un] = -1, 0                    # au début : comme après une copie à la distance 1, sans l'annoncer
    # la meilleure longueur d'une nouvelle copie : la plus courte suite de coûts opt[i - l] + gamma[l - 1]
    for i in range(1, n + 1):
        ok = D < i
        egal = np.zeros(m, bool)
        egal[ok] = d[i - 1] == d[i - 1 - D[ok]]
        longueur = np.where(egal, longueur + 1, 0)
        # une copie à la même distance, après des octets bruts
        l = i - li
        c = np.where(egal & (lb < INF), lb + 1 + gamma[np.clip(l, 0, n)], INF)
        nb, nl, nt = c, l.copy(), np.ones(m, np.uint8)
        # une copie à une nouvelle distance
        lmax = int(longueur.max())
        if lmax > 1:
            ls = np.arange(2, lmax + 1)
            v = opt[i - ls] + gamma[ls - 1]
            meilleur = np.minimum.accumulate(v)
            quel = np.maximum.accumulate(np.where(v == meilleur, np.arange(len(v)), 0))
            k = longueur - 2
            bon = k >= 0
            c2 = np.full(m, INF)
            c2[bon] = 1 + meilleur[k[bon]] + cout_dist[bon]
            mieux = c2 < nb
            nb = np.where(mieux, c2, nb)
            nl[mieux] = ls[quel[k[mieux]]]
            nt[mieux] = 2
        maj = egal & (nb < INF)
        mb, mi = np.where(maj, nb, mb), np.where(maj, i, mi)
        T[i], ML[i] = np.where(maj, nt, 0), np.where(maj, nl, 0)
        # des octets bruts, après une copie
        l = i - mi
        c = np.where(~egal & (mb < INF), mb + 1 + gamma[np.clip(l, 0, n)] + 8 * l, INF)
        maj2 = c < INF
        lb, li = np.where(maj2, c, lb), np.where(maj2, i, li)
        LL[i] = np.where(maj2, l, 0)
        a, b = np.where(maj, nb, INF), c
        ka, kb = int(a.argmin()), int(b.argmin())
        opt[i], opt_k[i], opt_l[i] = (a[ka], ka, 0) if a[ka] <= b[kb] else (b[kb], kb, 1)
    # en remontant
    r, i, k, brut = [], n, int(opt_k[n]), int(opt_l[n])
    while i > 0:
        if brut:
            l = int(LL[i, k])
            r.append(("brut", i - l, l))
            i, brut = i - l, 0
        else:
            l, t = int(ML[i, k]), int(T[i, k])
            assert t, (i, k)
            r.append(("meme" if t == 1 else "copie", int(D[k]), l))
            i -= l
            if t == 1:
                brut = 1
            elif i:
                k, brut = int(opt_k[i]), int(opt_l[i])
    return ecrire(d, r[::-1])


def ecrire(d, suite):
    out, etat = bytearray(), dict(ou=0, bit=0)

    def bit(b):
        if etat["bit"] == 0:
            etat["ou"], etat["bit"] = len(out), 128
            out.append(0)
        if b:
            out[etat["ou"]] |= etat["bit"]
        etat["bit"] >>= 1

    def nombre(n, apres_un=False):
        for k in range(n.bit_length() - 2, -1, -1):
            if not apres_un:
                bit(0)
            apres_un = False
            bit(n >> k & 1)
        bit(1)

    premier = True
    for quoi, x, l in suite:
        if quoi == "brut":
            if not premier:
                bit(0)
            nombre(l)
            out += d[x:x + l].tobytes()
        elif quoi == "meme":
            bit(0)
            nombre(l)
        else:
            assert not premier
            bit(1)
            nombre((x - 1) // 128 + 1)
            out.append((127 - (x - 1) % 128) * 2 + (l == 2))
            if l > 2:                         # (le premier bit de la longueur est celui de l'octet)
                nombre_suite(bit, l - 1)
        premier = False
    bit(1)
    nombre(256)
    return bytes(out)


def nombre_suite(bit, n):
    """Un nombre d'au moins 2, dont le premier 0 est déjà dit."""
    k = n.bit_length() - 2
    bit(n >> k & 1)
    for j in range(k - 1, -1, -1):
        bit(0)
        bit(n >> j & 1)
    bit(1)


def desserrer(p):
    """Le contraire, comme le fait le Z80."""
    pos, buf, reste, out = 0, 0, 0, bytearray()

    def octet():
        nonlocal pos
        pos += 1
        return p[pos - 1]

    def bit():
        nonlocal buf, reste
        if not reste:
            buf, reste = octet(), 8
        reste -= 1
        return buf >> reste & 1

    def nombre(n=1, fini=None):
        while True:
            if fini is None:
                fini = bit()
            if fini:
                return n
            n, fini = n * 2 + bit(), None

    dist, brut = 1, True
    while True:
        if brut:
            for _ in range(nombre()):
                out.append(octet())
            if not bit():
                l = nombre()
            else:
                l = 0
        if not brut or not l:
            m = nombre()
            if m == 256:
                return bytes(out)
            o = octet()
            dist = (m - 1) * 128 + 127 - (o >> 1) + 1
            l = 1 + (1 if o & 1 else nombre(1, 0))
        for _ in range(l):
            out.append(out[-dist])
        brut = not bit()


if __name__ == "__main__":
    import random
    import sys
    import time
    for nom in sys.argv[1:]:
        with open(nom, "rb") as f:
            d = f.read()
        t = time.time()
        s = serrer(d)
        assert desserrer(s) == d
        print("%s : %d -> %d octets (%.0f s)" % (nom, len(d), len(s), time.time() - t))
    if len(sys.argv) == 1:
        random.seed(1)
        for k in range(200):
            d = bytes(random.choice(b"ab" if k % 2 else b"abcdef") for _ in range(random.randint(2, 300))) + bytes(random.randint(0, 9))
            assert desserrer(serrer(d)) == d, d
        print("OK : 200 suites au hasard")
