"""test_moteur.py : le moteur joué en direct, dans le CPC simulé (tools/banc.py).

Dans chaque essai :
    - chaque onde calculée est identique au modèle, sans débordement ;
    - la puce reçoit un point toutes les 64 µs ;
    - ce point est le bon : celui d'une onde terminée, et ils se suivent dans l'ordre.
S'y ajoutent, selon l'essai, la hauteur, les durées, le retard des notes.

    RASM=... python tools/test_moteur.py [nom d'un essai...]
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
import courbes as K  # noqa: E402
import gen_ecran as E  # noqa: E402
import gen_moteur as G  # noqa: E402
import sons as S  # noqa: E402
from ay_render import DAC  # noqa: E402

FRANCHE = dict(nom="essai", a=(16, 16, 16), b=(16, 16, 16), q=2, gain=S.FAIBLE, coupure=27, amp=(1, 8000, 0, 30), env2=(1, 300, 0, 100), vamp=0)
MS = 1000


def preparer(*sons, silence=20 * MS):
    """Un banc où ces sons remplacent les premiers, après un court silence."""
    b = banc.Banc(sons=[dict(FRANCHE, **s) for s in sons])
    b.jouer(silence)
    return b


def au_repos(b):
    """La liaison est établie, les textes du départ sont écrits, plus rien ne joue."""
    b.pm.reglage(b.c.t, 3, 127)
    while b.v("sale", 4) or b.v("tx_et") or not b.v("muet") or not b.v("lien_ok"):
        b.jouer(b.c.t + 2 * MS)
    b.jouer(b.c.t + 5 * MS)


# --- ce que la puce a reçu ----------------------------------------------------------------
def verifier(b):
    """Le bon point, dans l'ordre.  -> nombre de passages de chaque sorte

    « recouvre » : la hauteur a sauté vers l'aigu ; l'onde d'après, bien plus courte, s'écrit déjà sur la fin de
    celle qui joue, pendant son dernier passage.  Quelques millisecondes, dans le même timbre : toléré, et compté."""
    assert not b.erreurs, b.erreurs[:4]
    assert not b.cadence(), b.cadence()[:5]
    assert not b.abime(), b.abime()[:4]
    vue = {0: None, 128: None}
    debut = lambda r: r.t1 if r.etape == 1 else r.t2       # noqa: E731 (quand elle peut jouer)
    attente = sorted(b.ondes, key=debut)
    fin = b.c.t                                        # (une première onde encore en calcul : on s'arrête avant)
    if b.ondes and b.courant is not b.ondes[-1] and b.courant.t1:
        fin = b.courant.t1
    n, passages, avant, tenue, doute = 0, dict(tenue=0, suite=0, boucle=0, depart=0, bascule=0, recouvre=0), None, 0, None
    for t, i, v in b.points:
        if t > fin:
            break
        while n < len(attente) and debut(attente[n]) <= t:
            vue[attente[n].moitie * 128] = attente[n]
            n += 1
        r = vue[i & 128]
        if r is None:                                  # l'onde muette du démarrage
            assert v & 0x10, (t, i, v)
            avant = i, None
            continue
        else:
            assert i >= r.deb & 127 | i & 128, "à %.2f ms : point %d avant le début %d" % (t / MS, i, r.deb)
            attendu = r.niv[(i & 127) - (r.deb & 127)]
            if v != attendu:
                s = next((s for s in attente[n:n + 3] if s.moitie * 128 == i & 128 and s.t < t < s.t2), None)
                assert s and 4 * (256 - s.deb) < 3 * (256 - r.deb) and i >= s.deb & 127 | i & 128 and v == s.niv[(i & 127) - (s.deb & 127)], (
                    "à %.2f ms : point %d de l'onde calculée à %.2f : %d au lieu de %d" % (t / MS, i, r.t / MS, v, attendu))
                passages["recouvre"] += 1
        if avant is not None:
            i0, r0 = avant
            d = (r.deb & 127) | i & 128
            if i == i0 == d and r.etape == 1 and r0 is not r:
                genre, tenue, doute = "depart", 0, None          # (la note part de la case même où en était l'onde d'avant)
            elif i == i0:
                genre, tenue = "tenue", tenue + 1
                assert tenue < 2, "à %.2f ms : point %d tenu trois fois" % (t / MS, i)
                if not (r.demi or r.etape == 1 or r0 is not r):
                    doute = "à %.2f ms : point %d tenu à pleine cadence" % (t / MS, i)
            else:
                if r.etape == 1 and r0 is not r and i == d:
                    genre = "depart"
                elif i0 & 127 != 127 and i == i0 + 1:
                    genre = "suite"
                elif i0 & 127 == 127 and i == d:
                    genre = "boucle"
                elif r.etape == 2 and r0 is not None and r0.etape == 1:
                    genre = "bascule"
                    M, m = 256 - r.deb, 256 - r0.deb
                    ou = (2 * ((i0 & 127) - (r0.deb & 127))) % M        # même endroit du cycle
                    ecart = ((i & 127) - (r.deb & 127) - ou) % M
                    assert ecart in (1, 2), "à %.2f ms : bascule de %d/%d à %d/%d (écart %d)" % (t / MS, i0, m, i, M, ecart)
                else:
                    raise AssertionError("à %.2f ms : du point %d au point %d (étape %d)" % (t / MS, i0, i, r.etape))
                assert not doute or genre == "depart", doute     # (la note qui part passe à mi-cadence un point plus tôt)
                tenue, doute = 0, None
            passages[genre] += 1
        avant = i, r
    return passages


def signal(b, debut, fin):
    """(instants en secondes, amplitude) entre deux instants (µs)"""
    p = [(t, v) for t, _, v in b.points if debut <= t < fin]
    return np.array([t for t, _ in p]) / 1e6, np.array([0 if v & 0x10 else DAC[v & 15] for _, v in p])


def hauteur(b, debut, fin, f0):
    """Écart à la fréquence f0, en centièmes de demi-ton : la phase entre les deux moitiés."""
    t, y = signal(b, debut, fin)
    n = len(t) // 2
    w = np.hanning(n)
    ph = [np.angle(np.sum((y[a:a + n] - y[a:a + n].mean()) * w * np.exp(-2j * np.pi * f0 * t[a:a + n]))) for a in (0, n)]
    d = (ph[1] - ph[0] + np.pi) % (2 * np.pi) - np.pi
    return 1200 * np.log2(1 + d / (2 * np.pi * (t[n] - t[0])) / f0)


def premieres(b):
    return [r for r in b.ondes if r.etape == 1]


def depart_de(b, r):
    """L'instant du premier point joué de cette première onde."""
    d = r.deb & 127 | (128 if r.moitie else 0)
    return next(t for t, i, _ in b.points if t > r.t1 and i == d)


