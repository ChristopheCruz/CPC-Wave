"""gen_screen.py : l'image de chargement (mode 0, 160 x 200, 16 couleurs).

Une vraie table d'ondes du synthé, vue en perspective : chaque crête est une de
ses 32 images, de la première (au fond) à la dernière (devant).

    build/serum.scr          l'image compressée (src/loader.asm la décompresse)
    src/loader_inks.asm      sa palette
    docs/img/chargement.png  un aperçu

    python tools/gen_screen.py
"""
import math
import os
import re
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ondes  # noqa: E402
from lz import lz_pack, lz_unpack  # noqa: E402

W, H = 160, 200
# En haut de l'image.  Un nouveau numéro, et un nouveau nom de fichier (serum-v3.dsk), pour chaque
# disquette à essayer : un Gotek HxC retient la place d'une image sur la clé, pas son nom ; une
# image remplacée par une autre du même nom se lit de travers.
VERSION = "V3"
LV = (0, 128, 255)
# couleurs du firmware :  0 marine  1 noir  2 bleu vif  3 mauve  4 violet  5 magenta  6 rose  7 orange
#                         8 jaune   9 jaune pâle  10 cyan sombre  11 bleu ciel  12 cyan  13 cyan pâle  14 blanc  15 rouge
INKS = [1, 0, 2, 5, 7, 8, 16, 15, 24, 25, 10, 11, 20, 23, 26, 6]
BORDER = 0
MARINE, NOIR, BLEU, MAUVE, VIOLET, MAGENTA, ROSE, ORANGE, JAUNE, PALE, CYAN_S, CIEL, CYAN, CYAN_P, BLANC, ROUGE = range(16)


