"""musique.py : les airs de la démo de Noël."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from partition import Partie  # noqa: E402


def essai():
    p = Partie("Essai", 300)
    p.regle(0, son=6, basse="ronde", accord="plaque")
    p.melodie(0, "B4e B4e B4q | B4e B4e B4q | B4e D5e G4e A4e | B4h | C5e C5e C5e C5e | C5e B4e B4q | D5e D5e C5e A4e | G4h", porte=.8)
    p.basse(0, "G2q D2q G2q D2q G2q D2q G2q D2q C2q G2q G2q D2q D2q A2q G2q G2q", porte=.6)
    for m in range(8):
        p.batterie(24 * m, "KhSh", 6)
        p.accord(24 * m + 18, ["G", "G", "G", "G", "C", "G", "D7", "G"][m])
    return p


AIRS = [essai()]