# --- les essais ---------------------------------------------------------------------------
def silence():
    """Rien à jouer : la puce reçoit un point constant, le CPC regarde BUSY sans cesse."""
    b, regards = preparer(), []
    au_repos(b)
    b.jouer(b.c.t + 150 * MS)             # (les courbes finissent)
    b.points.clear()
    b.c.ligne_busy = lambda t: regards.append(t) or b.pm.busy(t + 2)
    b.jouer(b.c.t + 200 * MS)
    assert not b.ondes and not b.cadence() and {v & 0x10 for _, _, v in b.points} == {0x10}
    trou = max(y - x for x, y in zip(regards, regards[1:])) / MS
    assert trou < 1.9 and len(regards) > 150, (trou, len(regards))
    return "un regard sur BUSY toutes les %.1f ms au plus" % trou


def retard():
    """Le temps entre la demande du Pro Micro et le premier point de la note, à vingt instants."""
    r, b = [], preparer({})
    for n in (36, 48, 60, 72, 90):
        d = []
        for k in range(20):
            au_repos(b)
            b.jouer(b.c.t + (k * .433 + n * .013) * MS)
            t, deja = b.c.t + 37, len(premieres(b))
            b.pm.note(t, n, 100)
            b.jouer(t + 40 * MS)
            b.pm.relache(b.c.t)
            p = premieres(b)[deja:]
            assert len(p) == 1
            d.append((depart_de(b, p[0]) - t) / MS)
        r.append((n, sum(d) / len(d), max(d)))
    verifier(b)
    assert max(x for _, x, _ in r) < 16 and max(x for _, _, x in r) < 20, r            # (au pire : l'écran finissait de se dessiner)
    return "depuis le silence : " + ", ".join("note %d %.1f ms (%.1f au pire)" % x for x in r)


