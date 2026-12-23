"""gen_donnees.py : les données de la disquette d'essai.

    build/ondes1.bin   banque 4 : 64 images (sinus... impulsion, puis FM)
    build/ondes2.bin   banque 6 : 35 images (voyelles, scies douces, accord)
    src/donnees.asm    les six sons compressés, les constantes du filtre

Un son = 36 pages de 256 octets, compressées une par une : 3 tables (saturation,
niveaux, erreurs) et les 33 premiers octets des 256 lignes de la partition,
rangés par colonne (tous les premiers octets, puis tous les deuxièmes...).  Le
Z80 complète les 5 derniers : la barre de progression et l'adresse suivante.

    python tools/gen_donnees.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import demos  # noqa: E402
import gen_moteur as gm  # noqa: E402
import ondes  # noqa: E402
from lz import lz_pack, lz_unpack  # noqa: E402

COLONNES = 33                 # octets par ligne donnés ici (les 5 autres : le Z80)
SONS = ["carre"] + list(demos.DEMOS)


def attente(M, fixes):
    """Tours d'attente (2 tranches chacun) pour que la ligne dure R tranches."""
    libre = demos.R - fixes - 2 * ((M + 1) // 2) - 2 * M
    assert libre >= 2 and libre % 2 == 0, (M, libre)
    return libre // 2


def lignes(nom, fixes):
    """Les 33 premiers octets de chaque ligne."""
    P, r7, L2 = demos.DEMOS[nom][0](), None, []
    for i, L in enumerate(P):
        avant, M = P[i - 1], L["M"]                    # P[-1] : la démo tourne en boucle
        r7 = dict(L["puce"]).get(7, r7)
        ecr = L["puce"] + [(7, r7)] * (7 - len(L["puce"]))      # compléter sans rien changer
        debut = 256 - M
        haut = i % 2 == 0                              # la moitié de page de cette onde
        b = [avant["att"], 0x7E if avant["demi"] else 0x6E]
        for r, v in ecr:
            b += [r, v]
        b += [debut, debut & 254, debut | 128 if haut else debut & 127, 0xFB if haut else 0xBB,
              L["sa"] & 255, L["sa"] >> 8, L["sb"] & 255, L["sb"] >> 8, L["pa"], L["pb"],
              0x40 + L["a"], 0x40 + L["b"], 0x40 + 2 * L["f"], gm.Q0 + L["q"], attente(M, fixes)]
        pas = M * 256 // 40                            # le dessin : 40 points de l'onde
        b += [pas & 255, pas >> 8]
        assert len(b) == COLONNES and all(0 <= x < 256 for x in b), b
        L2.append(bytes(b))
    return L2


def lignes_puce():
    """La mélodie jouée par la puce : dix écritures par ligne."""
    L2, r7 = [], None
    for ecr in demos.carre():
        assert [r for r, _ in ecr[:3]] == [2, 3, 9]    # le dessin suit le volume (octet 7)
        r7 = dict(ecr).get(7, r7)
        ecr = ecr + [(7, r7)] * (10 - len(ecr))
        b = [0, 0] + [x for e in ecr for x in e]
        L2.append(bytes(b + [0] * (COLONNES - len(b))))
    return L2


def pages(nom, fixes):
    """Les 36 pages d'un son."""
    if nom == "carre":
        T, L = [bytes(256)] * 3, lignes_puce()
    else:
        _, _, forme, gain = demos.DEMOS[nom]
        T, L = [ondes.table_forme(*forme), *ondes.table_sortie(gain)], lignes(nom, fixes)
    assert len(L) == 256
    return T + [bytes(l[c] for l in L) for c in range(COLONNES)]


def constantes():
    """Pour chaque table du filtre : valeur au point -128 et pas, sur 32 bits.
    Une table = la partie haute (16 bits) de : départ + pas x (v + 128)."""
    t = []
    for i in range(ondes.NF):
        c = ondes.pas_f(i)
        t.append(((c >> 1) + 0x8000 - 128 * c, c))
    for i in range(ondes.NQ):
        c = -ondes.pas_q(i)
        t.append(((c >> 1) - 128 * c, c))
    return [(a & 0xFFFFFFFF, b & 0xFFFFFFFF) for a, b in t]


def octets_asm(data):
    return "".join("        db %s\n" % ",".join("#%02X" % b for b in data[i:i + 24]) for i in range(0, len(data), 24))


def ecrire():
    fixes = gm.fixes()
    os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
    tailles = {}
    for n, (banque, images) in enumerate(sorted(ondes.banques().items()), 1):
        data = b"".join(ondes.octets(i) for i in images)
        with open(os.path.join(ROOT, "build", "ondes%d.bin" % n), "wb") as f:
            f.write(data)
        tailles["ondes%d" % n] = len(data)
    s = ["; Fichier généré par tools/gen_donnees.py - ne pas modifier à la main.\n",
         "; Les six sons (voir ce fichier pour le format) et les constantes du filtre.\n",
         "SONS_N  equ %d\nCOLONNES equ %d\nLIGNES  equ %d\nDUREE   equ %d              ; NOP par ligne\n\n"
         % (len(SONS), COLONNES, demos.LIGNES, demos.R * 64),
         "sons:                           ; données, banque des ondes\n"]
    for n in SONS:
        s.append("        dw son_%s : db #%02X\n" % (n, 0xC0 if n == "carre" else 0xC0 + demos.DEMOS[n][1]))
    for n in SONS:
        P = pages(n, fixes)
        paq = [lz_pack(p) for p in P]
        assert all(lz_unpack(q, 256) == p for p, q in zip(P, paq))
        data = b"".join(paq)
        tailles[n] = len(data)
        s.append("son_%s:\n%s" % (n, octets_asm(data)))
    s.append("sinus_n:                        ; le dessin du menu : un sinus, 40 niveaux\n"
             + octets_asm([int(round(7.5 + 7.5 * math.sin(2 * math.pi * k / 40))) for k in range(40)]))
    s.append("filtre_t:                       ; 32 tables f, 16 tables q : départ, pas (32 bits)\n")
    s.append(octets_asm(b"".join(a.to_bytes(4, "little") + b.to_bytes(4, "little") for a, b in constantes())))
    with open(os.path.join(ROOT, "src", "donnees.asm"), "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(s))
    return tailles


if __name__ == "__main__":
    t = ecrire()
    print("OK : " + ", ".join("%s %d" % x for x in t.items()), "; sons compressés :",
          sum(v for k, v in t.items() if not k.startswith("ondes")), "octets")
