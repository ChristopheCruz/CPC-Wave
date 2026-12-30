"""modele.py : le calcul d'une onde en Python, exactement comme le Z80.

Il sert de référence aux essais : chaque onde calculée par le programme, dans le
CPC simulé, doit être identique à celle du modèle.  Il compte aussi les
débordements : le filtre ne doit jamais dépasser ses 8 bits."""


def signe(b):
    return b - 256 if b > 127 else b


def s16(v):
    return v - 65536 if v > 32767 else v


class Reglages:
    """Une onde à calculer : tout ce que lisent les deux boucles."""
    brut = deb = 256          # premier point calculé, premier point de l'onde
    pa = sa = pb = sb = 0     # phases et pas (16 bits)
    image_a = image_b = forme = q = niveaux = erreurs = None
    f1 = f2 = None            # (octets faibles, octets forts)
    n = 0                     # atténuation, par pas de 3 dB
    bande = False             # sortie passe-bande
    sx = sy = err = 0         # état du filtre (passe-bande, passe-bas, erreur d'arrondi)


def onde(r):
    """-> (niveaux envoyés, sx, sy, err, débordements)"""
    pa, pb, brut, deborde = r.pa, r.pb, {}, 0
    for i in range(r.brut, 256):
        pa, pb = (pa + r.sa) & 0xFFFF, (pb + r.sb) & 0xFFFF
        brut[i] = r.forme[(r.image_a[pa >> 8] + r.image_b[pb >> 8]) & 255]
    band, low, err, out = s16(r.sx), s16(r.sy), r.err, []

    def ajoute(e, d):
        nonlocal deborde
        x = e + s16(d)
        if not -32768 <= x <= 32767:
            deborde += 1
            x = (x + 32768) % 65536 - 32768
        return x
    for i in range(r.deb, 256):
        bh = (band >> 8) & 255
        low = ajoute(low, r.f1[0][bh] | r.f1[1][bh] << 8)
        h = signe(brut[i]) - (low >> 8) + signe(r.q[bh])
        deborde += not -128 <= h <= 127
        h &= 255
        band = ajoute(band, r.f2[0][h] | r.f2[1][h] << 8)
        s = (band if r.bande else low) >> 8
        v = s + signe(err)
        deborde += not -128 <= v <= 127
        v &= 255
        out.append((r.niveaux[v] - r.n) & 255)
        err = r.erreurs[v]
    return out, band & 0xFFFF, low & 0xFFFF, err, deborde
