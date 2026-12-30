"""dessin.py : la mise en page de l'écran (mode 1, 320 x 200, quatre encres), dans le style de SEQ-16.

Six vues : 0 le jeu, 1 à 4 les pages de réglages, 5 le disque ; à droite, des courbes
pleines ; en bas le piano (dans le jeu) et l'aide.  Ici : où est chaque courbe, comment
une valeur devient une hauteur, et de quoi faire une image.  Le synthé dessine tout
lui-même : les textes (tools/gen_fenetre.py), les courbes et le piano (tools/gen_ecran.py).

Une courbe est faite de colonnes de 4 points.  Chacune est pleine entre le milieu (ou le
bas) du cadre et sa « limite » : un nombre de lignes, compté depuis la ligne 32 de l'écran.
Changer la limite, c'est inverser les lignes entre l'ancienne et la nouvelle, rien d'autre.
"""
import struct
import zlib
from collections import namedtuple

W, H = 320, 200
MARINE, ROSE, CYAN, JAUNE = range(4)
ENCRES = [1, 8, 20, 25]                       # couleurs du firmware
OCTET = [0x00, 0xF0, 0x0F, 0xFF]              # quatre points d'une encre
NIVEAUX = (0, 128, 255)
LIGNE_0 = 32                                  # la ligne d'écran de la limite 0

# --- les courbes --------------------------------------------------------------------------------
# octet, ligne : le coin ; h lignes, n colonnes ; base : « milieu » ou « bas » ; n1 : colonnes de la première encre (ensuite : jaune) ;
# rang : sa place dans la liste des limites affichées
Cadre = namedtuple("Cadre", "octet ligne h n base encre n1 rang")
RANG_SORTIE = 138


def _cadre(octet, ligne, h, n, rang, base="milieu", encre=CYAN, n1=None):
    return Cadre(octet, ligne, h, n, base, encre, n1 or n, rang)


TENUE = .62                                   # une enveloppe : la part du cadre avant que la touche soit lâchée
JEU = dict(a=_cadre(34, 33, 30, 22, 0), b=_cadre(58, 33, 30, 22, 22), f=_cadre(34, 73, 30, 22, 44, "bas"),
           e=_cadre(58, 73, 30, 22, 66, "bas", n1=int(22 * TENUE)), s=_cadre(34, 121, 37, 46, RANG_SORTIE, encre=JAUNE))
REGLAGE = dict(haut=_cadre(48, 33, 38, 32, 0), bas=_cadre(48, 81, 30, 32, 32), filtre=_cadre(48, 33, 38, 32, 0, "bas"),
               env=_cadre(48, 33, 38, 32, 0, "bas", n1=int(32 * TENUE)), env2=_cadre(48, 81, 30, 32, 32, "bas", n1=int(32 * TENUE)),
               volume=_cadre(48, 81, 30, 32, 32, "bas"), s=_cadre(48, 121, 37, 32, RANG_SORTIE, encre=JAUNE))
VOIX = [[_cadre(o, 33 + 32 * i, 21, n, 46 * i) for i in range(3)] for o, n in ((34, 46), (48, 32))]             # dans le jeu, dans les réglages
MELANGE = [_cadre(o, 129, 29, n, RANG_SORTIE, encre=JAUNE) for o, n in ((34, 46), (48, 32))]


def milieu(h):
    return round(h / 2)


def base(c):
    """La limite d'une colonne vide."""
    return c.ligne - LIGNE_0 + (milieu(c.h) if c.base == "milieu" else c.h)


def limite(c, a):
    """La limite d'une valeur a (0 en bas, 1 en haut) ; il reste toujours au moins une ligne."""
    b = max(0, min(c.h, round((1 - a) * c.h)))
    if c.base == "milieu" and b == milieu(c.h):
        b += 1
    if c.base == "bas":
        b = min(b, c.h - 1)
    return c.ligne - LIGNE_0 + b


