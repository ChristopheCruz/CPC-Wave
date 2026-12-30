"""test_ecran.py : l'écran et le clavier du CPC pendant que le moteur joue.

    image     l'écran entier, point par point, contre un dessin refait en Python
              à partir des réglages en mémoire : rien d'oublié, rien en trop
    courbes   chaque tiret à la bonne hauteur : oscillateurs, filtre, onde de sortie
    repos     au silence aussi, les cadres montrent le son choisi
    accords   les trois voix dans leurs cadres, leur mélange, trois touches au piano
    touches   les 32 touches de notes, les flèches, ESPACE, ESC

La cadence du son est vérifiée dans chaque essai.

    RASM=... python tools/test_ecran.py [nom d'un essai...]
"""
import os
import random
import sys
import time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import banc  # noqa: E402
import banques as B  # noqa: E402
import dessin as D  # noqa: E402
import gen_accords as A  # noqa: E402
import gen_donnees  # noqa: E402
import gen_ecran as E  # noqa: E402
import gen_fenetre as F  # noqa: E402
import ondes as O  # noqa: E402
import panneau as P  # noqa: E402
import reglages as R  # noqa: E402
import sons as S  # noqa: E402
import textes as X  # noqa: E402

MS = 1000


def preparer(sons=None, lien=True):
    b = banc.Banc(sons=sons)
    b.c.poke(E.ECRAN, gen_donnees.ecran(sons))
    b.pm.branche = lien
    b.jouer(50 * MS)
    return b


def fin_de_ligne(b):
    """Avance jusqu'au début de la ligne suivante : aucun tracé n'est en cours."""
    c, a = b.c, b.sym["M_ECHANGE"]
    b.jouer(c.t + 70)
    while c.m.pc != a:
        b.jouer(c.t + 1)


def attendre(b, duree):
    b.jouer(b.c.t + duree * MS)
    fin_de_ligne(b)


# --- l'image attendue ------------------------------------------------------------------------
def mots(b, a, n):
    return [b.c.mem[a + 2 * i] | b.c.mem[a + 2 * i + 1] << 8 for i in range(n)]


def poser(m, a, octet):
    for x in (a, (a & 0xC7FF) | ((a & 0x3800) + 0x800)):
        m[x - E.ECRAN] = octet


def etat(b):
    """Ce que les textes doivent dire, d'après la mémoire."""
    v = {x: b.v(x) for x in ("son", "mode", "sel", "curseur", "place", "message", "modif")}
    noms = [X.decoder(b.lire(F.SONS + 64 * i + S.LG, S.LG_NOM)) for i in range(128)]
    return P.Etat(noms, bloc=b.lire(b.sym["S_" + S.CHAMPS[0].upper()], S.LG), nom=X.decoder(b.lire(b.sym["S_NOM"], S.LG_NOM)), page=b.v("ed_page"), **v)


