"""demos.py : les partitions des cinq démos, et la mélodie jouée par la puce seule.

Une partition est une liste de lignes ; le moteur calcule une onde par ligne,
32 fois par seconde (R tranches de 64 µs).  Une double croche dure RANG lignes.

Les voies de la puce : B (au centre) joue l'onde, A la sous-basse, C la
batterie.  Dans cette maquette, les enveloppes, le LFO et les notes sont
calculés ici, d'avance ; le futur synthé les calculera sur le CPC.
"""
import numpy as np

from ondes import (ACCORD, COUPE, FE, FM, NF, NQ, SCIE, SCIE_ACCORD, SCIE_DOUCE, accorder, f_pour)

R = 488                       # tranches de 64 µs par ligne : 31,232 ms
RANG = 4                      # lignes par double croche : 120 à la noire
LIGNES = 256                  # 4 mesures, 8 s ; la démo tourne en boucle
MMAX = 119                    # cycle le plus long que R permet


def freq(n):
    return 440 * 2 ** ((n - 69) / 12)


def periode(f):
    return max(1, min(4095, int(round(62500 / f))))


class Puce:
    """Les voies A et C (sous-basse, batterie) : 7 écritures par ligne au plus."""
    MAX = 7

    def __init__(self, **r):
        self.vu, self.attente = {}, []
        self.mettre(**r)

    def mettre(self, **r):
        self.attente += [(int(k[1:]), int(v)) for k, v in r.items()]

    def grave(self, f, vol):
        self.mettre(r0=periode(f) & 255, r1=periode(f) >> 8, r8=vol)

    def ligne(self):
        d = dict(self.attente)
        self.attente = []
        now = [(r, v) for r, v in d.items() if self.vu.get(r) != v]
        assert len(now) <= self.MAX, now
        self.vu.update(now)
        return now


# Mélangeur (registre 7) : un bit à 0 ouvre.  Le carré A est toujours ouvert.
MUET, GROSSE, BRUIT = 0b111110, 0b111010, 0b011110


def batterie(puce, coups):
    """La voie C, une fois par ligne : (coup, lignes écoulées)."""
    c, a = coups
    if c == "K" and a < 5:
        f = [190, 105, 68, 50, 47][a]
        puce.mettre(r7=GROSSE, r10=[13, 13, 12, 10, 7][a], r4=periode(f) & 255, r5=periode(f) >> 8)
    elif c == "S" and a < 5:
        puce.mettre(r7=BRUIT, r6=8, r10=[13, 11, 10, 7, 4][a])
    elif c == "H" and a < 2:
        puce.mettre(r7=BRUIT, r6=1, r10=[10, 5][a])
    elif c == "O" and a < 4:
        puce.mettre(r7=BRUIT, r6=1, r10=[11, 9, 6, 3][a])
    else:
        puce.mettre(r7=MUET, r10=0)