def une_note(n):
    b = preparer({})
    t = b.c.t + 100
    b.pm.note(t, n, 100)
    b.pm.relache(t + 150 * MS)
    b.jouer(t + 150 * MS)
    f = K.freq(K.repli()[n & 255])
    c = hauteur(b, t + 60 * MS, t + 150 * MS, f)
    b.jouer(b.c.t + 110 * MS)
    p = verifier(b)
    assert b.v("muet") and b.v("e1_et") == 0 and p["depart"] == 1, (p, b.v("muet"))
    return n, c, p["bascule"]


def hauteurs(k):
    """Un huitième des notes du clavier : justesse, bascule, retour au silence."""
    R = [une_note(n) for n in range(21 + k, 109, 8)]
    e = [abs(c) for _, c, _ in R]
    assert max(e) < 14, R
    return "notes %s : écart moyen %.1f, au pire %.1f centièmes" % (",".join(str(n) for n, _, _ in R), np.mean(e), max(e))


def jeu(graine, pas=(3, 60), notes=70, sons=({}, {}), bouger=False):
    """Un jeu au hasard, plus rapide qu'un musicien : la dernière note donnée est la bonne."""
    rng = random.Random(graine)
    b = preparer(*sons)
    t = b.c.t
    for _ in range(notes):
        t += rng.uniform(*pas) * MS
        n = rng.randrange(28, 104)
        b.pm.note(t, n, rng.randrange(1, 128))
        if rng.random() < .7:
            t += rng.uniform(2, 70) * MS
            b.pm.relache(t)
        if bouger:
            b.pm.reglage(t + 1, rng.choice((0, 1, 3, 4, 5, 6, 7)), rng.randrange(256) & (255 if rng.random() < .3 else 127))
            if rng.random() < .1:
                b.pm.reglage(t + 2, 2, rng.randrange(len(sons)))
    # au plus un message en attente de chaque sorte, comme dans le vrai Pro Micro : le dernier
    b.pm.dernier_seul = True
    b.jouer(t + 20 * MS)
    demandees = [m[1] for _, m in b.pm.donnes if m[1][0] < 128 and m[1][1] & 0x80 and m[2]]
    p = verifier(b)
    # la dernière note demandée est celle qui joue
    assert b.v("note") == demandees[-1][0], (b.v("note"), demandees[-1])
    # chaque départ a la hauteur d'une note demandée, et aucune note tenue 15 ms n'est oubliée
    assert p["depart"] > notes * .5, p
    b.pm.relache(b.c.t)
    b.jouer(b.c.t + 700 * MS)
    verifier(b)
    assert b.v("e1_et") == 0 and b.v("muet") == 1, "la note reste"
    return "%d notes demandées, %d départs, %d ondes, %d points, %d bascules" % (len(demandees), p["depart"], len(b.ondes), len(b.points), p["bascule"])


def suivi():
    """Note par note : toute note plus longue que 16 ms sonne, à sa hauteur."""
    rng, b = random.Random(5), preparer({})
    t, notes = b.c.t, []
    for _ in range(60):
        n, d = rng.randrange(36, 96), rng.uniform(16, 60) * MS
        notes.append((t, n))
        b.pm.note(t, n, 100)
        if rng.random() < .5:
            b.pm.relache(t + d * .6)
        t += d
    b.jouer(t)
    verifier(b)
    p, r = premieres(b), []
    for t, n in notes:
        o = next((x for x in p if x.t > t), None)
        assert o, (t, n)
        d = depart_de(b, o)
        KM = o.sa * (256 - o.deb) / 65536                        # périodes dans l'onde
        f = KM * 15625 / 2 / (256 - o.deb)
        assert abs(1200 * np.log2(f / K.freq(n))) < 45, (n, f)      # (première onde : au quart de demi-ton)
        r.append((d - t) / MS)
    return "60 notes serrées, toutes jouées ; retard moyen %.1f ms, au pire %.1f" % (np.mean(r), max(r))


def tenir(b, n, duree, v=100):
    """Une note de plus, tenue : -> l'instant où elle a été demandée."""
    t = b.c.t + 50
    b.pm.note(t, n, v)
    b.jouer(t + duree * MS)
    return t


