"""vues.py : les écrans du programme, tels que le CPC simulé les affiche.

    python tools/vues.py <dossier> [numéro du son, 0 = menu]...
"""
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_serum import allumer, frapper  # noqa: E402

NIV = (0, 128, 255)
# numéro du Gate Array -> couleur du firmware (0 à 26)
GA = {0x54: 0, 0x44: 1, 0x55: 2, 0x5C: 3, 0x58: 4, 0x5D: 5, 0x4C: 6, 0x45: 7, 0x4D: 8, 0x56: 9, 0x46: 10, 0x57: 11,
      0x5E: 12, 0x40: 13, 0x5F: 14, 0x4E: 15, 0x47: 16, 0x4F: 17, 0x52: 18, 0x42: 19, 0x53: 20, 0x5A: 21, 0x59: 22,
      0x5B: 23, 0x4A: 24, 0x43: 25, 0x4B: 26}


def rvb(n):
    """Couleur du firmware -> (rouge, vert, bleu)."""
    return NIV[n // 3 % 3], NIV[n // 9], NIV[n % 3]


def encres(cpc):
    """Les encres et la bordure (16), d'après les écritures dans le Gate Array."""
    e, choix = {}, 0
    for _, v in cpc.gate_array:
        if v & 0xC0 == 0:
            choix = 16 if v & 0x10 else v & 15
        elif v & 0xC0 == 0x40:
            e[choix] = GA[v]
    return e


def points(cpc):
    """L'écran mode 1 : 200 lignes de 320 encres."""
    L = []
    for y in range(200):
        a = 0xC000 + y // 8 * 80 + y % 8 * 0x800
        r = []
        for b in cpc.peek(a, 80):
            r += [(b >> 7 - k & 1) | (b >> 3 - k & 1) << 1 for k in range(4)]
        L.append(r)
    return L


def png(chemin, L, pal, sx=2, sy=2, bord=16):
    """Écrit l'image, avec sa bordure."""
    f = bytes(rvb(pal[16]))
    larg = (len(L[0]) + 2 * bord) * sx
    vide = b"\0" + f * larg
    raw = vide * bord * sy
    for r in L:
        d = b"".join(bytes(rvb(pal[p])) * sx for p in r)
        raw += (b"\0" + f * bord * sx + d + f * bord * sx) * sy
    raw += vide * bord * sy

    def bloc(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    with open(chemin, "wb") as fic:
        fic.write(b"\x89PNG\r\n\x1a\n" + bloc(b"IHDR", struct.pack(">IIBBBBB", larg, (len(L) + 2 * bord) * sy, 8, 2, 0, 0, 0))
                  + bloc(b"IDAT", zlib.compress(raw, 9)) + bloc(b"IEND", b""))


def main():
    dossier, sons = sys.argv[1], [int(x) for x in sys.argv[2:]] or range(7)
    for n in sons:
        cpc = allumer()
        cpc.run_until("ATTEND")
        if n:
            frapper(cpc, n, "MOTEUR" if n > 1 else "JOUE_PUCE")
            for _ in range(60):                        # deux secondes de musique
                cpc.step()
                cpc.run_until("M_LIGNE" if n > 1 else "JP_1")
        png(os.path.join(dossier, "ecran%d.png" % n), points(cpc), encres(cpc))
        print("ecran%d.png" % n)


if __name__ == "__main__":
    main()
