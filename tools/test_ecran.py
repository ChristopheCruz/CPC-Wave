"""test_ecran.py : l'écran et le clavier du CPC pendant que le moteur joue.

    jeu         des notes, des sons, des pages au hasard : l'écran entier, point par point, contre tools/panneau.py
    repos       au silence, chaque son choisi montre ses propres courbes, tracées jusqu'au bout
    accords     trois voix dans leurs cadres, leur mélange, trois touches au piano
    éditeur     des réglages au hasard : chaque touche fait ce que dit tools/reglages.py, l'écran le montre, le moteur suit
    nommer, commandes, quitter, touches, lettres

Dans tous, chaque courbe est comparée à ce qu'elle doit montrer au moment où elle vient d'être relevée
(Curieux), et la cadence du son est vérifiée.

    LANGUE=fr RASM=... python tools/test_ecran.py [nom d'un essai...]
"""
import os
import random
import sys
import time
from collections import Counter
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import banc  # noqa: E402
import banques as B  # noqa: E402
import courbes as K  # noqa: E402
import dessin as D  # noqa: E402
import gen_accords as A  # noqa: E402
import gen_ecran as E  # noqa: E402
import gen_fenetre as F  # noqa: E402
import gen_moteur as G  # noqa: E402
import ondes as O  # noqa: E402
import panneau as P  # noqa: E402
import reglages as R  # noqa: E402
import sons as S  # noqa: E402
import textes as X  # noqa: E402

MS = 1000


def signe(v):
    return v - 256 if v > 127 else v


# --- ce que chaque courbe doit montrer, à l'instant où elle vient d'être relevée ----------------------------------------
# Chaque fonction : (banc, cadre) -> la limite la plus haute et la plus basse permises, pour chaque colonne
def exact(l):
    return l, l


def fenetre(c, valeurs, marge):
    """valeurs : pour chaque colonne, plusieurs hauteurs possibles (0 à 1) ; marge en lignes."""
    l = [[D.limite(c, v) for v in vs] for vs in valeurs]
    return [min(x) - marge for x in l], [max(x) + marge for x in l]


def op(b, nom):
    return b.c.mem[b.sym[nom] + 1]


def image(b, c, page, banque):
    d = b.c.bank_peek(banque & 7, page << 8, 256)
    return exact([D.limite(c, (max(-63, min(63, signe(d[x * round(65536 / c.n) >> 8]))) + 63) / 126) for x in range(c.n)])


def onde_a(b, c):
    return image(b, c, op(b, "M_FA1"), op(b, "M_BK"))


def onde_b(b, c):
    return image(b, c, op(b, "M_FB1"), op(b, "M_BK"))


def forme_lfo(b, c):
    return image(b, c, G.LFO0 + b.v("s_lfof"), 7)


def sortie(b, c):
    """L'onde que la puce joue : ses volumes, un point de plus ou de moins."""
    debut, points, n, o = b.v("m_debj"), b.v("m_fin") - b.v("m_debj") + 1, min(7, op(b, "M_N")), b.lire(E.ONDE << 8, 256)

    def hauteur(i):
        v = o[debut + min(points - 1, max(0, i))]
        u = 0 if v & 0x10 else float(O.DAC[v & 15])
        if v & 0x10 and n == 0 or u == 0 and n == 7:    # aucune note encore, ou presque plus rien : une ligne droite
            return .5
        return .5 + E.AFFICHAGE * (u - E.centre(n))
    return fenetre(c, [[hauteur(int(x * points / c.n) + j) for j in (-1, 0, 1)] for x in range(c.n)], 0)


def filtre(b, c):
    """La réponse théorique, à un dixième d'octave près."""
    q, coupe = op(b, "M_FLQ") & 15, max(0, op(b, "M_FL2") - 0x40 - b.v("dcad"))
    if q == 15:
        return fenetre(c, [[float(E.hauteur(0))]] * c.n, 1)
    fc = O.COUPE[0] * O.FE * 2 ** (coupe * 5.95 / 2 / (O.NF - 2))
    f = E.F_BAS * (E.F_HAUT / E.F_BAS) ** (np.arange(c.n) / (c.n - 1))
    o = np.log2(f / fc)
    # autour de la bosse, la case montre son sommet : une fenêtre plus large
    return fenetre(c, [E.hauteur(E.reponse(O.amort(q & 14), b.v("s_type"), np.linspace(x - l, x + l, 41))).tolist()
                       for x in o for l in [.38 if abs(x) < .8 else .17]], 1)