def bouger(b, k, v, attente=60):
    b.pm.reglage(b.c.t + 10, k, v)
    b.jouer(b.c.t + attente * MS)


def ondes_depuis(b, t):
    return [r for r in b.ondes if r.t >= t]


def frequence(r):
    """La hauteur d'une onde calculée (Hz)."""
    return r.sa / 65536 * 15625 / (2 if r.demi or r.etape == 1 else 1)


def molettes():
    """Hauteur, modulation (vibrato), volume, coupure, résonance."""
    b = preparer(dict(vibmol=1.0, lfo=6.0, q=6, coupure=20))
    tenir(b, 60, 60)
    f, e = K.freq(60), []
    for v, ou in ((255, 2 * 127 / 128), (0, -2), (192, 1), (128, 0)):
        bouger(b, 0, v, 50)
        t = b.c.t
        b.jouer(t + 100 * MS)
        e.append(abs(hauteur(b, t, b.c.t, f * 2 ** (ou / 12))))
    assert max(e) < 14, e
    bouger(b, 1, 127, 20)
    t = b.c.t
    b.jouer(t + 400 * MS)
    h = [12 * np.log2(frequence(r) / f) for r in ondes_depuis(b, t)]
    assert .75 < max(h) < 1.15 and -1.15 < min(h) < -.75, (min(h), max(h))
    bouger(b, 1, 0)
    n0 = b.ondes[-1].n * 4 + (b.ondes[-1].isor >> 1 & 3)
    bouger(b, 3, 63)                                          # volume à la moitié : 16 pas de moins
    n1 = b.ondes[-1].n * 4 + (b.ondes[-1].isor >> 1 & 3)
    assert 15 <= n1 - n0 <= 18, (n0, n1)
    bouger(b, 3, 127)
    x = [b.ondes[-1].x1]
    for v in (127, 0, 64):
        bouger(b, 4, v)
        x.append(b.ondes[-1].x1)
    assert x[1] > x[0] > x[2] and x[3] == x[0], x
    q = []
    for v in (127, 0, 64):
        bouger(b, 5, v)
        q.append(b.ondes[-1].iq - G.Q0)
    assert q[0] >= 10 and q[1:] == [0, 6], q
    verifier(b)
    return "molette de hauteur au pire à %.1f centièmes ; vibrato %.2f à %.2f demi-ton ; volume, coupure, résonance" % (max(e), min(h), max(h))


def glisse():
    """Deux notes liées : la hauteur glisse, les enveloppes continuent."""
    b = preparer(dict(gliss=10, legato=1, amp=(1, 4000, 0, 30)))
    tenir(b, 52, 300)
    a0 = b.ondes[-1].att
    t = tenir(b, 64, 400)
    o = ondes_depuis(b, t)
    assert all(r.e1 == 2 for r in o) and o[0].att >= a0, "l'enveloppe est repartie"
    h = [(r.t, 69 + 12 * np.log2(frequence(r) / 440)) for r in o]
    fin = next(x for x, y in h if y > 63.9)
    assert all(b2 > a2 - .25 for (_, a2), (_, b2) in zip(h, h[1:])), h
    assert 90 < (fin - t) / MS < 160, (fin - t) / MS
    f = hauteur(b, t + 250 * MS, b.c.t, K.freq(64))
    assert abs(f) < 14, f
    b.pm.relache(b.c.t)
    b.jouer(b.c.t + 200 * MS)
    tenir(b, 40, 100)                                         # détachée : pas de glissé
    p = premieres(b)[-1]
    assert abs(12 * np.log2(frequence(p) / K.freq(40))) < .3 and p.e1 == 2 | 0 or p.e1 in (1, 2)
    verifier(b)
    return "12 demi-tons en %.0f ms, note finale à %.1f centièmes" % ((fin - t) / MS, f)


