"""dessin.py : l'écran du synthé avant que le moteur ne démarre (mode 1, 320 x 200).

À gauche la liste des sons ou l'éditeur ; à droite les deux oscillateurs, le
filtre, les modulations et l'onde de sortie ; en bas le piano et l'aide.  Ce
programme dessine ce qui ne bouge pas ; src/moteur.asm trace le reste pendant le
jeu : les courbes (tools/gen_ecran.py) et les textes (tools/gen_fenetre.py).

    python tools/dessin.py image.png
"""
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import textes as X  # noqa: E402

W, H = 320, 200
MARINE, JAUNE, CYAN, BLANC = range(4)
ENCRES = [1, 24, 20, 26]                      # couleurs du firmware
NIVEAUX = (0, 128, 255)

# --- la mise en page : colonnes d'octets (4 points) et rangées de 8 lignes ----------------
LISTE = 2                                     # rangée du premier son ; 13 lettres, octets 0 à 25
GAUCHE, DROITE = 29, 55                       # premiers octets des cadres
COLONNES = 24                                 # un cadre : 24 octets
SORTIE, COL_SORTIE = 30, 48                   # l'onde de sortie : 48 octets
R_OSC, R_FILTRE, R_SORTIE = 3, 8, 13          # premières rangées des cadres
RG_PANNEAU, RG_SORTIE = 4, 5                  # leur hauteur ; le trait du bas est 3 lignes plus haut
VOYANT = 77, 0                                # octet, rangée ; 2 octets, lignes 2 à 5
PIANO, R_PIANO = 4, 19                        # le do 1 (note 36) ; 5 rangées
NOTE_0, BLANCHES = 36, 36                     # 36 touches blanches : notes 36 à 96


def rvb(n):
    """Couleur du firmware (0 à 26) -> rouge, vert, bleu."""
    return NIVEAUX[n // 3 % 3], NIVEAUX[n // 9], NIVEAUX[n % 3]


class Page:
    def __init__(self):
        self.p = [[MARINE] * W for _ in range(H)]

    def texte(self, x, y, s, encre):
        for ch in s:
            for j, o in enumerate(X.DESSIN[ch]):
                for i in range(8):
                    if o >> 7 - i & 1:
                        self.p[y + j][x + i] = encre
            x += 8
        return x

    def bloc(self, x, y, larg, haut, encre):
        for j in range(y, y + haut):
            self.p[j][x:x + larg] = [encre] * larg

    def cadre(self, octet, rangee, colonnes, rangees):
        """Autour de ces octets : une ligne en haut, une en bas, un point de chaque côté."""
        x0, x1, y0, y1 = 4 * octet - 1, 4 * (octet + colonnes), 8 * rangee, 8 * (rangee + rangees) - 3
        for y in (y0, y1):
            self.bloc(x0, y, x1 - x0 + 1, 1, CYAN)
        for x in (x0, x1):
            self.bloc(x, y0, 1, y1 - y0 + 1, CYAN)


def noires():
    """Rang de la touche blanche à gauche de chaque touche noire."""
    return [k for k in range(BLANCHES - 1) if k % 7 not in (2, 6)]


def page():
    """Ce qui ne bouge jamais."""
    d = Page()
    d.texte(0, 0, X.NOM, JAUNE)
    d.texte(272, 0, "MIDI", BLANC)
    x, y = 4 * VOYANT[0], 8 * VOYANT[1]
    d.bloc(x - 1, y + 1, 10, 6, CYAN)
    d.bloc(x, y + 2, 8, 4, MARINE)
    d.bloc(0, 10, W, 2, JAUNE)
    d.texte(4 * GAUCHE, 8 * R_SORTIE - 8, X.SORTIE, BLANC)
    for o, r in ((GAUCHE, R_OSC), (DROITE, R_OSC), (GAUCHE, R_FILTRE), (DROITE, R_FILTRE)):
        d.cadre(o, r, COLONNES, RG_PANNEAU)
    d.cadre(GAUCHE, R_SORTIE, DROITE + COLONNES - GAUCHE, RG_SORTIE)
    y = 8 * R_PIANO
    for k in range(BLANCHES):
        d.bloc(4 * PIANO + 8 * k, y, 7, 39, BLANC)         # (une ligne vide avant l'aide)
    for k in noires():
        d.bloc(4 * PIANO + 8 * k + 5, y, 5, 24, MARINE)
    return d.p


# --- la mémoire de l'écran ----------------------------------------------------------------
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


if __name__ == "__main__":
    p = page()
    assert points(memoire(p)) == p
    png(sys.argv[1], p)
