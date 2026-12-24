"""test_ecran.py : l'écran et le clavier du CPC pendant que le moteur joue.

    image     l'écran entier, point par point, contre un dessin refait en Python
              à partir des réglages en mémoire : rien d'oublié, rien en trop
    courbes   chaque tiret à la bonne hauteur : oscillateurs, filtre, onde de sortie
    repos     au silence aussi, les cadres montrent le son choisi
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
import dessin as D  # noqa: E402
import gen_ecran as E  # noqa: E402
import ondes as O  # noqa: E402
import sons as S  # noqa: E402

MS = 1000


def preparer(sons=None, lien=True):
    b = banc.Banc(sons=sons)
    b.c.poke(E.ECRAN, D.memoire(D.page()))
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


def attendu(b):
    """L'écran, d'après les listes de tirets et l'état affiché."""
    m = bytearray(D.memoire(D.page(b.v("aff_son"))))
    for a, n in ((E.OLD_A, 24), (E.OLD_B, 24), (E.OLD_F, 24), (E.OLD_S, 48)):
        for x in mots(b, a, n):
            poser(m, x, 0xF0)
    trio = mots(b, E.OLD_M, 72)
    for x in range(24):
        for k, encre in ((0, 0xFF), (1, 0x0F), (2, 0xF0)):       # LFO, enveloppe, volume : le dernier est dessus
            poser(m, trio[3 * x + 2 - k], encre)
    n = b.v("aff_note")
    if n:
        while n < 36:
            n += 12
        while n > 96:
            n -= 12
        a, m1, m2 = D_PIANO[n - 36]
        for i in range(16):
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
    if b.v("liste_n"):
        return False                                   # la liste est en train de changer
    vu, veut = b.c.peek(E.ECRAN, 0x4000), attendu(b)
    faux = [i for i in range(0x4000) if vu[i] != veut[i] and (i & 0x7FF) < 2000]
    assert not faux, ["#%04X : %02X au lieu de %02X" % (E.ECRAN + i, vu[i], veut[i]) for i in faux[:6]] + [len(faux)]
    return True


def verifier(b):
    assert not b.erreurs, b.erreurs[:3]
    assert not b.cadence(), b.cadence()[:4]


def tenir_tout(b):
    """Une note assez longue pour que chaque cadre soit tracé en entier."""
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
        attendre(b, 130)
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


def commandes():
    """Les flèches (son, octave), ESPACE, deux touches à la fois, et les 16 sons au clavier du CPC."""
    b = preparer(lien=False)

    def appui(*noms, duree=60):
        b.c.keys = {8 * E.COMMANDES[n][0] + E.COMMANDES[n][1] if n in E.COMMANDES else 8 * TOUTES[n][0] + TOUTES[n][1] for n in noms}
        attendre(b, duree)

    def relacher():
        b.c.keys = set()
        attendre(b, 60)
    TOUTES = {**E.BASSES, **E.HAUTES}
    appui("Q", duree=1000), relacher()                 # (que chaque cadre soit tracé en entier)
    vus = []
    for i in range(17):
        appui("BAS")
        relacher()
        vus.append(b.v("son"))
        attendre(b, 60)
        assert comparer(b) and b.v("aff_son") == vus[-1]
    assert vus == [(i + 1) % 16 for i in range(17)], vus
    appui("HAUT"), relacher()
    appui("HAUT"), relacher()
    assert b.v("son") == 15
    notes = []
    for geste in ("GAUCHE", "GAUCHE", "GAUCHE", "DROITE", "DROITE", "DROITE", "DROITE", "DROITE"):
        appui(geste), relacher()
        appui("Z")
        notes.append(b.v("note"))
        relacher()
    assert notes == [36, 24, 24, 36, 48, 60, 72, 72], notes
    appui("GAUCHE"), relacher(), appui("GAUCHE"), relacher()
    appui("Q"), appui("Q", "E")                        # la deuxième touche l'emporte ; relâcher la première ne coupe rien
    assert b.v("note") == 64 and b.v("porte")
    appui("E")
    assert b.v("porte")
    appui("E", "ESPACE")
    assert not b.v("porte")
    relacher()
    comparer(b)
    verifier(b)
    return "16 sons, octaves %s, ESPACE" % sorted(set(notes))


def quitter():
    """ESC : la puce se tait, la mémoire redevient normale, le CPC redémarre."""
    b = preparer()
    b.pm.note(b.c.t, 50, 127)
    attendre(b, 200)
    b.c.keys = {8 * E.COMMANDES["ESC"][0] + E.COMMANDES["ESC"][1]}
    t, c = b.c.t, b.c
    while c.m.pc != 0:
        c.step()
        assert c.t < t + 300 * MS
    assert [c.ay[r] for r in (7, 8, 9, 10)] == [0x3F, 0, 0, 0], c.ay
    return "%.0f ms, puce muette" % ((c.t - t) / MS)


ESSAIS = dict([("repos", repos)] + [("image %d" % k, lambda k=k: image(k)) for k in range(6)] + [("courbes %d" % k, lambda k=k: courbes(k)) for k in range(12)]
              + [("modulations", modulations), ("touches sans MIDI", lambda: touches(False)), ("touches avec MIDI", lambda: touches(True)),
                 ("commandes", commandes), ("quitter", quitter)])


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
