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
import courbes as K  # noqa: E402
import gen_moteur as G  # noqa: E402
import sons as S  # noqa: E402
from ay_render import DAC  # noqa: E402

FRANCHE = dict(nom="essai", a=(16, 16, 16), b=(16, 16, 16), q=2, gain=S.FAIBLE, coupure=27, amp=(1, 8000, 0, 30), env2=(1, 300, 0, 100), vamp=0)
MS = 1000


def preparer(*sons, silence=20 * MS):
    """Un banc où ces sons remplacent les premiers, après un court silence."""
    b = banc.Banc()
    for i, s in enumerate(sons):
        b.c.poke(G.SONS + 64 * i, S.bloc(dict(FRANCHE, **s)).ljust(64, b"\0"))
    b.jouer(silence)
    return b


# --- ce que la puce a reçu ----------------------------------------------------------------
def verifier(b):
    """Le bon point, dans l'ordre.  -> nombre de passages de chaque sorte"""
    assert not b.erreurs, b.erreurs[:4]
    assert not b.cadence(), b.cadence()[:5]
    vue = {0: None, 128: None}
    debut = lambda r: r.t1 if r.etape == 1 else r.t2       # noqa: E731 (quand elle peut jouer)
    attente = sorted(b.ondes, key=debut)
    fin = b.c.t                                        # (une première onde encore en calcul : on s'arrête avant)
    if b.ondes and b.courant is not b.ondes[-1] and b.courant.t1:
        fin = b.courant.t1
    n, passages, avant, tenue, doute = 0, dict(tenue=0, suite=0, boucle=0, depart=0, bascule=0), None, 0, None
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
            assert v == attendu, "à %.2f ms : point %d de l'onde calculée à %.2f : %d au lieu de %d" % (t / MS, i, r.t / MS, v, attendu)
        if avant is not None:
            i0, r0 = avant
            d = (r.deb & 127) | i & 128
            if i == i0:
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
    """Rien à jouer : la puce reçoit un point constant, le CPC demande sans cesse."""
    b = preparer()
    n0 = b.pm.impulsions
    b.jouer(b.c.t + 200 * MS)
    assert not b.ondes and not b.cadence() and {v & 0x10 for _, _, v in b.points} == {0x10}
    cadence = (b.pm.impulsions - n0) / 200
    assert cadence > 1.5, cadence
    return "%.1f demandes par milliseconde" % cadence


def retard():
    """Le temps entre la demande du Pro Micro et le premier point de la note."""
    r = []
    for n in (36, 48, 60, 72, 90):
        b = preparer({}, silence=(20 + n * .013) * MS)
        t = b.c.t + 37
        b.pm.note(t, n, 100)
        b.jouer(t + 60 * MS)
        verifier(b)
        p = premieres(b)
        assert len(p) == 1
        r.append((n, (depart_de(b, p[0]) - t) / MS))
    assert max(x for _, x in r) < 15, r
    return "depuis le silence : " + ", ".join("note %d %.1f ms" % x for x in r)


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


ESSAIS = dict([("silence", silence), ("retard", retard), ("suivi", suivi)]
              + [("hauteurs %d" % k, lambda k=k: hauteurs(k)) for k in range(8)]
              + [("jeu %d" % k, lambda k=k: jeu(k)) for k in range(4)])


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