def rvb(n):
    """Couleur du firmware (0 à 26) -> rouge, vert, bleu."""
    return NIVEAUX[n // 3 % 3], NIVEAUX[n // 9], NIVEAUX[n % 3]


# --- la mémoire de l'écran ----------------------------------------------------------------
def adresse(octet, ligne):
    """Dans les 16 Ko."""
    return (ligne >> 3) * 80 + (ligne & 7) * 0x800 + octet


def remplir(m, c, limites):
    """Dessine une courbe dans une image de la mémoire."""
    for i, b in enumerate(limites):
        encre = OCTET[c.encre if i < c.n1 else JAUNE]
        for y in range(min(b, base(c)), max(b, base(c))):
            m[adresse(c.octet + i, y + LIGNE_0)] = encre


# --- le piano : 36 touches blanches de 8 points, à partir du do 1 (note 36) ------------------------------------
PIANO, NOTE_0, NOTE_FIN = (16, 162, 13), 36, 96       # x, ligne, hauteur ; première et dernière note
H_NOIRE = 7
BLANCHES = [0, 2, 4, 5, 7, 9, 11]


def touche(n):
    """Une note de 36 à 96 : (octet de gauche, est-elle noire ?)"""
    o, s = divmod(n - NOTE_0, 12)
    noire = s not in BLANCHES
    return PIANO[0] // 4 + 14 * o + 2 * BLANCHES.index(s - 1 if noire else s), noire


def points_touche(n):
    """{(x, y) : encre} d'une touche jouée, ou au repos."""
    x, y, h = PIANO
    o, noire = touche(n)
    if noire:
        return {(4 * o + 6 + i, y + j) for i in range(3) for j in range(H_NOIRE - 1)}
    p = {(4 * o + i, y + j) for i in range(7) for j in range(h)}
    for voisine in (n - 1, n + 1):
        if NOTE_0 <= voisine <= NOTE_FIN and touche(voisine)[1]:
            p -= {(4 * touche(voisine)[0] + 5 + i, y + j) for i in range(5) for j in range(H_NOIRE)}
    return p


def piano(p, jouees=()):
    """Dans une image : 200 lignes de 320 encres."""
    for n in range(NOTE_0, NOTE_FIN + 1):
        noire = touche(n)[1]
        for x, y in points_touche(n):
            if n in jouees or not noire:
                p[y][x] = ROSE if n in jouees else CYAN


def memoire(p):
    """Les points -> 16 Ko, comme en #C000."""
    m = bytearray(0x4000)
    for y in range(H):
        a = (y & 7) * 0x800 + (y >> 3) * 80
        for o in range(80):
            m[a + o] = sum((e & 1) << 7 - i | (e >> 1) << 3 - i for i, e in enumerate(p[y][4 * o:4 * o + 4]))
    return bytes(m)


def points(m):
    """Les 16 Ko -> 200 lignes de 320 encres."""
    return [[(b >> 7 - k & 1) | (b >> 3 - k & 1) << 1 for b in m[y % 8 * 0x800 + y // 8 * 80:][:80] for k in range(4)] for y in range(H)]


def png(chemin, p, encres=ENCRES, ech=3, bord=12):
    """Écrit l'image, avec sa bordure."""
    pal = [bytes(rvb(e)) * ech for e in encres]
    cote, vide = pal[0] * bord, b"\0" + pal[0] * (len(p[0]) + 2 * bord)
    raw = vide * bord * ech + b"".join((b"\0" + cote + b"".join(pal[e] for e in l) + cote) * ech for l in p) + vide * bord * ech

    def bloc(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    with open(chemin, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + bloc(b"IHDR", struct.pack(">IIBBBBB", (len(p[0]) + 2 * bord) * ech, (len(p) + 2 * bord) * ech, 8, 2, 0, 0, 0))
                + bloc(b"IDAT", zlib.compress(raw, 9)) + bloc(b"IEND", b""))
