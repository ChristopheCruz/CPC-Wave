"""test_liaison.py : le vrai programme du Pro Micro face à un CPC simplifié.

Le CPC de cet essai fait ce que fait le programme : il regarde BUSY toutes les
0,13 ms pendant ses calculs, demande une fois par ligne s'il y a du nouveau, et
vient tout de suite quand la ligne tombe.  Ici ses temps sont tirés au hasard.
(L'essai avec le vrai programme du CPC : tools/test_ensemble.py.)

    AVR8JS=... PROMICRO_HEX=... python tools/test_liaison.py
"""
import os
import random
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import promicro as P  # noqa: E402


class Voix:
    """Ce que le Pro Micro doit dire : l'état de la dernière note."""

    def __init__(self):
        self.note, self.porte, self.pedale, self.tenue, self.reglages = None, 0, False, False, {}

    def message(self, s, a, b):
        t = s & 0xF0
        if t == 0x90 and b:
            self.note, self.porte, self.tenue = a, 1, False
            return "note"
        if t in (0x80, 0x90):
            if a == self.note and self.porte:
                if self.pedale:
                    self.tenue = True
                else:
                    self.porte = 0
        elif t == 0xB0 and a == 64:
            self.pedale = b >= 64
            if not self.pedale and self.tenue:
                self.porte, self.tenue = 0, False
        elif t == 0xB0 and a == 1:
            self.reglages[1] = b
        elif t == 0xE0:
            self.reglages[0] = b << 1 | a >> 6
        elif t == 0xC0:
            self.reglages[2] = a


def jeu(rng, duree, vite):
    """Des messages MIDI : [(instant du début, octets)], liaison jamais en retard."""
    ev, t, tenues, statut = [], 0.0, [], None
    while t < duree:
        r = rng.random()
        if r < 0.45 and len(tenues) < 6:
            n = rng.randrange(36, 97)
            m = (0x90, n, rng.randrange(1, 128))
            if n in tenues:
                continue
            tenues.append(n)
        elif r < 0.85 and tenues:
            n = tenues.pop(rng.randrange(len(tenues)))
            m = (0x90, n, 0) if rng.random() < 0.5 else (0x80, n, 64)
        elif r < 0.90:
            m = (0xB0, 64, rng.choice((0, 127)))
        elif r < 0.92:
            m = (0xC0, rng.randrange(16))
        else:                                          # une rafale de molette
            k = rng.choice((0xE0, 0xB0))
            for _ in range(rng.randrange(3, 12)):
                m = (0xE0, rng.randrange(128), rng.randrange(128)) if k == 0xE0 else (0xB0, 1, rng.randrange(128))
                ev.append((t, m))
                t += 1000
            continue
        ev.append((t, m))
        t += rng.uniform(960, 2 * vite)
    for n in tenues + [None]:
        if n is not None:
            ev.append((t, (0x80, n, 0)))
        else:
            ev.append((t, (0xB0, 64, 0)))
        t += 1000
    sortie, fin = [], 0.0
    for t, m in ev:                                    # statut implicite, horloge et time code mêlés
        o = list(m)
        if o[0] == statut and rng.random() < 0.7:
            o = o[1:]
        statut = m[0]
        t = max(t, fin)
        if rng.random() < 0.3:
            o.insert(rng.randrange(len(o) + 1), 0xF8)
        if rng.random() < 0.1:
            o = [0xF1, rng.randrange(128)] + ([statut] if len(o) < len(m) else []) + o
            o = o if o[2] >= 0x80 else o[:2] + list(m)
        fin = t + len(o) * P.OCTET
        utile = max(i for i, x in enumerate(o) if x != 0xF8) + 1      # connu dès son dernier octet de donnée
        sortie.append((t, t + utile * P.OCTET - 40, m, o))
    return sortie