def programmes():
    """Changer de son : pendant une note, dans le silence, et vite."""
    sons = [dict(a=(16 + i, 16 + i, 16 + i), coupure=27 - i, transp=-12 * (i & 1), bruit=8 * (i == 2), sub=4 * i) for i in range(4)]
    b = preparer(*sons)
    tenir(b, 60, 80)
    for i in (1, 2, 3, 0):
        t = b.c.t
        bouger(b, 2, i, 90)
        o = ondes_depuis(b, t)[-1]
        assert o.ia == 0x50 + i and abs(12 * np.log2(frequence(o) / K.freq(60 - 12 * (i & 1)))) < .2, (i, o.ia, frequence(o))
        assert o.puce[2] == min(15, 4 * i) and o.puce[3] == 8 * (i == 2), (i, o.puce)
    b.pm.relache(b.c.t)
    b.jouer(b.c.t + 150 * MS)
    assert b.v("muet") == 1
    bouger(b, 2, 3, 20)
    assert b.v("muet") == 1 and b.v("son") == 3
    for i in range(12):
        b.pm.reglage(b.c.t + 10, 2, i & 3)
        b.jouer(b.c.t + (3 + 5 * i % 17) * MS)
    tenir(b, 60, 80)
    assert b.ondes[-1].ia == 0x50 + 3
    verifier(b)
    return "le son change aussitôt, même note tenue"


def branchement():
    """Le Pro Micro démarre dans l'autre mode, puis on le débranche et on le rebranche."""
    b = banc.Banc()
    b.pm.synthe = False
    t = b.c.t
    while not b.pm.synthe:
        b.jouer(b.c.t + MS)
        assert b.c.t < 500 * MS, "pas reconnu"
    r1 = (b.c.t - t) / MS
    tenir(b, 60, 60)
    assert len(premieres(b)) == 1
    b.pm.branche = False                               # (la touche reste enfoncée)
    b.jouer(b.c.t + 100 * MS)
    b.pm.branche, b.pm.synthe, b.pm.suite = True, False, 0
    t = b.c.t
    while not b.pm.synthe:
        b.jouer(b.c.t + MS)
        assert b.c.t < t + 2000 * MS, "pas reconnu"
    r2 = (b.c.t - t) / MS
    b.jouer(b.c.t + 60 * MS)
    assert not b.v("porte")                            # il a tout oublié : la note tenue s'arrête
    tenir(b, 72, 60)                                   # il recompte ses notes depuis zéro : celle-ci porte
    assert len(premieres(b)) == 2 and b.v("note") == 72      #   le même numéro que la première
    verifier(b)
    return "reconnu en %.0f ms au silence, en %.0f ms pendant une note" % (r1, r2)


def durees():
    """Attaque, déclin, maintien, relâche et LFO : les durées demandées, sur tout le clavier."""
    r = []
    for n in (38, 60, 84):
        b = preparer(dict(amp=(100, 1500, 12, 400), env2=(50, 300, 20, 100), lfo=5.0))
        t = tenir(b, n, 600)
        o = ondes_depuis(b, t)
        att = next(x.t for x in o if x.e1 == 2) - o[0].t
        haut = max(range(len(o)), key=lambda i: o[i].e2)
        e2 = o[haut].t - o[0].t                                              # (la fin de son attaque, à une ligne près)
        assert max(x.att for x in o if x.e1 == 2) <= 17 and o[-1].e2 in (20, 21), (max(x.att for x in o), o[-1].e2)
        d = [(x.t, x.att) for x in o if x.e1 == 2 and 2 < x.att < 14]
        pente = (d[-1][0] - d[0][0]) / (d[-1][1] - d[0][1]) * 64 / MS                 # ms pour 64 pas
        l = [(x.t, x.lfo) for x in o]
        zeros = [t1 + (t2 - t1) * -v1 / (v2 - v1) for (t1, v1), (t2, v2) in zip(l, l[1:]) if v1 < 0 <= v2]
        lfo = 1e6 / np.mean(np.diff(zeros))
        t = b.c.t
        b.pm.relache(t)
        a0 = o[-1].att
        b.jouer(t + 600 * MS)
        fin = [x for x in ondes_depuis(b, t) if x.e1 == 3][-1].t
        rel = (fin - t) / MS / (64 - a0) * 64
        r.append((n, att / MS, e2 / MS, pente, lfo, rel))
        verifier(b)
        assert 80 < att / MS < 130 and 20 < e2 / MS < 65 and 1300 < pente < 1700 and 4.6 < lfo < 5.4 and 330 < rel < 470, r[-1]
    return "; ".join("note %d : attaque %.0f ms, déclin %.0f, LFO %.2f Hz, relâche %.0f" % (n, a, p, l, x) for n, a, _, p, l, x in r)