def attendu(b):
    """L'écran, d'après les listes de tirets et l'état affiché."""
    m = bytearray(D.memoire(D.page()))
    P.ecrire(m, etat(b))
    for a, n in ((E.OLD_A, 24), (E.OLD_B, 24), (E.OLD_F, 24), (E.OLD_S, 48)):
        for x in mots(b, a, n):
            poser(m, x, 0xF0)
    trio = mots(b, E.OLD_M, 72)
    for x in range(24):
        for k, encre in ((0, 0xFF), (1, 0x0F), (2, 0xF0)):       # LFO, enveloppe, volume : le dernier est dessus
            poser(m, trio[3 * x + 2 - k], encre)
    for n in b.lire(b.sym["AFF_N"], 3):
        if not n:
            continue
        while n < 36:
            n += 12
        while n > 96:
            n -= 12
        a, m1, m2 = D_PIANO[n - 36]
        for i in range(15):
            x = a + 80 * (i // 8) + 0x800 * (i % 8) - E.ECRAN
            m[x] ^= m1
            m[x + 1] ^= m2
    if b.v("aff_lien"):
        for l in range(2, 6):
            a = E.adresse(D.VOYANT[0], D.VOYANT[1], l) - E.ECRAN
            m[a] = m[a + 1] = 0xF0
    return bytes(m)


t = E.table_piano()
D_PIANO = [(t[4 * i] | t[4 * i + 1] << 8, t[4 * i + 2], t[4 * i + 3]) for i in range(61)]


def comparer(b):
    fin_de_ligne(b)
    if b.v("sale", 4) or b.v("pa_et") or b.v("cmd") or b.v("aff_son") != b.v("son"):
        return False                                   # les textes sont en train de changer
    vu, veut = b.c.peek(E.ECRAN, 0x4000), attendu(b)
    faux = [i for i in range(0x4000) if vu[i] != veut[i] and (i & 0x7FF) < 2000]
    assert not faux, ["#%04X : %02X au lieu de %02X" % (E.ECRAN + i, vu[i], veut[i]) for i in faux[:6]] + [len(faux)]
    return True


def verifier(b):
    assert not b.erreurs, b.erreurs[:3]
    assert not b.cadence(), b.cadence()[:4]
    assert not b.abime(), b.abime()[:4]


def tenir_tout(b):
    """Une note assez longue pour que chaque cadre soit tracé en entier."""
    while b.v("sale", 4) or b.v("pa_et"):
        attendre(b, 20)
    b.pm.note(b.c.t, 60, 100)
    attendre(b, 1000)
    b.pm.relache(b.c.t)
    attendre(b, 100)


# --- les essais ------------------------------------------------------------------------------------
def image(graine):
    """Un jeu au hasard : l'écran est comparé une trentaine de fois."""
    rng, b, n = random.Random(graine), preparer(), 0
    tenir_tout(b)
    for i in range(34):
        t = b.c.t
        x = rng.random()
        if x < .2:
            b.pm.reglage(t, 2, rng.randrange(16))
        elif x < .3:
            b.pm.reglage(t, rng.choice((0, 1, 4, 5)), rng.randrange(128))
        b.pm.note(t, rng.randrange(20, 110), rng.randrange(1, 128))
        attendre(b, rng.choice((30, 60, 90, 200)))
        if rng.random() < .5:
            b.pm.relache(b.c.t)
            attendre(b, rng.choice((20, 60, 200)))
        n += comparer(b)
    verifier(b)
    assert n > 20, n
    return "%d images identiques, %d ondes" % (n, len(b.ondes))


def repos():
    """Un son choisi au silence, sans jouer : ses propres images et son filtre s'affichent."""
    b, vus = preparer(), set()
    for i in [0] + random.Random(1).sample(range(1, 16), 15) + [0]:
        b.pm.reglage(b.c.t, 2, i)
        attendre(b, 130 if vus else 250)               # (au départ, tous les textes s'écrivent d'abord)
        assert b.v("aff_son") == i and b.v("muet") and not b.ondes
        r = dict(zip(S.CHAMPS, S.bloc(S.SONS[i])))
        for o, base, old in (("a", E.BASE_A, E.OLD_A), ("b", E.BASE_B, E.OLD_B)):
            image_o = b.c.bank_peek(r["banque"] & 7, r[o + "page"] + r[o + "base"] // 2 << 8, 256)
            for x, a in enumerate(mots(b, old, 24)):
                v = image_o[11 * x] - 256 * (image_o[11 * x] > 127)
                assert abs(hauteur_de(a, base, x, 13) - (max(-63, min(63, v)) + 63) / 126 * 12) <= .51, (S.SONS[i]["nom"], o, x)
        vu = [hauteur_de(a, E.BASE_F, x, 13) for x, a in enumerate(mots(b, E.OLD_F, 24))]
        x = 2 ** ((2 * np.arange(24) - .75 * (r["coupe"] & 0xFE)) / 1.5 * 5.95 / (O.NF - 2))
        q = b.c.mem[b.sym["M_FLQ"] + 1] & 15
        ecart = np.abs(np.array(vu) - np.clip(7 - 10 * np.log10((1 - x * x) ** 2 + (O.amort(q) * x) ** 2) / 3.6, 0, 12))
        assert len(set(vu)) == 1 if q == 15 else np.median(ecart) < .6 and ecart.max() < 2.6, (S.SONS[i]["nom"], q, vu)
        vus.add(i)
    verifier(b)
    return "%d sons montrés avant la première note" % len(vus)


def hauteur_de(a, base, x, n):
    """La position (0 en bas) du tiret d'adresse a, colonne x du cadre."""
    p = [p for p in range(n) if base + x + E.tiret(p, n) == a]
    assert len(p) == 1, "tiret égaré : #%04X" % a
    return p[0]


def courbes(k):
    """Son fixe, note tenue : les courbes affichées sont celles du moteur."""
    rng = random.Random(k)
    b = preparer([dict(nom="fixe", a=(0, rng.randrange(32), 31), b=(0, rng.randrange(32), 31), q=rng.randrange(0, 15), coupure=rng.randrange(5, 27) + rng.choice((0, .5)),
                       amp=(1, 16000, 0, 30), env2=(1, 300, 0, 100), vamp=0, suivi=0)])
    tenir_tout(b)
    b.pm.note(b.c.t, rng.choice((36, 45, 52, 60, 67, 79, 90)), 100)
    attendre(b, 900)
    assert comparer(b)
    m = b.c.mem
    op = lambda nom: m[b.sym[nom] + 1]                 # noqa: E731
    for o, base, old in (("A", E.BASE_A, E.OLD_A), ("B", E.BASE_B, E.OLD_B)):
        image_o = b.c.bank_peek(op("M_BK") & 7, op("M_F%s1" % o) << 8, 256)
        for x, a in enumerate(mots(b, old, 24)):
            v = image_o[11 * x] - 256 * (image_o[11 * x] > 127)
            veut = (max(-63, min(63, v)) + 63) / 126 * 12
            assert abs(hauteur_de(a, base, x, 13) - veut) <= .51, (o, x, v)
    # le filtre : la courbe théorique, à une demi-position près (et l'arrondi de la coupure)
    q, fl = op("M_FLQ") & 15, op("M_FL2") - 0x40
    vu = [hauteur_de(a, E.BASE_F, x, 13) for x, a in enumerate(mots(b, E.OLD_F, 24))]
    if q == 15:
        assert len(set(vu)) == 1, vu
    else:
        coupe, a = max(0, fl - b.v("dcad")), O.amort(q)
        x = 2 ** ((2 * np.arange(24) - .75 * coupe) / 1.5 * 5.95 / (O.NF - 2))
        veut = np.clip(7 - 10 * np.log10((1 - x * x) ** 2 + (a * x) ** 2) / 3.6, 0, 12)
        ecart = np.abs(np.array(vu) - veut)
        assert np.median(ecart) < .6 and ecart.max() < 2.6, (q, fl, vu, np.round(veut, 1))
    # la sortie : la photo d'une onde qui a joué
    vu = [hauteur_de(a, E.BASE_S, x, 17) for x, a in enumerate(mots(b, E.OLD_S, 48))]
    possibles = []
    for r in b.ondes[-24:]:
        n = len(r.niv)
        pas = int(n * 256 / 48)
        possibles.append([0 if r.niv[(i * pas) >> 8] & 0x10 else round(float(O.DAC[r.niv[(i * pas) >> 8] & 15]) * 16) for i in range(48)])
    assert any(vu[12 * i:12 * i + 12] == p[12 * i:12 * i + 12] for p in possibles for i in range(4)), vu
    assert all(any(vu[12 * i:12 * i + 12] == p[12 * i:12 * i + 12] for p in possibles) for i in range(4)), vu
    verifier(b)
    return "images %d et %d, coupure %d, résonance %d" % (op("M_FA1") - 0x40, op("M_FB1") - 0x40, fl, q)


def modulations():
    """Les trois courbes suivent ce que le moteur a calculé."""
    b = preparer([dict(nom="vivant", amp=(60, 700, 10, 100), env2=(80, 300, 20, 100), lfo=3.0, vamp=0)])
    b.pm.note(b.c.t, 60, 100)
    t0, col, vus = b.c.t, 0, 0
    while b.c.t < t0 + 1100 * MS:
        fin_de_ligne(b)
        x = b.v("mod_x")
        if x != col and b.v("etape") == 0:
            c = (x - 1) % 24
            trio = mots(b, E.OLD_M + 6 * c, 3)
            lfo = b.v("lfo")
            veut = [12 - round(((63 - (lfo - 256 * (lfo > 127))) >> 3) / 16 * 12), 12 - round(((63 - b.v("e2")) >> 2) / 16 * 12),
                    12 - round((b.v("e1_att") >> 2) / 16 * 12)]
            vu = [hauteur_de(a, E.BASE_M, c, 13) for a in reversed(trio)]
            assert vu == veut, (c, vu, veut)
            col, vus = x, vus + 1
    comparer(b)
    verifier(b)
    assert vus > 24, vus
    return "%d colonnes justes" % vus


def touches(lien):
    """Chaque touche de note, sans puis avec le Pro Micro : la bonne note, puis le silence."""
    b, r = preparer(lien=lien), []
    for do, rangee in ((E.DO_BAS, E.BASSES), (E.DO_HAUT, E.HAUTES)):
        for i, (nom, (l, bit)) in enumerate(rangee.items()):
            t = b.c.t
            b.c.keys = {8 * l + bit}
            while not b.v("porte"):
                b.jouer(b.c.t + 200)
                assert b.c.t < t + 150 * MS, "touche %s : pas vue" % nom
            r.append((b.c.t - t) / MS)
            assert b.v("note") == do + i, (nom, b.v("note"))
            b.jouer(b.c.t + 25 * MS)
            assert b.v("v_note") == do + i
            b.c.keys = set()
            t = b.c.t
            while b.v("porte"):
                b.jouer(b.c.t + 200)
                assert b.c.t < t + 150 * MS, "touche %s : reste tenue" % nom
    verifier(b)
    return "%d touches, vues en %.0f ms, %.0f au pire" % (len(r), sum(r) / len(r), max(r))


TOUTES = {**{k: v[:2] for k, v in E.COMMANDES.items()}, **E.BASSES, **E.HAUTES, **{k: v for k, v in F.LETTRES.items()}, **F.CHIFFRES, **F.AUTRES}


def appui(b, *noms, duree=60):
    b.c.keys = {8 * TOUTES[n][0] + TOUTES[n][1] for n in noms}
    attendre(b, duree)


def frapper(b, *noms):
    """Une touche après l'autre."""
    for n in noms:
        appui(b, n)
        b.c.keys = set()
        attendre(b, 60)


def calme(b, limite=1500):
    """Attend que les textes soient tous à jour, puis compare l'écran entier."""
    for _ in range(limite // 20):
        if comparer(b):
            return
        attendre(b, 20)
    raise AssertionError("les textes changent encore")


def commandes():
    """La liste, les huit banques, l'octave, ESPACE, deux touches à la fois."""
    b = preparer(lien=False)
    attendre(b, 200), appui(b, "Q", duree=1000), appui(b)      # (que chaque cadre soit tracé en entier)
    vus = []
    for i in range(17):
        frapper(b, "BAS")
        vus.append(b.v("son"))
        calme(b)
    assert vus == [(i + 1) % 16 for i in range(17)], vus
    frapper(b, "HAUT", "HAUT")
    assert b.v("son") == 15
    for i, touche in ((3, "F4"), (7, "F8"), (0, "TAB"), (1, "TAB"), (6, "F7"), (0, "F1")):
        frapper(b, touche)
        assert b.v("son") == 16 * i + 15, (touche, b.v("son"))
        calme(b)
    notes = []
    for geste in ("GAUCHE", "GAUCHE", "GAUCHE", "DROITE", "DROITE", "DROITE", "DROITE", "DROITE"):
        frapper(b, geste)
        appui(b, "Z")
        notes.append(b.v("note"))
        appui(b)
    assert notes == [36, 24, 24, 36, 48, 60, 72, 72], notes
    frapper(b, "GAUCHE", "GAUCHE")
    appui(b, "Q"), appui(b, "Q", "E")                  # la deuxième touche l'emporte ; relâcher la première ne coupe rien
    assert b.v("note") == 64 and b.v("porte")
    appui(b, "E")
    assert b.v("porte")
    appui(b, "E", "ESPACE")
    assert not b.v("porte")
    appui(b)
    t, n = b.c.t, b.v("son")                           # une flèche tenue se répète
    appui(b, "BAS", duree=1500)
    pas = (b.v("son") - n) % 16
    appui(b)
    calme(b)
    verifier(b)
    return "16 sons, 8 banques, octaves %s, ESPACE, %d pas en 1,5 s" % (sorted(set(notes)), pas)


def quitter():
    """ESC demande, une autre touche annule, un second ESC : la puce se tait, le CPC redémarre."""
    b = preparer()
    tenir_tout(b)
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


def bloc(b):
    return b.lire(b.sym["S_" + S.CHAMPS[0].upper()], S.LG)


def accords(k):
    """Des accords au hasard, et des sons riches entre eux : l'écran entier, puis les cadres des voix et leur mélange."""
    rng, b, n = random.Random(k), preparer(), 0
    b.pm.reglage(b.c.t, 8, 3)
    tenir_tout(b)
    b.pm.reglage(b.c.t, 2, 96 + rng.randrange(16))
    attendre(b, 300)
    tenues = []
    for i in range(30):
        t, x = b.c.t, rng.random()
        if x < .08:                                    # un autre son, d'un genre ou de l'autre
            b.pm.reglage(t, 2, rng.randrange(96, 112) if rng.random() < .7 else rng.randrange(16))
            attendre(b, 200)
        if b.v("poly") and tenues and rng.random() < .5:
            b.pm.relache(t, tenues.pop(rng.randrange(len(tenues))))
        else:
            tenues.append(rng.randrange(30, 100))
            b.pm.note(t, tenues[-1], rng.randrange(1, 128))
        attendre(b, rng.choice((40, 60, 90, 200)))
        n += comparer(b)
    # un accord tenu, au son le plus simple : tout ce que les cadres doivent montrer
    b.pm.reglage(b.c.t, 2, 5)
    attendre(b, 200)
    b.pm.reglage(b.c.t, 2, 96)
    attendre(b, 100)
    notes = sorted(rng.sample(range(36, 97), 3))
    for x in notes:
        b.pm.note(b.c.t, x, 100)
    attendre(b, 1200)
    assert comparer(b) and sorted(b.lire(b.sym["AFF_N"], 3)) == notes
    melange = [0] * 48
    for v, (base, old) in enumerate(((E.BASE_A, E.OLD_A), (E.BASE_B, E.OLD_B), (E.BASE_F, E.OLD_F))):
        m = dict(zip(A.CHAMPS, b.lire(A.VOIX + 32 * v, 32)))
        assert m["veut"] == b.c.ay[8 + v] > 0
        pas = max(5, ((m["hal"] | m["hah"] << 8) * 5 >> 6) - 34)
        h = 3 * (m["veut"] + 1) >> 3
        carre = [(pas * (x + 1) >> 7 & 1) for x in range(48)]
        vu = [hauteur_de(a, base, x, 13) for x, a in enumerate(mots(b, old, 24))]
        assert vu == [6 - h + 2 * h * c for c in carre[:24]], (v, vu)
        melange = [x + min(5, h) * c for x, c in zip(melange, carre)]
        assert 1 <= sum(x != y for x, y in zip(carre, carre[1:])) <= 34, (notes, pas)
    vu = [hauteur_de(a, E.BASE_S, x, 17) for x, a in enumerate(mots(b, E.OLD_S, 48))]
    assert vu == [round(p / 15 * 16) for p in melange], vu
    verifier(b)
    return "%d images identiques, trois voix et leur mélange" % n


def editeur(k, poly=False):
    """Des réglages au hasard : chaque touche fait ce que dit le modèle, l'écran le montre, le moteur suit."""
    rng, b, n = random.Random(k), preparer(), 0
    b.pm.reglage(b.c.t, 8, 3)
    if poly:
        tenir_tout(b)
    b.pm.reglage(b.c.t, 2, rng.randrange(16) + 96 * poly)
    pages = R.PAGES_ACCORDS if poly else R.PAGES_RICHE
    attendre(b, 200)
    tenir_tout(b)
    calme(b)
    frapper(b, "RETURN")
    assert b.v("mode") == P.REGLER
    calme(b)
    vus = set()
    for i in range(70):
        x = rng.random()
        page, sel, avant = b.v("ed_page"), b.v("sel"), bloc(b)
        if x < .12:
            t = rng.choice(["TAB", "F1", "F2", "F3", "F4", "F5", "F6"][:len(pages)])
            frapper(b, t)
            assert b.v("ed_page") == ((page + 1) % len(pages) if t == "TAB" else int(t[1]) - 1) and b.v("sel") == 1
        elif x < .4:
            t, m = rng.choice(["HAUT", "BAS"]), len(pages[page])
            frapper(b, t)
            assert b.v("sel") == (sel - 1 + (1 if t == "BAS" else -1)) % m + 1
        else:
            nom, t = pages[page][sel - 1], rng.choice(["GAUCHE", "DROITE", "DROITE"])
            frapper(b, t)
            if R.REGLAGES[nom]["f"] not in "MOK":
                veut = R.modifier(nom, avant, 1 if t == "DROITE" else -1) if nom != "place" else avant
                assert bloc(b) == veut, (nom, t, [(c, x, y, z) for c, x, y, z in zip(S.CHAMPS, avant, bloc(b), veut) if y != z])
                vus.add(nom)
        if rng.random() < .3:
            b.pm.note(b.c.t, rng.randrange(36, 90), 100)
        elif rng.random() < .5 and (b.v("porte") or poly and hasattr(b.pm, "derniere_note")):
            b.pm.relache(b.c.t, b.pm.derniere_note[0] if poly else None)
        n += comparer(b)
    calme(b)
    b.pm.reglage(b.c.t, 2, 5 + 96 * poly)              # un autre son : l'éditeur montre le nouveau
    attendre(b, 40)
    calme(b, 3000)
    assert b.v("son") == 5 + 96 * poly and bloc(b) == S.bloc(B.tous()[b.v("son")]) and not b.v("modif")
    frapper(b, "ESC")
    calme(b)
    assert b.v("mode") == P.JOUER
    verifier(b)
    return "%d réglages différents, %d images identiques, %d ondes" % (len(vus), n, len(b.ondes))


def nommer():
    """Écrire un nom, rétablir le son, choisir une place."""
    b = preparer()
    tenir_tout(b)
    frapper(b, "RETURN", "F7", "RETURN")
    assert b.v("mode") == P.ECRIRE
    calme(b)
    nom = lambda: X.decoder(b.lire(b.sym["S_NOM"], 10))    # noqa: E731
    frapper(b, "B")
    assert nom() == "B" + " " * 9, nom()               # (la première lettre efface l'ancien nom)
    frapper(b, *"ELLE", "ESPACE", *"XZ", "DEL", "7", "GAUCHE", "8", "F3")
    calme(b)
    assert nom() == "Belle x83 ", nom()
    frapper(b, "RETURN", "RETURN", "DROITE", "O")      # (une flèche d'abord : on corrige)
    assert nom() == "Bolle x83 ", nom()
    calme(b)
    frapper(b, "RETURN")
    assert b.v("mode") == P.REGLER and b.v("modif")
    calme(b)
    frapper(b, "BAS", "DROITE", "DROITE")
    assert b.v("place") == 2
    calme(b)
    frapper(b, "BAS", "DROITE", "DROITE", "GAUCHE")    # (la ligne qui montre ce qui s'y trouve : les mêmes flèches)
    assert b.v("place") == 3
    calme(b)
    frapper(b, "HAUT", "GAUCHE", "GAUCHE", "GAUCHE", "GAUCHE")
    assert b.v("place") == 15
    calme(b)
    frapper(b, "HAUT", "HAUT", "RETURN")               # (la dernière ligne : rétablir)
    calme(b)
    assert X.decoder(b.lire(b.sym["S_NOM"], 10)).strip() == S.SONS[0]["nom"] and not b.v("modif")
    verifier(b)
    return "nom écrit, son rétabli"


ESSAIS = dict([("repos", repos)] + [("image %d" % k, lambda k=k: image(k)) for k in range(6)] + [("courbes %d" % k, lambda k=k: courbes(k)) for k in range(12)]
              + [("modulations", modulations), ("touches sans MIDI", lambda: touches(False)), ("touches avec MIDI", lambda: touches(True)),
                 ("commandes", commandes), ("quitter", quitter), ("nommer", nommer)]
              + [("editeur %d" % k, lambda k=k: editeur(k)) for k in range(8)] + [("accords %d" % k, lambda k=k: accords(k)) for k in range(6)]
              + [("éditeur d'accords %d" % k, lambda k=k: editeur(50 + k, True)) for k in range(4)])


def lancer(nom):
    t = time.time()
    try:
        return nom, True, ESSAIS[nom](), time.time() - t
    except Exception as e:                             # noqa: BLE001
        import traceback
        return nom, False, "".join(traceback.format_exception(e)[-3:]).strip(), time.time() - t


if __name__ == "__main__":
    noms = [n for n in ESSAIS if not sys.argv[1:] or any(n == a or n.startswith(a + " ") for a in sys.argv[1:])]
    bons = 0
    with Pool(min(12, len(noms))) as p:
        for nom, bon, texte, duree in p.imap_unordered(lancer, noms, chunksize=1):
            bons += bon
            print("%-5s %-18s %s (%.0f s)" % ("OK" if bon else "FAUTE", nom, texte, duree), flush=True)
    print("%d essais sur %d" % (bons, len(noms)))
    sys.exit(bons != len(noms))