def partie(arg):
    graine, vite, lecture, coupures = arg
    rng = random.Random(graine)
    p, voix = P.ProMicro(), Voix()
    t = p.avancer(20_000)
    for _ in range(4):                                 # l'appel : seize impulsions, puis le vrai échange
        p.impulsion(t)
        for _ in range(24):
            t += 64
            p.impulsion(t)
        t += 4000
    J = jeu(rng, 3e6, vite)
    base = t + 30_000
    attente = [(base + a, base + b, m, o) for a, b, m, o in J]
    for a, _, _, o in attente:
        p.midi(a, o)
    k, etat, regl, declic, retards = 0, {"note": None, "porte": 0}, {}, None, []
    lus = faux = coupes = jouees = 0
    notes_en_cours = []                                # (fin du message, note) pas encore vues

    def connaitre(t):                                  # les messages arrivés avant t
        nonlocal k
        while k < len(attente) and attente[k][1] <= t:
            if voix.message(*(list(attente[k][2]) + [0])[:3]) == "note":
                notes_en_cours.append((attente[k][1], attente[k][2][1]))
            k += 1

    def lire(t):
        nonlocal lus, faux, coupes, declic, jouees
        coupe = rng.randrange(24) if rng.random() < coupures else None
        connaitre(t)
        p.impulsion(t)
        if p.busy(t + lecture):
            return t + 64, None
        v = 0
        for i in range(24):
            if i == coupe:
                coupes += 1
                return t + 400, False
            t += 64
            p.impulsion(t)
            v = v << 1 | p.busy(t + lecture)
        a, b, c = v >> 16, v >> 8 & 255, v & 255
        if P.controle(a, b) != c:
            faux += 1
            return t + 400, False
        t += 128
        p.impulsion(t)
        lus += 1
        if a & 0x80:
            regl[a & 127] = b
        else:
            neuve = b >> 7 and b >> 5 & 3 != declic
            etat.update(note=a, porte=b >> 7)
            declic = b >> 5 & 3
            if neuve:
                jouees += 1
                while notes_en_cours and notes_en_cours[0][1] != a:
                    notes_en_cours.pop(0)              # dépassée par une plus récente
                assert notes_en_cours, "note inventée : %d" % a
                retards.append(t - notes_en_cours.pop(0)[0])
        return t + 64, True

    fin = attente[-1][1] + 400_000
    while t < fin:
        # une ligne : une demande, puis 3 à 27 ms de calcul où BUSY est surveillé
        t, _ = lire(t)
        t += rng.uniform(600, 2500)
        bout = t + rng.uniform(2000, 24_000)
        while t < bout:
            t += rng.choice((128, 256))
            if not p.busy(t):
                for _ in range(4):
                    t, bon = lire(t + 64)
                    if bon is not False:
                        break
    connaitre(fin)
    assert k == len(attente)
    assert etat["porte"] == voix.porte and (etat["note"] == voix.note), (etat, voix.note, voix.porte)
    for r, v in voix.reglages.items():
        assert regl.get(r) == v, (r, regl.get(r), v)
    assert not any(b < 0 for b in retards)
    assert not notes_en_cours, notes_en_cours
    p.finir()
    notes = sum(1 for _, _, m, _ in attente if m[0] == 0x90 and m[-1])
    return notes, jouees, lus, faux, coupes, retards


def debranche():
    """Le CPC s'en va (retour au mode MIDITEST), revient ; le Pro Micro est débranché puis rebranché."""
    p = P.ProMicro()
    t = p.avancer(20_000)

    def appeler(t):
        for n in range(6):
            m, bon, t = P.echange(p, t, force=True)
            t += 4000
            if m and bon:
                return m, t
        raise AssertionError("le Pro Micro ne répond pas")

    m, t = appeler(t)
    for _ in range(5):
        m, bon, t = P.echange(p, t)
        t += 5000
        assert bon
    t = p.midi(t + 1000, (0x90, 60, 100))
    m, bon, t = P.echange(p, t + 500)
    assert bon and m[0] == 60 and m[1] >> 7, m
    t += 1_000_000                                     # le CPC s'arrête : une note repart en série
    t = p.midi(t, (0x90, 64, 101)) + 30_000
    p.avancer(t)
    m, t = appeler(t)                                  # il revient
    for _ in range(5):
        _, bon, t = P.echange(p, t)
        t += 5000
    t = p.midi(t, (62, 99))                            # (statut implicite)
    m, bon, t = P.echange(p, t + 500)
    assert bon and m[0] == 62 and m[1] >> 7, m
    p.rebrancher()
    t = p.avancer(t + 30_000)
    m, t = appeler(t)
    serie = [o for _, o in p.finir()]
    assert serie[-3:] == [0x90, 64, 101] and set(serie[:-3]) == {0x80}, serie
    return "le CPC part (une note passe en série, comme en v1.1), revient ; Pro Micro débranché puis rebranché : reconnu"


def main():
    t0 = time.time()
    # (graine, µs entre les notes, instant de lecture après l'impulsion, part d'échanges coupés)
    taches = [(g, v, l, c) for g, (v, l, c) in enumerate(
        [(8000, 40, 0)] * 3 + [(2000, 40, 0)] * 3 + [(30000, 40, 0)] * 2 + [(8000, 40, 0.3)] * 2 + [(8000, 20, 0)] * 2)]
    with Pool(min(12, (os.cpu_count() or 2))) as pool:
        d = pool.apply_async(debranche)
        R = pool.map(partie, taches, chunksize=1)
        for (g, v, l, c), (notes, jouees, lus, faux, coupes, ret) in zip(taches, R):
            ret.sort()
            print("OK    partie %2d : %3d notes (une toutes les %4.1f ms), %3d dites, les autres dépassées par une plus "
                  "récente ; %4d messages, %d faux%s ; bits lus à %d µs ; note connue en %.1f ms (pire %.1f)"
                  % (g, notes, v / 1000 + .5, jouees, lus, faux, ", %d échanges coupés" % coupes if coupes else "", l,
                     ret[len(ret) // 2] / 1000, ret[-1] / 1000))
        print("OK   ", d.get())
    print("TOUT EST BON (%.0f s)" % (time.time() - t0))


if __name__ == "__main__":
    main()