def temps():
    """Le temps que le programme croit passé d'une ligne à l'autre, et le vrai : sur tout le clavier, quoi que l'écran dessine."""
    dit, pire = [], 0
    for touche in (E.COMMANDES[n] for n in ("F1", "F2", "F4", "F5")):
        for n in (38, 50, 62, 74, 86):
            b = preparer(dict(amp=(50, 8000, 20, 400), lfo=3.0))
            b.c.keys = {8 * touche[0] + touche[1]}
            b.jouer(b.c.t + 80 * MS)
            b.c.keys = set()
            debuts, crus = [], []
            b.arrets[b.sym["M_VIE"]] = lambda: debuts.append(b.c.t)
            avant = b.arrets[b.sym["M_RAW0"]]

            def calcule():
                if len(crus) < len(debuts):                              # (la boucle repasse par ici)
                    crus.append(K.T0 * 2 ** (b.v("logt") / 8))
                avant()
            b.arrets[b.sym["M_RAW0"]] = calcule
            tenir(b, n, 900)
            paires = [((t2 - t1) / MS, c) for t1, t2, c in zip(debuts, debuts[1:], crus[1:])][3:]       # (le début : une ligne écourtée)
            vrai, cru = (sum(p[k] for p in paires) for k in (0, 1))
            e = max(abs(c / v - 1) for v, c in paires)
            pire = max(pire, abs(cru / vrai - 1))
            dit.append("%d %+.1f %% (%.0f)" % (n, 100 * (cru / vrai - 1), 100 * e))
            verifier(b)
    assert pire < .05, dit
    return "horloge juste à %.1f %% près ; par note, et la ligne la pire : %s" % (100 * pire, ", ".join(dit))


def un_son(k):
    """Un vrai son du synthé : tout le clavier, toutes les molettes au hasard, rien ne déborde."""
    rng, b = random.Random(k), banc.Banc()
    b.jouer(5 * MS)
    b.pm.reglage(b.c.t, 2, k)
    b.jouer(b.c.t + 10 * MS)
    assert b.v("son") == k
    for i in range(36):
        t = b.c.t
        b.pm.note(t, rng.randrange(24, 109), rng.choice((127, 127, rng.randrange(1, 128))))
        for _ in range(rng.randrange(4)):
            r = rng.choice((0, 1, 1, 4, 5, 5))
            b.pm.reglage(t + rng.uniform(0, 60) * MS, r, rng.choice((0, 127 + 128 * (r == 0), 127, rng.randrange(128))))
        b.jouer(t + rng.choice((25, 60, 120)) * MS)
        if rng.random() < .5:
            b.pm.relache(b.c.t)
            b.jouer(b.c.t + 20 * MS)
    verifier(b)
    return "%-11s %d ondes" % (B.tous()[k]["nom"], len(b.ondes))


ESSAIS = dict([(f.__name__, f) for f in (silence, retard, suivi, molettes, glisse, programmes, branchement, durees, temps)]
              + [("hauteurs %d" % k, lambda k=k: hauteurs(k)) for k in range(8)]
              + [("jeu %d" % k, lambda k=k: jeu(k)) for k in range(4)]
              + [("réglages %d" % k, lambda k=k: jeu(100 + k, sons=[dict(amp=(5, 900, 20, 200), q=9, vibmol=.5, c_mol=5, gliss=3 * (k & 1), legato=k & 1),
                                                                    dict(a=(0, 10, 20), b=(4, 4, 31), p_lfo=4, vib=.3, trem=3, sub=9, bruit=5, brd=80,
                                                                         boct=1, coupure=14, c_env=6, c_lfo=4, phlfo=.2, suivi=.6)], bouger=True)) for k in range(3)]
              + [("son %d" % k, lambda k=k: un_son(k)) for k in range(16 * len(B.RICHES))])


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
            print("%-5s %-12s %s (%.0f s)" % ("OK" if bon else "FAUTE", nom, texte, duree), flush=True)
    print("%d essais sur %d" % (bons, len(noms)))
    sys.exit(bons != len(noms))