def duree(v):
    """Un réglage de temps, en colonnes de 64 ms."""
    return 262144 / 2 ** (v / 8) / 64


def enveloppe(b, c):
    att, dec, sus, rel = (b.v("s_" + x) for x in ("att", "dec", "sus", "rel"))
    fin, plein = duree(att), 64                         # (en pas de 0,75 dB ; à 64, plus rien)
    k0 = next((x for x in range(c.n1) if (x + 1) * 1.0001 >= fin), None)       # le déclin commence à cette colonne

    def baisse(x):
        if k0 is None or x < k0:
            return -20 / .75 * np.log10(max(1e-3, min(1, (x + 1) / fin)))
        return min(sus, plein * max(0, x - k0) / duree(dec))
    reste = baisse(c.n1 - 1)
    tout = lambda x: baisse(x) if x <= c.n1 - 1 else min(plein, reste + plein * (x - c.n1 + 1) / duree(rel))        # noqa: E731
    ampl = lambda a: 0 if a >= plein else 10 ** (-a * .75 / 20)     # noqa: E731
    # (près du pied de l'attaque, un pas de la table vaut plusieurs lignes)
    return fenetre(c, [[ampl(max(0, tout(x) + e)) for e in (-1.1, 0, 1.1)] + ([(x + .5) / fin, (x + 1.5) / fin] if k0 is None or x < k0 else []) for x in range(c.n)], 1)


def enveloppe_2(b, c):
    att, dec, sus, rel = (b.v("s_" + x) for x in ("att2", "dec2", "sus2", "rel2"))
    expo = lambda p: 63 * (np.exp(-4 * min(1, max(0, p))) - np.exp(-4)) / (1 - np.exp(-4))      # noqa: E731
    k0 = next((x for x in range(c.n1) if (x + 1) * 1.0001 >= duree(att)), None)

    def valeur(x, d):
        if x >= c.n1:
            return valeur(c.n1 - 1, 0) * expo((x + d - c.n1 + 1) / duree(rel)) / 63
        if k0 is None or x < k0:
            return 63 - expo((x + d + 1) / duree(att))
        return sus + (63 - sus) * expo((x + d - k0) / duree(dec)) / 63
    return fenetre(c, [[max(0, min(63, valeur(x, d) + e)) / 63 for d in (-.2, 0, .2) for e in (-1.5, 1.5)] for x in range(c.n)], 1)


def carre(b, k, n):
    """La voix k : dans quelle moitié de sa période est chaque colonne ?  (son pas est celui de la note que joue la puce)"""
    pas, volume = b.v("aff_v", 6).to_bytes(6, "little")[2 * k:2 * k + 2]
    return [(x + 1) * pas >> 7 & 1 for x in range(n)], volume


def voix(k):
    def f(b, c):
        bas, volume = carre(b, k, c.n)
        m = dict(zip(A.CHAMPS, b.lire(A.VOIX + 32 * k, 32)))
        if not volume:                                  # (muette : deux limites confondues, au milieu)
            assert not m["veut"], (k, m)
            return exact([D.base(c) + 1] * c.n)
        n = (m["hal"] | m["hah"] << 8) >> 4             # la hauteur de cette voix, en demi-tons (test_accords.py : c'est celle de la puce)
        pas = b.v("aff_v", 6).to_bytes(6, "little")[2 * k]
        juste = [256 / 11 * K.freq(n) / K.freq(60) * 2. ** o for o in range(-6, 7)]                             # (à des octaves près)
        assert volume == m["veut"] and min(abs(pas - x) for x in juste) <= .501, ("voix", k, n, pas, volume)
        d = (volume + 1) * 5 >> 3
        return exact([D.base(c) - d + 2 * d * x + (d == 0) for x in bas])
    return f