def coup(grille, k):
    """(coup, lignes écoulées depuis) à la ligne k de la mesure."""
    p = max([p for p in grille if p <= k // RANG], default=None)
    return ("-", 99) if p is None else (grille[p], k - p * RANG)


POUM = {0: "K", 2: "H", 4: "S", 6: "H", 7: "H", 8: "K", 10: "K", 11: "H", 12: "S", 14: "O"}


def ligne(f, demi=None, dephase=0.0, **k):
    """Une ligne : cycle de M points, deux oscillateurs (images a et b, phases pa et pb),
    coupure f, amortissement q, atténuation att (0 à 15), écritures de la puce."""
    K, M, d, _ = accorder(f, MMAX, demi)
    pas = int(round(K * 65536 / M)) & 0xFFFF
    L = dict(M=M, demi=d, sa=pas, sb=pas, pa=0, pb=int(dephase * 256) & 255, a=SCIE, b=SCIE,
             f=NF - 1, q=NQ - 1, att=0, puce=[], hz=f, cad=FE / (2 if d else 1))
    L.update(k)
    return L


def depart():
    return Puce(r7=MUET, r8=0, r10=0)


def acide():
    """Une ligne de basse : l'enveloppe ferme le filtre, l'accent l'ouvre, le glissé relie les notes."""
    motif = [(36, 1, 0), (36, 0, 0), (48, 0, 0), (36, 0, 1), (39, 1, 0), (36, 0, 0), (46, 0, 1), (48, 1, 0),
             (36, 0, 0), (36, 1, 0), (43, 0, 1), (41, 0, 0), (39, 1, 0), (None, 0, 0), (37, 0, 1), (36, 0, 0)]
    P, puce, f0, cut, att = [], depart(), freq(36), 0, 15
    for t in range(LIGNES):
        k = t % (16 * RANG)
        n, acc, gl = motif[k // RANG]
        age, avant = k % RANG, motif[(k // RANG - 1) % 16]
        if n is not None:
            f0 = f0 + (freq(n) - f0) * 0.68 if avant[2] and age < 2 else freq(n)
            if age == 0 and not avant[2]:
                cut = 1.0 if acc else 0.7
            att = 0 if acc else 1
        cut *= 0.84 if acc else 0.745
        if n is None or (age == RANG - 1 and not gl):
            att = min(15, att + 5)
        hz = 210 * 2 ** (1.0 * t / LIGNES + 3.5 * cut)
        L = ligne(f0, demi=1, q=11, att=att)
        puce.grave(f0, 0 if n is None else 8)
        batterie(puce, coup(POUM, k))
        L.update(f=f_pour(hz, L["cad"], 11), puce=puce.ligne())
        P.append(L)
    return P


def wobble():
    """Un LFO ouvre et ferme le filtre et fait défiler la table ; il change de vitesse."""
    notes, rythme = [36, 36, 39, 37], [2, 3, 4, 6, 2, 4, 3, 6]
    P, puce, ph = [], depart(), 0.0
    for t in range(LIGNES):
        k = t % (16 * RANG)
        f0 = freq(notes[t // (16 * RANG) % 4])
        if t % (8 * RANG) == 0:
            ph = 0.0
        lfo = 0.5 - 0.5 * np.cos(2 * np.pi * ph)
        ph += rythme[t // (8 * RANG) % 8] / (8 * RANG)
        L = ligne(f0, demi=1, dephase=0.01125 * t, q=9, a=FM + int(round(3 + 27 * lfo)), b=SCIE)
        puce.grave(f0, 10)
        batterie(puce, coup({0: "K", 4: "H", 8: "S", 11: "H", 12: "H", 14: "K"}, k))
        L.update(f=f_pour(140 * 2 ** (4.1 * lfo), L["cad"], 9), puce=puce.ligne())
        P.append(L)
    return P


def voix():
    """Les deux oscillateurs lisent la table des voyelles ; le filtre est grand ouvert."""
    notes = [(50, 6), (53, 2), (55, 4), (53, 4), (48, 6), (50, 2), (48, 8), (50, 6), (53, 2), (57, 4), (55, 4),
             (53, 4), (52, 4), (50, 8)]
    P, puce, pos, t = [], depart(), 0.0, 0
    for n, d in notes:
        for j in range(d * RANG):
            pos = (pos + 0.45) % 62
            img = int(round(pos if pos <= 31 else 62 - pos))
            fin = d * RANG - j
            att = max([2, 1, 0][min(j, 2)], 9 - 4 * fin if fin < 3 else 0)
            puce.grave(freq(n) / 2, 7)
            batterie(puce, ("-", 99))
            P.append(ligne(freq(n), demi=0, dephase=0.00625 * t, a=img, b=img, att=att, puce=puce.ligne()))
            t += 1
    return P


def unisson():
    """Deux scies un peu désaccordées, en arpège ; le filtre s'ouvre peu à peu."""
    acc = [(57, 60, 64, 69), (53, 57, 60, 65), (48, 52, 55, 60), (55, 59, 62, 67)]
    P, puce = [], depart()
    for t in range(LIGNES):
        k = t % (16 * RANG)
        c = acc[t // (16 * RANG) % 4]
        pos, age = divmod(k, RANG)
        f0 = freq(c[[0, 1, 2, 3, 2, 1, 2, 3, 0, 1, 2, 3, 2, 3, 2, 1][pos]])
        L = ligne(f0, demi=0, dephase=0.05 * t, q=6, att=[0, 0, 1, 3][age], a=SCIE_DOUCE, b=SCIE_DOUCE)
        puce.grave(freq(c[0] - 24), 10 if pos % 4 else 7)
        batterie(puce, coup(POUM, k))
        L.update(f=f_pour(450 * 2 ** (3.1 * t / LIGNES) * (1 + 0.9 * np.exp(-1.25 * age)), L["cad"], 6), puce=puce.ligne())
        P.append(L)
    return P


def accords():
    """Un doigt, trois notes : le cycle contient 4, 5 et 6 périodes, l'accord majeur."""
    fond = [64, 64, 67, 69]
    P, puce, age = [], depart(), 99
    for t in range(LIGNES):
        k = t % (16 * RANG)
        pos, j = divmod(k, RANG)
        age = 0 if (j == 0 and pos in (0, 3, 6, 10, 12, 14)) else age + 1
        n = fond[t // (16 * RANG) % 4]
        M = int(round(2 * FE / freq(n)))              # 4 périodes à mi-cadence
        L = ligne(freq(n), demi=1, q=7, att=min(15, [0, 0, 1, 3, 5, 7, 10, 13][min(age, 7)]), a=SCIE_ACCORD, b=ACCORD)
        L.update(M=M, sa=int(round(65536 * 4 / M)) & 0xFFFF, sb=int(round(65536 / M)) & 0xFFFF)
        puce.grave(freq(n - 36), 10 if pos % 4 else 7)
        batterie(puce, coup({0: "K", 2: "O", 4: "K", 6: "O", 8: "K", 10: "O", 12: "K", 14: "O"}, k))
        L.update(f=f_pour((350 + 500 * t / LIGNES) * 2 ** (2.6 * np.exp(-age / 1.76)), L["cad"], 7), puce=puce.ligne())
        P.append(L)
    return P


# nom : (partition, banque des ondes, saturation, gain de sortie)
DEMOS = {"acide": (acide, 4, ("droite", 1.0), 0.60),
         "wobble": (wobble, 4, ("sature", 1.6), 0.85),
         "voix": (voix, 6, ("sature", 1.9), 1.10),
         "unisson": (unisson, 6, ("droite", 1.0), 0.95),
         "accords": (accords, 6, ("droite", 1.0), 0.95)}


def carre():
    """La mélodie d'« acide » jouée par le carré de la puce (voie B), comme dans MIDITEST :
    pour chaque ligne, les écritures de la puce."""
    L2 = []
    for L in acide():
        p = periode(L["hz"])
        L2.append([(2, p & 255), (3, p >> 8), (9, max(0, 13 - L["att"]))]
                  + [(r, v & ~2 if r == 7 else v) for r, v in L["puce"]])
    return L2


def coupure_hz(L):
    """Pour l'affichage : la coupure en Hz (0 = grand ouvert)."""
    return 0 if L["f"] == NF - 1 else float(COUPE[L["f"]] * L["cad"])
