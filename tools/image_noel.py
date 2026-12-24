"""image_noel.py : le décor de la démo de Noël (mode 0, 160 x 200, 16 encres).

Les formes sont calculées (ellipses, polygones, traits), pas dessinées à la main.
Unités : 320 x 200 points carrés ; un point du mode 0 en fait deux de large.

Ce qui s'anime sans rien redessiner, par les encres :
    10, 11   les lumières, qui s'échangent           12   ce qui bat avec la grosse caisse
    13, 14   « HO ! », deux fois dans le ciel : de sa couleur, sauf quand le père Noël rit

    python tools/image_noel.py image.png
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dessin  # noqa: E402
from gen_screen import pack_pair  # noqa: E402

L, H = 160, 200
CIEL, NOIR, BLANC, ROUGE, SOMBRE, PEAU, SAPIN, VERT, JAUNE, BLEUTE, LUM_A, LUM_B, COUP, HO_1, HO_2, GRIS = range(16)
# couleurs du firmware, pour une première vue (la démo change les encres : tools/visuel_noel.py)
ENCRES = [1, 0, 26, 6, 3, 16, 9, 18, 24, 14, 25, 7, 15, 1, 1, 13]

# --- ce que le programme redessine -------------------------------------------------------------
ECRAN = 54, 80, 24, 48                        # l'onde : octet, ligne, octets, lignes
PANNEAU = 14, 160, 52, 32                     # le texte : 4 lignes de 26 lettres
BRAS = 17, 46                                 # premiers octets ; un gant va des rangées 4 à 6 (levé) aux rangées 5 à 7
GANT = 6, 24                                  # octets, lignes ; dessous, la manche : la rangée 8, toujours la même
TRAINEAU = 3, 17                              # rangée (rien d'autre n'y passe), octets ; 8 lignes

SX, SY = 4, 4                                 # échantillons par point
X, Y = np.meshgrid((np.arange(L * SX) + .5) / SX * 2, (np.arange(H * SY) + .5) / SY)
XP, YP = np.meshgrid(np.arange(L), np.arange(H))
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])


# --- des formes ----------------------------------------------------------------------------------
def ellipse(cx, cy, rx, ry, angle=0):
    a = np.radians(angle)
    u, v = (X - cx) * np.cos(a) + (Y - cy) * np.sin(a), (Y - cy) * np.cos(a) - (X - cx) * np.sin(a)
    return (u / rx) ** 2 + (v / ry) ** 2 <= 1


def poly(*pts):
    m = np.zeros(X.shape, bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1:
            m ^= (Y >= min(y0, y1)) & (Y < max(y0, y1)) & (X < x0 + (Y - y0) * (x1 - x0) / (y1 - y0))
    return m


def boite(x0, y0, x1, y1, r=0):
    dx, dy = np.maximum(np.maximum(x0 + r - X, X - x1 + r), 0), np.maximum(np.maximum(y0 + r - Y, Y - y1 + r), 0)
    return (dx * dx + dy * dy <= r * r) if r else (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)


def trait(ep, *pts):
    m = np.zeros(X.shape, bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0
        t = np.clip(((X - x0) * dx + (Y - y0) * dy) / max(1e-9, dx * dx + dy * dy), 0, 1)
        m |= (X - x0 - t * dx) ** 2 + (Y - y0 - t * dy) ** 2 <= ep * ep / 4
    return m


def courbe(*pts, n=24):
    """Une ligne souple qui passe par ces points (Catmull-Rom)."""
    p = [pts[0]] + list(pts) + [pts[-1]]
    r = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for k in range(n):
            t = k / n
            r.append(tuple(.5 * (2 * b[i] + (c[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * c[i] - d[i]) * t * t
                                 + (3 * b[i] - a[i] - 3 * c[i] + d[i]) * t ** 3) for i in (0, 1)))
    return r + [pts[-1]]


def points(forme):
    """La forme, en points du mode 0 (la moitié d'un point suffit)."""
    return forme.reshape(H, SY, L, SX).mean(axis=(1, 3)) >= .5


def autour(m, dx=1, dy=1):
    r = m.copy()
    for k in range(1, dx + 1):
        r[:, k:] |= m[:, :-k]
        r[:, :-k] |= m[:, k:]
    for k in range(1, dy + 1):
        r[k:] |= m[:-k]
        r[:-k] |= m[k:]
    return r & ~m


class Image:
    def __init__(self):
        self.p = np.zeros((H, L), np.uint8)

    def pose(self, forme, encre, contour=None, dans=None, dy=1):
        """Peint une forme : une encre, ou (encre, autre, dosage de 0 à 1)."""
        m = points(forme) if forme.shape != (H, L) else forme
        if dans is not None:
            m = m & dans
        if contour is not None:
            self.p[autour(m, 1, dy)] = contour
        if isinstance(encre, tuple):
            a, b, v = encre
            v = v(XP * 2 + 1, YP) if callable(v) else v
            self.p[m] = np.where(np.asarray(v) > (BAYER[YP & 3, XP & 3] + .5) / 16, b, a)[m]
        else:
            self.p[m] = encre
        return m


# --- la scène ----------------------------------------------------------------------------------------
def ciel(i):
    for k in range(46):                       # les étoiles
        x, y = (k * 67 + 13) % L, (k * k * 7 + k * 31) % 112 + 33
        if x // 2 not in range(BRAS[0], BRAS[0] + 6) and x // 2 not in range(BRAS[1], BRAS[1] + 6):
            i.p[y, x] = BLANC if k % 5 == 0 else BLEUTE
    lune = i.pose(ellipse(290, 51, 18, 18), JAUNE)
    i.pose(ellipse(283, 46, 18, 17), BLANC, dans=lune)
    for x, y, r in (285, 44, 4), (294, 56, 3), (280, 57, 2.5):
        i.pose(ellipse(x, y, r, r * .9), JAUNE, dans=lune)
    # les collines, de chaque côté (rien derrière les manches : le ciel les efface)
    for h in ((0, 124), (24, 117), (48, 124), (64, 138), (71, 152)), ((206, 152), (214, 136), (240, 122), (290, 112), (320, 120)):
        i.pose(poly((h[0][0], 152), *courbe(*h), (h[-1][0], 152)), (BLEUTE, BLANC, lambda x, y: (y - 112) / 22))


def sapin(i):
    cx = 36
    i.pose(boite(cx - 6, 138, cx + 6, 152), SOMBRE, NOIR)
    for haut, bas, demi in (100, 146, 38), (75, 117, 30), (48, 89, 21):
        bord = [(cx, haut)]
        n = 5
        for k in range(n + 1):                # le bas, en dents
            x = cx + demi - 2 * demi * k / n
            y = bas - 5 * abs(2 * k / n - 1) ** 2
            bord += [(x, y)] + ([(x - demi / n, y - 6)] if k < n else [])
        m = i.pose(poly(*bord), SAPIN, NOIR)
        i.pose(poly(*bord), (SAPIN, VERT, lambda x, y: .62 - (x - cx + demi) / (2.2 * demi) + (y - haut) / (4 * (bas - haut))), dans=m)
        for k in range(n + 1):                # la neige au bout des branches
            x = cx + demi - 2 * demi * k / n
            y = bas - 5 * abs(2 * k / n - 1) ** 2
            i.pose(ellipse(x, y - 1.5, 4.5, 2.6), BLANC)
    for k, (x, y) in enumerate([(30, 66), (44, 74), (24, 84), (38, 90), (52, 98), (18, 108), (34, 110), (46, 120), (58, 128),
                                (14, 134), (28, 130), (42, 138), (36, 58)]):
        i.pose(ellipse(x, y, 3.4, 3), (LUM_A, LUM_B, COUP)[k % 3], NOIR)
        i.p[int(y) - 1, int(x) // 2 - 1] = BLANC
    e = [(cx + r * np.sin(np.pi * k / 5), 44 - r * np.cos(np.pi * k / 5)) for k in range(10) for r in ((11 if k % 2 == 0 else 4.4),)]
    i.pose(poly(*e), JAUNE, NOIR)
    i.pose(ellipse(cx, 44, 3, 3), COUP)


def moniteur(i):
    o, y, no, ny = ECRAN
    x0, x1 = 4 * o, 4 * (o + no)
    i.pose(boite(x0 - 2, 138, x1 + 2, 152, 2), NOIR)
    i.pose(boite(x0 - 7, y - 8, x1 + 7, y + ny + 14, 5), GRIS, NOIR)
    i.pose(boite(x0 - 3, y - 3, x1 + 3, y + ny + 3, 4), NOIR)
    i.p[y:y + ny, 2 * o:2 * (o + no)] = NOIR
    neige = boite(x0 - 9, y - 11, x1 + 9, y - 6, 3)      # de la neige dessus
    for x, r in (x0 - 4, 5), (x0 + 14, 3), (x0 + 38, 4), (x0 + 60, 2.6), (x1 - 12, 4), (x1 + 3, 5):
        neige |= ellipse(x, y - 6, r * 1.6, r)
    m = i.pose(neige, BLANC, NOIR)
    i.pose(neige & (Y > y - 7), (BLANC, BLEUTE, .5), dans=m)
    for k, e in enumerate((ROUGE, VERT, JAUNE)):
        i.pose(boite(x0 + 4 + 8 * k, y + ny + 6, x0 + 10 + 8 * k, y + ny + 10), e)
    i.pose(boite(x1 - 10, y + ny + 6, x1 - 4, y + ny + 10), COUP)
    for k in range(5):
        i.pose(boite(x0 + 40 + 6 * k, y + ny + 6, x0 + 42 + 6 * k, y + ny + 10), NOIR)


def pere_noel(i):
    cx = 138
    # les manches : bien droites là où le gant monte et descend
    for s, haut in (-1, 50), (1, 58):
        g = [(cx + 49 * s, haut), (cx + 49 * s, 74)] + courbe((cx + 49 * s, 74), (cx + 48 * s, 96), (cx + 44 * s, 118), (cx + 24 * s, 150))
        d = [(cx + 65 * s, haut), (cx + 65 * s, 74)] + courbe((cx + 65 * s, 74), (cx + 67 * s, 98), (cx + 66 * s, 118), (cx + 58 * s, 136), (cx + 46 * s, 152))
        m = i.pose(poly(*g, *d[::-1]), ROUGE, NOIR)
        i.pose(poly(*g, *d[::-1]) & (Y > 72), (ROUGE, SOMBRE, lambda x, y: (x - cx) * s / 40 - 1.15 if s > 0 else 1.55 - (cx - x) / 40), dans=m)
    # le manteau
    m = i.pose(poly((cx - 52, 152), *courbe((cx - 52, 152), (cx - 48, 130), (cx - 34, 116), (cx, 110), (cx + 34, 116), (cx + 48, 130),
                                            (cx + 52, 152))), ROUGE, NOIR)
    i.pose(points(boite(0, 100, 320, 152)), (ROUGE, SOMBRE, lambda x, y: np.abs(x - cx + 8) / 46 - .62), dans=m)
    i.pose(boite(cx - 9, 110, cx + 9, 152), BLANC, NOIR)
    # l'arceau du casque passe derrière le bonnet
    i.pose(ellipse(cx, 86, 41, 48) & ~ellipse(cx, 88, 34, 42) & (Y < 92), GRIS, NOIR)
    # la tête
    i.pose(ellipse(cx, 88, 25, 22), PEAU, NOIR)
    # le bonnet : il retombe à droite
    b = [(cx - 28, 70)] + courbe((cx - 28, 70), (cx - 20, 50), (cx - 4, 37), (cx + 16, 34), (cx + 32, 43), (cx + 40, 58), (cx + 42, 74)) + \
        courbe((cx + 42, 74), (cx + 34, 72), (cx + 30, 62), (cx + 27, 60), (cx + 28, 70))
    m = i.pose(poly(*b), ROUGE, NOIR)
    i.pose(poly(*b), (ROUGE, SOMBRE, lambda x, y: (x - cx + 6) / 60 - (56 - y) / 60 + .05), dans=m)
    i.pose(trait(2, (cx + 26, 58), (cx + 14, 50), (cx + 6, 49)), NOIR, dans=m)
    f = boite(cx - 31, 65, cx + 31, 77, 6)
    m = i.pose(f, BLANC, NOIR)
    i.pose(f & (Y > 73), (BLANC, BLEUTE, .5), dans=m)
    # la barbe : des mèches
    meches = ellipse(cx, 112, 30, 25)
    for k in range(-3, 4):
        meches |= ellipse(cx + 8.5 * k, 132 - 1.3 * k * k, 7, 9)
    meches |= ellipse(cx - 25, 98, 7, 12) | ellipse(cx + 25, 98, 7, 12)
    m = i.pose(meches & (Y > 89), BLANC, NOIR)
    i.pose(meches & (Y > 89), (BLANC, BLEUTE, lambda x, y: (y - 112) / 34 + np.abs(x - cx) / 90 - .1), dans=m)
    for k in range(-2, 3):                    # les creux entre les mèches
        i.pose(trait(1.6, (cx + 8.5 * k + 4.2 * np.sign(k + .01), 139 - 1.3 * k * k), (cx + 7 * k + 3 * np.sign(k + .01), 124)), BLEUTE, dans=m)
    # la bouche, la moustache, le nez
    i.pose(ellipse(cx, 110, 8, 6), SOMBRE, NOIR)
    i.pose(ellipse(cx, 113, 5, 2.4), ROUGE)
    i.pose(ellipse(cx - 12, 102, 14, 6, -14) | ellipse(cx + 12, 102, 14, 6, 14), BLANC, NOIR)
    i.pose(ellipse(cx, 97, 7, 5.6), PEAU, NOIR)
    i.p[95, cx // 2 - 1] = BLANC
    # les lunettes de soleil
    i.pose(boite(cx - 25, 80, cx + 25, 84), NOIR)
    for s in (-1, 1):
        g = i.pose(boite(cx + 13 * s - 11, 79, cx + 13 * s + 11, 94, 4), NOIR)
        for d, e in (-4, LUM_A), (2, LUM_B):
            i.pose(trait(2.6, (cx + 13 * s + d - 3, 92), (cx + 13 * s + d + 4, 80)), e, dans=g)
        i.pose(boite(cx + 13 * s - 12, 78, cx + 13 * s + 12, 80), GRIS)
    # le casque
    for s in (-1, 1):
        i.pose(ellipse(cx + 34 * s, 91, 9, 15), GRIS, NOIR)
        i.pose(ellipse(cx + 36 * s, 91, 6, 10), NOIR)
        i.pose(ellipse(cx + 36 * s, 91, 3.6, 6), COUP)
    i.pose(ellipse(cx + 38, 80, 8.6, 7.8), BLANC, NOIR)       # le pompon
    i.pose(ellipse(cx + 41, 83, 4.6, 3.8), BLEUTE)


def cpc(i):
    """Un CPC 6128, vu de face, sur la table."""
    x0, x1 = 92, 184
    i.pose(poly((x0 + 6, 132), (x1 - 6, 132), (x1 + 2, 152), (x0 - 2, 152)), GRIS, NOIR)
    i.p[132, x0 // 2 + 3:x1 // 2 - 3] = BLANC
    for r in range(4):
        y, d = 136 + 4 * r, 5 - 2 * r
        for k in range(13):
            x = x0 + d + 3 + 4.9 * k
            e = (ROUGE if (k, r) == (0, 0) else VERT if (k, r) == (12, 1) else BLANC if (k + r) % 5 else BLEUTE)
            i.pose(boite(x, y, x + 3.4 + (.2 * r), y + 2.4), e)
        i.pose(boite(x1 - 24 + 1.6 * r, y, x1 - 12 + 1.8 * r, y + 2.4), BLEUTE)
    i.pose(boite(x0 + 28, 148, x0 + 60, 150.4), BLANC)


def scene(i):
    """Le devant : la table, deux haut-parleurs, le panneau."""
    i.pose(boite(0, 151, 320, 200), NOIR)
    i.p[151:153, :] = BLANC
    i.p[153, ::2] = BLEUTE
    for k in range(40):                       # une guirlande sous la neige
        x = 8 * k + 4
        i.pose(ellipse(x, 156 + 1.2 * (k % 2), 2.4, 1.8), (LUM_A, LUM_B, COUP, LUM_B)[k % 4])
    for cx in (27, 293):
        i.pose(boite(cx - 25, 160, cx + 25, 199, 3), GRIS, NOIR)
        i.pose(ellipse(cx, 180, 20, 18.6), NOIR)
        i.pose(ellipse(cx, 180, 17, 15.8), COUP)
        i.pose(ellipse(cx, 180, 13.4, 12.4), NOIR)
        i.pose(ellipse(cx, 180, 10.4, 9.6), GRIS)
        i.pose(ellipse(cx, 180, 6.4, 6), COUP)
        i.pose(ellipse(cx - 1.4, 178.6, 2.4, 2), BLANC)
        for x, y in ((cx - 21, 163), (cx + 21, 163), (cx - 21, 196), (cx + 21, 196)):
            i.pose(ellipse(x, y, 2, 1.8), NOIR)
    o, y, no, ny = PANNEAU
    i.pose(boite(4 * o - 4, y - 1, 4 * (o + no) + 4, y + ny + 7, 2), NOIR, GRIS)
    i.p[y:y + ny, 2 * o:2 * (o + no)] = NOIR


LETTRES = {                                   # des traits dans une case de 20 x 20
    "J": [[(15, 1), (15, 13), (12, 18), (6, 18), (3, 14)]],
    "O": [[(10, 1), (3, 5), (2, 10), (3, 15), (10, 19), (17, 15), (18, 10), (17, 5), (10, 1)]],
    "Y": [[(2, 1), (10, 10), (18, 1)], [(10, 10), (10, 19)]],
    "E": [[(17, 1), (4, 1), (4, 19), (17, 19)], [(4, 10), (14, 10)]],
    "U": [[(3, 1), (3, 13), (6, 18), (14, 18), (17, 13), (17, 1)]],
    "X": [[(3, 1), (17, 19)], [(17, 1), (3, 19)]],
    "N": [[(3, 19), (3, 1), (17, 19), (17, 1)]],
    "L": [[(4, 1), (4, 19), (17, 19)]],
}


def titre(i, x0=15, y0=2):
    n = 0
    for c in "JOYEUX NOEL":
        if c == " ":
            x0 += 13
            continue
        m = np.zeros(X.shape, bool)
        for t in LETTRES[c]:
            m |= trait(6, *[(x0 + 3 + a * 1.06, y0 + b * .95) for a, b in t])
        m = i.pose(m, (LUM_A, LUM_B, COUP)[n % 3], NOIR)
        x0, n = x0 + 28, n + 1
        neige = np.zeros((H, L), bool)        # la neige : le haut de chaque lettre
        neige[2:] = m[2:] & ~m[:-2]
        neige[:2] = m[:2]
        i.p[neige & (np.arange(H)[:, None] < y0 + 12)] = BLANC


def gant(sens):
    """Une moufle et sa manchette, sur fond de ciel : GANT[0] octets x GANT[1] lignes."""
    i = Image()
    cx = 12
    i.pose(ellipse(cx, 9, 8, 9.5), SAPIN, NOIR)
    i.pose(ellipse(cx - 8 * sens, 11, 3.4, 5.5, 24 * sens), SAPIN, NOIR)
    i.pose(ellipse(cx - 7 * sens, 12, 3, 4, 24 * sens), SAPIN)
    i.pose(ellipse(cx - 2, 6, 3, 4), VERT)
    i.pose(boite(cx - 9, 16, cx + 9, 23, 2.6), BLANC, NOIR)
    i.pose(boite(cx - 8, 20, cx + 8, 22.4), (BLANC, BLEUTE, .5))
    return i.p[:GANT[1], :2 * GANT[0]]


def rires(i):
    """« HO ! », deux fois, dans le ciel au-dessus du moniteur."""
    h = {"H": [[(1, 0), (1, 14)], [(11, 0), (11, 14)], [(1, 7), (11, 7)]],
         "O": [[(6, 0), (1, 3), (1, 11), (6, 14), (11, 11), (11, 3), (6, 0)]], "!": [[(3, 0), (3, 8)], [(3, 13.4), (3, 13.8)]]}
    for x, y, e in (213, 35, HO_1), (231, 52, HO_2):
        for c, dx in ("H", 0), ("O", 17), ("!", 32):
            for t in h[c]:
                i.pose(trait(3.2, *[(x + dx + a, y + b * .88) for a, b in t]), e)


DESSIN_TRAINEAU = """
5..5......5..5...........33....
.55........55...........3228...
355.......355........4..8338...
..5555.8.8..5555.8.8.4..33838.4
...5555.....5555......4433333.4
...5555.....5555......333333334
...5..5.....5..5......433333.4.
..5....5...5....5...88888888888
"""


def traineau():
    """Deux rennes et leur traîneau : 8 lignes, sur fond de ciel."""
    l = [x.ljust(2 * TRAINEAU[1], ".") for x in DESSIN_TRAINEAU.split()]
    return np.array([[0 if c == "." else int(c, 16) for c in x[:2 * TRAINEAU[1]]] for x in l], np.uint8)


# --- la police du panneau : 3 x 7 points ------------------------------------------------------------
POLICE = {}
for _t, _d in (("ABCDEFGHI", "010 110 011 110 111 111 011 101 111|101 101 100 101 100 100 100 101 010|101 101 100 101 100 100 100 101 010|"
                "111 110 100 101 110 110 101 111 010|101 101 100 101 100 100 101 101 010|101 101 100 101 100 100 101 101 010|101 110 011 110 111 100 011 101 111"),
               ("JKLMNOPQR", "001 101 100 101 110 010 110 010 110|001 101 100 111 101 101 101 101 101|001 101 100 111 101 101 101 101 101|"
                "001 110 100 101 101 101 110 101 110|001 101 100 101 101 101 100 101 101|101 101 100 101 101 101 100 110 101|010 101 111 101 101 010 100 011 101"),
               ("STUVWXYZ-", "011 111 101 101 101 101 101 111 000|100 010 101 101 101 101 101 001 000|100 010 101 101 101 101 101 001 000|"
                "010 010 101 101 101 010 010 010 111|001 010 101 101 111 101 010 100 000|001 010 101 101 111 101 010 100 000|110 010 011 010 101 101 010 111 000"),
               ("012345678", "010 010 110 110 101 111 011 111 010|101 110 001 001 101 100 100 001 101|101 010 001 001 101 100 100 001 101|"
                "101 010 010 010 111 110 110 010 010|101 010 100 001 001 001 101 010 101|101 010 100 001 001 001 101 010 101|010 111 111 110 001 110 010 010 010"),
               ("9 !',./:?", "010 000 010 010 000 000 001 000 110|101 000 010 010 000 000 001 000 001|101 000 010 010 000 000 001 010 001|"
                "011 000 010 000 000 000 010 000 010|001 000 010 000 000 000 100 010 010|001 000 000 000 010 000 100 000 000|110 000 010 000 100 010 100 000 010")):
    for _k, _c in enumerate(_t):
        POLICE[_c] = [int(l.split()[_k], 2) for l in _d.split("|")]


def ecrire(p, octet, rangee, texte, encre, fond=NOIR):
    """Le texte sur l'image, comme le fait la démo : 4 points par lettre."""
    for k, c in enumerate(texte):
        for y, b in enumerate(POLICE[c] + [0]):
            for x in range(4):
                p[8 * rangee + y, 2 * octet + 4 * k + x] = encre if b << 1 >> 3 - x & 1 else fond


def dessine():
    i = Image()
    ciel(i)
    rires(i)
    sapin(i)
    moniteur(i)
    pere_noel(i)
    cpc(i)
    scene(i)
    titre(i)
    for o, r, s in (BRAS[0], 4, 1), (BRAS[1], 5, -1):         # un gant levé, l'autre baissé
        i.p[8 * r:8 * r + GANT[1], 2 * o:2 * (o + GANT[0])] = gant(s)
    return i.p


def octets(p):
    """Des lignes de points -> des lignes d'octets du mode 0."""
    return [bytes(pack_pair(int(a), int(b)) for a, b in zip(l[::2], l[1::2])) for l in p]


def memoire(p):
    """Les points -> 16 Ko, comme en #C000."""
    m = bytearray(0x4000)
    for y, l in enumerate(octets(p)):
        a = (y & 7) * 0x800 + (y >> 3) * 80
        m[a:a + 80] = l
    return bytes(m)


def png(chemin, p, encres=ENCRES, ech=2, bord=16):
    """Comme sur le moniteur : un point du mode 0 est deux fois plus large que haut."""
    dessin.png(chemin, [[int(c) for c in l for _ in (0, 1)] for l in p], list(encres), ech, bord)


def apercu():
    """Le décor, et ce que la démo y ajoute."""
    p = dessine()
    r, o = TRAINEAU
    p[8 * r:8 * r + 8, 96:96 + 2 * o] = traineau()
    for k, t in enumerate(("CAROL OF THE BELLS", "M. LEONTOVYTCH, 1916", "15625 POINTS PAR SECONDE,", "CALCULES PAR LE Z80 !")):
        ecrire(p, PANNEAU[0], PANNEAU[1] // 8 + k, t, (JAUNE, VERT, BLANC, BLANC)[k])
    o, y, no, ny = ECRAN
    ecrire(p, o, y // 8, "SOLO SCIE", VERT)
    a = 0
    for x in range(2 * no):
        b = int(round(26 + 13 * np.sin(x / 48 * 6.28) + 5 * np.sin(x / 48 * 6.28 * 7) * (1 - x / 48)))
        for v in range(min(a or b, b), max(a or b, b) + 2):
            p[y + v, 2 * o + x] = VERT
        a = b
    return p


if __name__ == "__main__":
    e = list(ENCRES)
    e[HO_1] = e[HO_2] = 26
    png(sys.argv[1], apercu(), e, ech=int(sys.argv[2]) if len(sys.argv) > 2 else 3)