def melange(b, c):
    v = [carre(b, k, c.n) for k in range(3)]
    q = [(volume + 1) >> 2 for _, volume in v]
    return exact([D.base(c) + (sum(q) % 2 == 0) + sum(q_ * (2 * bas[x] - 1) for q_, (bas, _) in zip(q, v)) for x in range(c.n)])


_J, _G = D.JEU, D.REGLAGE
FICHES = [(onde_a, _J["a"]), (onde_b, _J["b"]), (filtre, _J["f"]), (enveloppe, _J["e"]), (sortie, _J["s"]), (onde_a, _G["haut"]), (onde_b, _G["bas"]), (filtre, _G["filtre"]),
          (enveloppe, _G["env"]), (enveloppe_2, _G["env2"]), (None, _G["volume"]), (forme_lfo, _G["haut"]), (None, _G["bas"]), (sortie, _G["s"])] + [
    x for k in (0, 1) for x in [(voix(i), D.VOIX[k][i]) for i in range(3)] + [(melange, D.MELANGE[k])]]


class Curieux:
    """Regarde chaque courbe au moment où elle vient d'être relevée, et quand elle est tracée jusqu'au bout."""
    def __init__(self, b):
        self.b, self.vus, self.fautes, self.posee = b, Counter(), [], None
        b.arrets[b.sym["M_G_POSE"]] = self.pose
        b.arrets[b.sym["M_G_COLONNES"]] = self.direct
        b.arrets[b.sym["M_G_FINIE"]] = self.finie
        b.curieux = self

    def juger(self, nom, vu, mini, maxi):
        self.vus[nom] += 1
        faux = [(i, x, a, z) for i, (x, a, z) in enumerate(zip(vu, mini, maxi)) if not a <= x <= z]
        if faux:
            self.fautes.append("%.1f ms, son %d, %s : %d colonnes fausses, %s" % (self.b.c.t / MS, self.b.v("son"), nom, len(faux), faux[:4]))

    def pose(self):
        b = self.b
        n = (b.v("gr_f", 2) - b.sym["M_G_FICHES"]) // 8
        f, c = FICHES[n]
        self.posee = n, b.lire((E.VOULU << 8) + c.rang, c.n)
        self.juger("%s %d" % (f.__name__, c.n) if f.__name__ != "f" else "voix %d" % c.n, self.posee[1], *f(b, c))

    def finie(self):
        b = self.b
        if b.v("gr_dir") or b.v("gr_2"):
            return
        (n, limites), c = self.posee, FICHES[self.posee[0]][1]
        trace = b.lire((E.ANCIEN << 8) + c.rang, c.n)
        self.vus["tracées"] += 1
        if (b.v("gr_f", 2) - b.sym["M_G_FICHES"]) // 8 != n or trace != limites:
            self.fautes.append("%.1f ms, courbe %d mal finie : %s au lieu de %s" % (b.c.t / MS, n, list(trace), list(limites)))

    def direct(self):
        """Le volume ou le LFO : une colonne, et la suivante s'efface."""
        b = self.b
        if not b.v("gr_dir"):
            return
        k, volume = b.v("gr_k") - 1 & 31, b.v("vue") == 3
        c = _G["volume" if volume else "bas"]
        a = 10 ** (-min(b.v("e1_att"), 999) * .75 / 20) if volume else (signe(b.v("lfo")) + 63) / 126
        mini, maxi = fenetre(c, [[a]], int(volume))
        self.juger("volume" if volume else "lfo", b.lire((E.VOULU << 8) + c.rang + k, 1 + (k < 31)), mini + [D.base(c)], maxi + [D.base(c)])


# --- faire avancer le synthé -----------------------------------------------------------------------------------------
def preparer(sons=None, lien=True):
    b = banc.Banc(sons=sons)
    Curieux(b)
    b.pm.branche = lien
    if lien:
        b.pm.reglage(0, 8, 3)
    b.jouer(50 * MS)
    return b


def ou(b):
    a, n = max((a, n) for n, a in b.sym.items() if a <= b.c.m.pc)
    return "%s + %d, à %.1f ms" % (n, b.c.m.pc - a, b.c.t / MS)


def fin_de_ligne(b):
    """Avance jusqu'au début de la ligne suivante : aucun tracé n'est en cours."""
    c, a = b.c, b.sym["M_ECHANGE"]
    b.jouer(c.t + 70)
    t = c.t
    while c.m.pc != a:
        b.jouer(c.t + 1)
        assert c.t < t + 90 * MS, "le programme ne répond plus : " + ou(b)


