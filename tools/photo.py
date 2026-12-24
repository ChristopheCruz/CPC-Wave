"""photo.py : l'écran du CPC simulé, tel que le moniteur le montre à cet instant.

    photo(cpc)              -> un tableau de 272 x 384 x 3 octets (bordure comprise)
    enregistrer(chemin, p)  -> un fichier PNG

Le mode, les encres, la bordure et quatre registres du contrôleur vidéo sont suivis :
R1 (caractères par rangée), R6 (rangées visibles), R12 et R13 (début de l'image).
"""
import struct
import zlib

import numpy as np

# circuit vidéo : numéro -> niveaux de rouge, vert, bleu (0, 1, 2)
RVB = [(1, 1, 1), (1, 1, 1), (0, 2, 1), (2, 2, 1), (0, 0, 1), (2, 0, 1), (0, 1, 1), (2, 1, 1), (2, 0, 1), (2, 2, 1), (2, 2, 0), (2, 2, 2),
       (2, 0, 0), (2, 0, 2), (2, 1, 0), (2, 1, 2), (0, 0, 1), (0, 2, 1), (0, 2, 0), (0, 2, 2), (0, 0, 0), (0, 0, 2), (0, 1, 0), (0, 1, 2),
       (1, 0, 1), (1, 2, 1), (1, 2, 0), (1, 2, 2), (1, 0, 0), (1, 0, 2), (1, 1, 0), (1, 1, 2)]
COULEURS = np.array([[(0, 128, 255)[x] for x in c] for c in RVB], np.uint8)
GAUCHE, HAUT = 32, 36                         # la bordure


def _tables():
    """octet -> 8 points de large, pour les modes 0, 1 et 2"""
    b = np.arange(256)
    bit = lambda n: b >> n & 1                # noqa: E731
    m0 = [bit(7) | bit(3) << 1 | bit(5) << 2 | bit(1) << 3, bit(6) | bit(2) << 1 | bit(4) << 2 | bit(0) << 3]
    m1 = [bit(7 - k) | bit(3 - k) << 1 for k in range(4)]
    return [np.stack([x for x in m0 for _ in range(4)], 1), np.stack([x for x in m1 for _ in range(2)], 1), np.stack([bit(7 - k) for k in range(8)], 1)]


MODES = _tables()


def photo(c):
    """La moitié des points du mode 2 en largeur : 320 x 200, plus la bordure."""
    mem = np.frombuffer(bytes(c.mem[0:0x10000]), np.uint8)
    p = np.full((200 + 2 * HAUT, 640 + 4 * GAUCHE), 16, np.int64)
    debut = c.crtc.get(12, 0x30) << 8 | c.crtc.get(13, 0)
    larg = min(c.crtc.get(1, 40), 48)
    for r in range(min(c.crtc.get(6, 25), 33)):
        ma = debut + r * c.crtc.get(1, 40)
        a = np.array([((ma + k & 0x3000) << 2 | (ma + k & 0x3FF) << 1) + o for k in range(larg) for o in (0, 1)])
        for l in range(8):
            y = HAUT + 8 * r + l
            if y < len(p):
                x = MODES[min(c.mode_video, 2)][mem[a + 0x800 * l]].reshape(-1)[:640 + 2 * GAUCHE]
                p[y, 2 * GAUCHE:2 * GAUCHE + len(x)] = x
    return COULEURS[np.array(c.encres)][p][:, ::2]


def enregistrer(chemin, p, ech=2):
    p = np.repeat(np.repeat(p, ech, 0), ech, 1)
    h, l, _ = p.shape
    brut = np.concatenate([np.zeros((h, 1), np.uint8), p.reshape(h, -1)], 1).tobytes()

    def bloc(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    with open(chemin, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + bloc(b"IHDR", struct.pack(">IIBBBBB", l, h, 8, 2, 0, 0, 0)) + bloc(b"IDAT", zlib.compress(brut, 6))
                + bloc(b"IEND", b""))