def cpc_rgb(n):
    """Couleur n du firmware -> RGB (vert = n / 9, rouge = n / 3 mod 3, bleu = n mod 3)."""
    return LV[(n // 3) % 3], LV[n // 9], LV[n % 3]


def police():
    """Les caractères 32 à 127 de src/police.asm : 8 octets chacun."""
    with open(os.path.join(ROOT, "src", "police.asm"), encoding="utf-8") as f:
        L = re.findall(r"^\s+db ((?:#[0-9a-f]{2},){7}#[0-9a-f]{2})", f.read(), re.M)
    return [[int(x[1:], 16) for x in l.split(",")] for l in L]


class Img:
    def __init__(self, fond):
        self.p = [[fond] * W for _ in range(H)]

    def px(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.p[y][x] = c

    def texte(self, s, x, y, c, sx=1, sy=1, ombre=None):
        """c : une encre, ou une fonction de la ligne (0 à 7)."""
        P = police()
        for passe in ((ombre, sx if sx > 1 else 1, sy), (c, 0, 0)) if ombre is not None else ((c, 0, 0),):
            enc, dx, dy = passe
            for n, ch in enumerate(s):
                for j, b in enumerate(P[ord(ch) - 32]):
                    for i in range(8):
                        if b >> 7 - i & 1:
                            for v in range(sy):
                                for u in range(sx):
                                    k = enc(j + v / sy) if callable(enc) else enc
                                    self.px(x + dx + (n * 8 + i) * sx + u, y + dy + j * sy + v, k)

    def centre(self, s, y, c, sx=1, sy=1, ombre=None):
        self.texte(s, (W - 8 * sx * len(s) + sx) // 2, y, c, sx, sy, ombre)


# trame 4 x 4, pour fondre deux couleurs
TRAME = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def degrade(x, y, v, couleurs):
    """Une couleur entre deux voisines de la liste, v de 0 à 1."""
    p = max(0.0, min(0.9999, v)) * (len(couleurs) - 1)
    k = int(p)
    return couleurs[k + (p - k > (TRAME[y & 3][x & 3] + 0.5) / 16)]


HORIZON, DEVANT = 92, 162


def draw():
    img = Img(NOIR)
    for y in range(HORIZON):                       # le ciel
        for x in range(W):
            img.px(x, y, degrade(x, y, (y - 40) / (HORIZON - 40), [NOIR, MARINE, MARINE, VIOLET]))
    for k in range(60):                            # des étoiles
        x, y = (k * 97 + 31) % W, (k * k * 13 + k * 7) % 62
        img.px(x, y, [MAUVE, CIEL, BLEU, CYAN_P][k % 4])
    r = 30                                         # le soleil, coupé par des bandes
    for y in range(HORIZON - r + 3, HORIZON):
        d = HORIZON + 2 - y
        l = math.sqrt(max(0, r * r - d * d)) / 1.05
        if d < 20 and y % 5 >= 5 - (20 - d) // 5:
            continue
        for x in range(int(W / 2 - l), int(W / 2 + l) + 1):
            img.px(x, y, degrade(x, y, (y - HORIZON + r) / r, [PALE, JAUNE, ORANGE, ROSE, MAGENTA]))
    table = ondes.table_fm()
    pente = [MAUVE, VIOLET, MAGENTA, ROSE, CIEL, CYAN, CYAN_P, BLANC]
    n = 24
    for i in range(n):                             # la table d'ondes, du fond vers l'avant
        u = i / (n - 1)
        base = HORIZON + 6 + (DEVANT - HORIZON - 6) * u ** 1.45
        demi = 46 + 50 * u ** 1.2
        haut = 7 + 15 * u
        onde = table[int(round(31 * u))]
        avant = None
        for x in range(W):
            v = (x + 0.5 - W / 2) / demi           # -1 à 1 : un cycle et ses bords plats
            if abs(v) < 0.86:
                p = (v / 0.86 + 1) / 2 * 256
                a = onde[int(p) & 255] * (0.5 - 0.5 * math.cos(2 * math.pi * (v / 0.86 + 1) / 2)) ** 0.35 / 63
            else:
                a = 0
            y = int(round(base - haut * a))
            if abs(v) > 1 and u < 0.98:
                avant = None
                continue
            for yy in range(y + 1, H):             # cacher ce qui est derrière
                img.px(x, yy, NOIR)
            c = pente[min(len(pente) - 1, int(u * len(pente)))]
            y0 = y if avant is None else avant
            for yy in range(min(y, y0 + (y > y0)), max(y, y0 - (y < y0)) + 1):
                img.px(x, yy, c)
            avant = y
    img.centre("CPC-SERUM", 10, lambda j: [PALE, PALE, JAUNE, JAUNE, ORANGE, ORANGE, ROSE, MAGENTA][int(j)], 2, 3, ombre=MARINE)
    img.centre("TABLES D'ONDES", 42, CYAN)
    for y in range(186, H):
        for x in range(W):
            img.px(x, y, NOIR)
    img.centre("AU CLAVIER MIDI", 190, CIEL)
    img.texte(VERSION, W - 8 * len(VERSION) - 1, 1, CIEL)
    return img.p


# --- la mémoire écran du mode 0 ------------------------------------------------------
def pack_pair(p0, p1):
    """Deux points du mode 0 -> l'octet de la mémoire écran."""
    b = 0
    for bit, (src, sh) in enumerate([(p1, 3), (p0, 3), (p1, 1), (p0, 1), (p1, 2), (p0, 2), (p1, 0), (p0, 0)]):
        b |= ((src >> sh) & 1) << bit
    return b


def to_scr(img):
    scr = bytearray(0x4000)
    for y in range(H):
        for xb in range(80):
            scr[(y & 7) * 0x800 + (y >> 3) * 80 + xb] = pack_pair(img[y][2 * xb], img[y][2 * xb + 1])
    return bytes(scr)


def write_png(path, img, sx=4, sy=2):
    rows = []
    for y in range(H):
        rows += [b"\x00" + b"".join(bytes(cpc_rgb(INKS[c])) * sx for c in img[y])] * sy

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W * sx, H * sy, 8, 2, 0, 0, 0))
                 + chunk(b"IDAT", zlib.compress(b"".join(rows), 9)) + chunk(b"IEND", b""))


def main():
    assert len(INKS) == 16
    img = draw()
    scr = to_scr(img)
    paq = lz_pack(scr)
    assert lz_unpack(paq) == scr
    with open(os.path.join(ROOT, "build", "serum.scr"), "wb") as fh:
        fh.write(paq)
    write_png(os.path.join(ROOT, "docs", "img", "chargement.png"), img)
    with open(os.path.join(ROOT, "src", "loader_inks.asm"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("; Fichier généré par tools/gen_screen.py - ne pas modifier à la main.\n"
                 "; Les 16 encres de l'image de chargement (couleurs du firmware), puis la bordure.\n"
                 "loader_inks:\n        db %s\n        db %d\n" % (",".join("%2d" % n for n in INKS), BORDER))
    print("OK : build/serum.scr (%d octets), src/loader_inks.asm, docs/img/chargement.png" % len(paq))


if __name__ == "__main__":
    main()