def attendre(b, duree_):
    b.jouer(b.c.t + duree_ * MS)
    fin_de_ligne(b)


def etat(b):
    """Ce que les textes doivent dire, d'après la mémoire."""
    v = {x: b.v(x) for x in ("son", "mode", "sel", "curseur", "place", "message", "modif")}
    noms = [X.decoder(b.lire(F.SONS + 64 * i + S.LG, S.LG_NOM)) for i in range(128)]
    return P.Etat(noms, bloc=bloc(b), nom=nom(b), page=b.v("ed_page"), lien=b.v("lien_ok"), notes=b.lire(b.sym["AFF_N"], 3), **v)


def fini(b):
    """Tous les textes sont à jour."""
    return not (b.v("sale", 4) or b.v("tx_et") or b.v("cmd") or b.v("frappe") or b.v("aff_son") != b.v("son") or b.v("aff_n", 3) != b.v("cible_n", 3)
                or b.v("aff_lien") != b.v("lien_ok"))


def comparer(b):
    """L'écran entier ; les courbes d'après les limites que le programme dit avoir tracées."""
    fin_de_ligne(b)
    if not fini(b):
        return False                                   # les textes sont en train de changer
    vu, veut = b.c.peek(E.ECRAN, 0x4000), P.memoire(etat(b), dict(enumerate(b.lire(E.ANCIEN << 8, 192))))
    faux = [i for i in range(0x4000) if vu[i] != veut[i] and (i & 0x7FF) < 2000]
    assert not faux, ["octet %d, ligne %d : %02X au lieu de %02X" % ((i & 0x7FF) % 80, (i & 0x7FF) // 80 * 8 + (i >> 11), vu[i], veut[i]) for i in faux[:6]] + [len(faux)]
    return True


def calme(b, limite=1500):
    """Attend que les textes soient tous à jour, puis compare l'écran entier."""
    t = b.c.t
    while not comparer(b):
        attendre(b, 10)
        assert b.c.t < t + limite * MS, "les textes changent encore"


def tenir_tout(b, limite=3000):
    """Au silence, attend que les textes et les courbes soient à jour : pendant une douzaine de lignes, plus aucune à tracer."""
    t, n, vues = b.c.t, 0, None
    while n < 12:
        fin_de_ligne(b)
        if vues != b.curieux.vus["tracées"] or not fini(b) or b.v("gr_x"):
            n, vues, tout = 0, b.curieux.vus["tracées"], b.c.t
        n += 1
        assert b.c.t < t + limite * MS, "les courbes changent encore"
    assert comparer(b)
    return (tout - t) / MS


def verifier(b):
    assert not b.erreurs, b.erreurs[:3]
    assert not b.cadence(), b.cadence()[:4]
    assert not b.abime(), b.abime()[:4]
    assert not hasattr(b, "curieux") or not b.curieux.fautes, (len(b.curieux.fautes), b.curieux.fautes[:3])


def bloc(b):
    return b.lire(b.sym["S_" + S.CHAMPS[0].upper()], S.LG)


def nom(b):
    return X.decoder(b.lire(b.sym["S_NOM"], S.LG_NOM))


TOUTES = {**{k: v[:2] for k, v in E.COMMANDES.items()}, **E.BASSES, **E.HAUTES, **F.ALPHABET, **F.CHIFFRES, **F.AUTRES, "SHIFT": (2, 5)}


def appui(b, *noms, duree_=60):
    b.c.keys = {8 * TOUTES[n][0] + TOUTES[n][1] for n in noms}
    attendre(b, duree_)


def frapper(b, *noms):
    """Une touche après l'autre ; « SHIFT+BAS » : les deux ensemble."""
    for n in noms:
        appui(b, *n.split("+"))
        b.c.keys = set()
        attendre(b, 60)


# --- les essais ------------------------------------------------------------------------------------
def jeu(graine):
    """Des notes, des sons, des pages au hasard."""
    rng, b, n = random.Random(graine), preparer(), 0
    vues, pages = Counter(), rng.sample(range(1, 7), 6) * 7
    for i in range(40):
        t, x = b.c.t, rng.random()
        if x < .25:
            b.pm.reglage(t, 2, rng.randrange(96))
        elif x < .35:
            b.pm.reglage(t, rng.choice((0, 1, 4, 5)), rng.randrange(128))
        elif x < .6:
            frapper(b, "F%d" % pages.pop())
        elif x < .63:
            frapper(b, "TAB")
        b.pm.note(b.c.t, rng.randrange(20, 110), rng.randrange(1, 128))
        attendre(b, rng.choice((30, 60, 90, 250)))
        if i % 4 == 3:
            calme(b, 2500)                             # (une page entière s'écrit en 0,4 à 1,3 s pendant qu'une note joue)
            n += 1
        if rng.random() < .4:
            b.pm.relache(b.c.t)
            attendre(b, rng.choice((20, 60, 300)))
        n += comparer(b)
        vues[b.v("vue")] += 1
    b.pm.relache(b.c.t)
    attendre(b, 50)
    calme(b)
    verifier(b)
    assert n >= 20 and len(vues) == 6, (n, vues)       # (dix quand tout est calme, et une fois sur trois au milieu du jeu)
    return "%d écrans identiques, %d courbes justes, %d ondes" % (n, sum(b.curieux.vus.values()), len(b.ondes))


def repos(k):
    """Des sons choisis au silence, sans jouer : dans chaque page, leurs propres courbes, jusqu'au bout."""
    b, rng = preparer(), random.Random(k)
    durees = [tenir_tout(b)]
    for i in range(5):
        son = rng.randrange(96)
        b.pm.reglage(b.c.t, 2, son)
        attendre(b, 40)
        for vue in rng.sample(range(1, 7), 2):
            frapper(b, "F%d" % vue)
            durees.append(tenir_tout(b))
            assert b.v("aff_son") == son and b.v("vue") == vue - 1 and b.v("muet") and not b.ondes
    verifier(b)
    return "%d vues complètes ; la première en %.0f ms, les autres en %.0f au pire" % (len(durees), durees[0], max(durees[1:]))


def accords(k):
    """Des accords au hasard, et des sons riches entre eux : l'écran entier, les trois voix et leur mélange."""
    rng, b, n = random.Random(k), preparer(), 0
    b.pm.reglage(b.c.t, 2, 96 + rng.randrange(16))
    attendre(b, 300)
    tenues = []
    for i in range(30):
        t, x = b.c.t, rng.random()
        if x < .1:                                     # un autre son, d'un genre ou de l'autre
            b.pm.reglage(t, 2, rng.randrange(96, 112) if rng.random() < .7 else rng.randrange(96))
            attendre(b, 200)
        elif x < .25:
            frapper(b, "F%d" % rng.randrange(1, 7))
        if b.v("poly") and tenues and rng.random() < .5:
            b.pm.relache(b.c.t, tenues.pop(rng.randrange(len(tenues))))
        else:
            tenues.append(rng.randrange(30, 100))
            b.pm.note(b.c.t, tenues[-1], rng.randrange(1, 128))
        attendre(b, rng.choice((40, 60, 90, 250)))
        n += comparer(b)
    # un accord tenu, au son le plus simple : les trois voix à l'écran, au piano, et sur la puce
    b.pm.reglage(b.c.t, 2, 5)
    attendre(b, 200)
    b.pm.reglage(b.c.t, 2, 96)
    frapper(b, "F1")
    notes = sorted(rng.sample(range(36, 97), 3))
    for x in notes:
        b.pm.note(b.c.t, x, 100)
        attendre(b, 12)
    attendre(b, 900)
    calme(b)
    assert sorted(b.lire(b.sym["AFF_N"], 3)) == notes and all(b.c.ay[8 + v] for v in range(3))
    assert b.lire(b.sym["AFF_V"] + 1, 1)[0] == b.c.ay[8]
    verifier(b)
    return "%d écrans identiques, %d courbes justes" % (n, sum(b.curieux.vus.values()))


def touches(lien):
    """Chaque touche de note, sans puis avec le Pro Micro : la bonne note, puis le silence."""
    b, r = preparer(lien=lien), []
    calme(b)
    for do, rangee in ((E.DO_BAS, E.BASSES), (E.DO_HAUT, E.HAUTES)):
        for i, (touche, (l, bit)) in enumerate(rangee.items()):
            t = b.c.t
            b.c.keys = {8 * l + bit}
            while not b.v("porte"):
                b.jouer(b.c.t + 200)
                assert b.c.t < t + 150 * MS, "touche %s : pas vue" % touche
            r.append((b.c.t - t) / MS)
            assert b.v("note") == do + i, (touche, b.v("note"))
            b.jouer(b.c.t + 25 * MS)
            assert b.v("v_note") == do + i
            b.c.keys = set()
            t = b.c.t
            while b.v("porte"):
                b.jouer(b.c.t + 200)
                assert b.c.t < t + 150 * MS, "touche %s : reste tenue" % touche
    calme(b)
    verifier(b)
    return "%d touches, vues en %.0f ms, %.0f au pire" % (len(r), sum(r) / len(r), max(r))


def commandes():
    """La liste, les huit banques, les pages, l'octave, ESPACE, deux touches à la fois."""
    b, vus = preparer(lien=False), []
    calme(b)
    for i in range(17):
        frapper(b, "BAS")
        vus.append(b.v("son"))
        calme(b)
    assert vus == [(i + 1) % 16 for i in range(17)], vus
    frapper(b, "HAUT", "HAUT")
    assert b.v("son") == 15
    for touche, banque in [("DROITE", i % 8) for i in range(1, 9)] + [("GAUCHE", 7), ("GAUCHE", 6), ("DROITE", 7), ("DROITE", 0)]:
        frapper(b, touche)
        assert b.v("son") == 16 * banque + 15, (touche, b.v("son"))
        calme(b)
    for touche, vue in ("F4", 3), ("TAB", 4), ("TAB", 5), ("TAB", 0), ("F2", 1), ("ESC", 0), ("F6", 5), ("ESC", 0), ("RETURN", 1), ("F7", 1), ("F8", 1), ("F1", 0), ("F1", 0):
        frapper(b, touche)
        assert b.v("vue") == vue and b.v("mode") == (0 if not vue else 4 if vue == 5 else 1), (touche, b.v("vue"), b.v("mode"))
        calme(b)
    notes = []
    for geste in ("BAS", "BAS", "BAS", "HAUT", "HAUT", "HAUT", "HAUT", "HAUT"):
        frapper(b, "SHIFT+" + geste)
        appui(b, "Z")
        notes.append(b.v("note"))
        appui(b)
    assert notes == [36, 24, 24, 36, 48, 60, 72, 72] and b.v("son") == 15, (notes, b.v("son"))
    frapper(b, "SHIFT+BAS", "SHIFT+BAS")
    appui(b, "Q"), appui(b, "Q", "E")                  # la deuxième touche l'emporte ; relâcher la première ne coupe rien
    assert b.v("note") == 64 and b.v("porte")
    appui(b, "E")
    assert b.v("porte")
    appui(b, "E", "ESPACE")
    assert not b.v("porte")
    appui(b)
    t, n = b.c.t, b.v("son")                           # une flèche tenue se répète
    appui(b, "BAS", duree_=1500)
    pas = (b.v("son") - n) % 16
    appui(b)
    calme(b)
    verifier(b)
    return "16 sons, 8 banques, 6 pages, octaves %s, ESPACE, %d pas en 1,5 s" % (sorted(set(notes)), pas)


def quitter():
    """ESC demande, une autre touche annule, un second ESC : la puce se tait, le CPC redémarre."""
    b = preparer()
    calme(b)
    b.pm.note(b.c.t, 50, 127)
    attendre(b, 200)
    frapper(b, "ESC")
    calme(b)
    assert b.v("mode") == P.QUITTER
    frapper(b, "ESPACE")
    calme(b)
    assert b.v("mode") == P.JOUER
    frapper(b, "ESC")
    b.c.keys = {8 * TOUTES["ESC"][0] + TOUTES["ESC"][1]}
    t, c = b.c.t, b.c
    while c.m.pc != 0:
        c.step()
        assert c.t < t + 300 * MS
    assert [c.ay[r] for r in (7, 8, 9, 10)] == [0x3F, 0, 0, 0], c.ay
    return "%.0f ms, puce muette" % ((c.t - t) / MS)


def editeur(k, poly=False):
    """Des réglages au hasard, avec et sans SHIFT, pendant qu'on joue."""
    rng, b, n = random.Random(k), preparer(), 0
    calme(b)
    origine = rng.randrange(96) if not poly else 96 + rng.randrange(16)
    b.pm.reglage(b.c.t, 2, origine)
    pages = R.PAGES_ACCORDS if poly else R.PAGES_RICHE
    attendre(b, 200)
    frapper(b, "RETURN")
    assert b.v("mode") == P.REGLER and b.v("vue") == 1
    calme(b)
    vus = Counter()
    for i in range(60):
        x, page, sel, avant = rng.random(), b.v("ed_page"), b.v("sel"), bloc(b)
        rangs = [r for r, _ in R.reglages(pages[page])]
        assert sel in rangs, (page, sel)
        if x < .16:
            p = rng.choice([p for p in range(4) if p != page])
            frapper(b, "F%d" % (p + 2))
            assert b.v("ed_page") == p and b.v("sel") == 1 and b.v("vue") == p + 1
        elif x < .4:
            t = rng.choice(["HAUT", "BAS"])
            frapper(b, t)
            assert b.v("sel") == rangs[(rangs.index(sel) + (1 if t == "BAS" else -1)) % len(rangs)], (t, sel, b.v("sel"))
        elif x < .96:
            reglage, pas, t = pages[page][sel], rng.choice((1, 10)), rng.choice(["GAUCHE", "DROITE", "DROITE"])
            frapper(b, ("SHIFT+" if pas > 1 else "") + t)
            veut = R.modifier(reglage, avant, pas if t == "DROITE" else -pas)
            assert bloc(b) == veut, (reglage, t, pas, [(c, u, v, w) for c, u, v, w in zip(S.CHAMPS, avant, bloc(b), veut) if v != w])
            vus[reglage] += 1
        else:
            frapper(b, "DEL")
            assert bloc(b) == S.bloc(B.tous()[origine]) and not b.v("modif") and b.v("sel") == sel
        if rng.random() < .3:
            b.pm.note(b.c.t, rng.randrange(36, 90), 100)
        elif rng.random() < .5 and hasattr(b.pm, "derniere_note"):
            b.pm.relache(b.c.t, b.pm.derniere_note[0] if poly else None)
        n += comparer(b)
    calme(b)
    autre = 5 + 96 * (not poly)                        # un autre son, de l'autre genre : l'éditeur montre ses pages
    b.pm.reglage(b.c.t, 2, autre)
    attendre(b, 40)
    calme(b, 3000)
    assert b.v("son") == autre and bloc(b) == S.bloc(B.tous()[autre]) and not b.v("modif")
    frapper(b, "ESC")
    calme(b)
    assert b.v("mode") == P.JOUER
    verifier(b)
    return "%d réglages différents, %d écrans identiques, %d ondes" % (len(vus), n, len(b.ondes))


def tenue():
    """Une touche tenue : la valeur avance de plus en plus vite, sans dépasser."""
    b = preparer()
    calme(b)
    frapper(b, "F3", "BAS")                            # la coupure du filtre, de 0 à 54
    i = S.CHAMPS.index("coupe")
    frapper(b, "SHIFT+GAUCHE", "SHIFT+GAUCHE", "SHIFT+GAUCHE", "SHIFT+GAUCHE", "SHIFT+GAUCHE", "SHIFT+GAUCHE")
    assert bloc(b)[i] == 0
    vus = [0]
    b.c.keys = {8 * TOUTES["DROITE"][0] + TOUTES["DROITE"][1]}
    t = b.c.t
    while vus[-1] != 54:
        attendre(b, 5)
        if bloc(b)[i] != vus[-1]:
            vus.append(bloc(b)[i])
        assert b.c.t < t + 6000 * MS, vus
    duree_ = (b.c.t - t) / MS
    b.c.keys = set()
    pas = [y - x for x, y in zip(vus, vus[1:])]
    assert set(pas[:-1]) == {1, 4} and pas == sorted(pas[:-1]) + pas[-1:], pas
    attendre(b, 200)
    calme(b)
    verifier(b)
    return "de 0 à 54 en %.1f s : %d pas de 1, %d de 4" % (duree_ / 1000, pas.count(1), pas.count(4))


def nommer():
    """La page DISQUE : la place, écrire un nom, revenir au son d'origine."""
    b = preparer()
    calme(b)
    frapper(b, "F6", "BAS", "BAS", "BAS", "HAUT")
    assert b.v("mode") == P.DISQUE and b.v("place") == 2
    calme(b)
    frapper(b, "HAUT", "HAUT", "HAUT")
    assert b.v("place") == 15
    calme(b)
    frapper(b, "COPY")
    assert b.v("mode") == P.ECRIRE
    calme(b)
    frapper(b, "B")
    assert nom(b) == "B" + " " * 9, nom(b)             # (la première lettre efface l'ancien nom)
    frapper(b, *"ELLE", "ESPACE", *"XZ", "DEL", "7", "GAUCHE", "8", "F3")
    calme(b)
    assert nom(b) == "BELLE X83 ", nom(b)
    frapper(b, "RETURN")
    assert b.v("mode") == P.DISQUE and b.v("modif")
    calme(b)
    frapper(b, "COPY", "DROITE", "O")                  # (une flèche d'abord : on corrige)
    assert nom(b) == "BOLLE X83 ", nom(b)
    calme(b)
    frapper(b, "BAS")
    assert b.v("mode") == P.DISQUE and b.v("place") == 15
    frapper(b, "F1")
    calme(b)
    assert nom(b) == "BOLLE X83 " and b.v("vue") == 0  # (la liste garde le nom d'avant, le titre montre le nouveau)
    frapper(b, "F6", "DEL")
    calme(b)
    assert nom(b).strip() == X.capitales(S.SONS[0]["nom"]) and not b.v("modif")
    verifier(b)
    return "nom écrit, corrigé, son rétabli"


def lettres():
    """Chaque lettre que le clavier sait écrire se dessine comme il faut."""
    b, n = preparer(lien=False), 0
    calme(b)
    frapper(b, "F6")
    signes = {**F.ALPHABET, **F.CHIFFRES, **F.AUTRES}
    noms = list(signes)
    for i in range(0, len(noms), 9):
        frapper(b, "COPY", *noms[i:i + 9], "RETURN")
        calme(b)
        assert nom(b).rstrip() == "".join(noms[i:i + 9]), (nom(b), noms[i:i + 9])
        n += len(noms[i:i + 9])
    verifier(b)
    return "%d lettres" % n


ESSAIS = dict([("jeu %d" % k, lambda k=k: jeu(k)) for k in range(8)] + [("repos %d" % k, lambda k=k: repos(k)) for k in range(6)]
              + [("accords %d" % k, lambda k=k: accords(k)) for k in range(6)]
              + [("touches sans MIDI", lambda: touches(False)), ("touches avec MIDI", lambda: touches(True)),
                 ("commandes", commandes), ("quitter", quitter), ("nommer", nommer), ("lettres", lettres), ("tenue", tenue)]
              + [("éditeur %d" % k, lambda k=k: editeur(k)) for k in range(8)] + [("éditeur d'accords %d" % k, lambda k=k: editeur(50 + k, True)) for k in range(4)])


def lancer(nom_):
    t = time.time()
    try:
        return nom_, True, ESSAIS[nom_](), time.time() - t
    except Exception as e:                             # noqa: BLE001
        import traceback
        return nom_, False, "".join(traceback.format_exception(e)[-3:]).strip(), time.time() - t


if __name__ == "__main__":
    noms_ = [n for n in ESSAIS if not sys.argv[1:] or any(n == a or n.startswith(a + " ") for a in sys.argv[1:])]
    bons = 0
    with Pool(min(12, len(noms_))) as p_:
        for nom_, bon, texte, duree_ in p_.imap_unordered(lancer, noms_, chunksize=1):
            bons += bon
            print("%-5s %-20s %s (%.0f s)" % ("OK" if bon else "FAUTE", nom_, texte, duree_), flush=True)
    print("%d essais sur %d" % (bons, len(noms_)))
    sys.exit(bons != len(noms_))
