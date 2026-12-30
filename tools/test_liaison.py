"""test_liaison.py : le vrai programme du Pro Micro face à un CPC simplifié.

    parties      un son riche : le dernier état, toujours juste, même quand un échange est coupé
    accords      un son à accords : chaque touche, une seule fois, dans l'ordre ; la pédale
    programmes   un changement de son et un accord dans le même souffle : rien ne se perd
    débordement  le CPC n'écoute plus pendant une demi-seconde de jeu ; « tout couper »
    débranché    le Pro Micro perd son alimentation, ou le CPC s'en va
    MIDITEST     le CPC ne demande rien : les mêmes notes, aux mêmes instants que le
                 programme de CPC-MIDI v1.1 (MIDITEST_HEX = son .hex ; sinon, pas d'essai)

Le CPC de cet essai fait ce que fait le programme : il regarde BUSY toutes les
0,13 ms pendant ses calculs, demande une fois par ligne s'il y a du nouveau, et
vient tout de suite quand la ligne tombe.  Ici ses temps sont tirés au hasard ;
entre deux échanges, au moins 0,5 ms (0,64 dans le vrai programme).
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


REPOS = 500                    # µs, au moins, entre deux échanges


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
            return t + REPOS, None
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
            neuve = b >> 7 and (b >> 5 & 3, a) != declic
            etat.update(note=a, porte=b >> 7)
            declic = b >> 5 & 3, a
            if neuve:
                jouees += 1
                while notes_en_cours and notes_en_cours[0][1] != a:
                    notes_en_cours.pop(0)              # dépassée par une plus récente
                assert notes_en_cours, "note inventée : %d" % a
                retards.append(t - notes_en_cours.pop(0)[0])
        return t + REPOS, True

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


class CPC:
    """Un CPC simplifié qui suit la règle des genres : un son à accords pour les programmes 8 et plus."""
    def __init__(self, rng, coupures=0.0):
        self.p, self.rng, self.coupures = P.ProMicro(), rng, coupures
        self.accords, self.dit, self.recus, self.reglages, self.coupes = False, None, [], {}, 0
        self.t = self.p.avancer(20_000)
        for _ in range(4):                             # l'appel, sans regarder les réponses
            P.echange(self.p, self.t, force=True, accords=self.accords)
            self.t += 6000
        self.recus.clear()

    def lire(self):
        coupe = self.rng.randrange(24) if self.rng.random() < self.coupures else None
        m, bon, self.t = P.echange(self.p, self.t, coupe=coupe, accords=self.accords)
        self.coupes += not bon
        self.t += 400 if not bon else 0
        if not (m and bon) or m[:2] == self.dit:
            return m
        if m[0] & 0x80:
            self.reglages[m[0] & 127] = m[1]
            if m[0] == 0x82:
                self.accords = m[1] >= 8
            self.recus.append((self.t, "programme" if m[0] == 0x82 else "carte" if m[0] == 0x88 else "reglage", m[1]))
        else:
            self.dit = m[:2]
            self.recus.append((self.t, "touche", (m[0], m[1] >> 7, m[1] & 31)))
        return m

    def vivre(self, fin, lent=(2000, 8000)):
        """Une demande à chaque passage ; si un message arrive, on en prend jusqu'à six d'affilée ; BUSY surveillé."""
        while self.t < fin:
            for _ in range(6):
                if not self.lire():
                    break
                self.t += self.rng.uniform(REPOS, 1200)
            self.t += self.rng.uniform(REPOS, 1500)
            bout = self.t + self.rng.uniform(*lent)
            while self.t < bout and self.p.busy(self.t):
                self.t += self.rng.choice((128, 256))
            self.t += 64

    def touches(self, depuis=0):
        r = [x for _, genre, x in self.recus[depuis:] if genre == "touche"]
        return r


class Touches:
    """Ce qui doit être dit pour un son à accords : ordre, et l'ensemble des notes qui sonnent."""
    def __init__(self):
        self.ordre, self.sonne, self.retenues, self.pedale = [], set(), set(), False

    def message(self, s, a, b=0):
        t = s & 0xF0
        if t == 0x90 and b:
            self.ordre.append((a, 1, b >> 2))
            self.sonne.add(a)
            self.retenues.discard(a)
        elif t in (0x80, 0x90):
            if self.pedale:
                self.retenues.add(a)
            else:
                self.ordre.append((a, 0, 0))
                self.sonne.discard(a)
        elif t == 0xB0 and a == 64:
            self.pedale = b >= 64
            if not self.pedale:
                self.ordre.append(("pédale", frozenset(self.retenues), 0))
                self.sonne -= self.retenues
                self.retenues = set()


def suivre(ordre, dites):
    """Les touches dites sont-elles celles de « ordre », dans l'ordre ?  Celles que la pédale tenait viennent quand elles veulent."""
    i, permises, faux = 0, [], None
    for k, d in enumerate(dites + [None]):
        while i < len(ordre) and ordre[i][0] == "pédale":
            permises.append(set(ordre[i][1]))
            i += 1
        if d is None:
            break
        if i < len(ordre) and d == ordre[i]:
            i += 1
        elif not d[1] and any(d[0] in x for x in permises):
            for x in permises:
                x.discard(d[0])
        else:
            faux = k, d, ordre[i:i + 3]
            break
    return faux if faux or i == len(ordre) else ("jamais dites", ordre[i:i + 4], len(ordre) - i)


def accords(arg):
    graine, vite, coupures = arg
    rng = random.Random(1000 + graine)
    c = CPC(rng, coupures)
    c.p.midi(c.t, (0xC0, 9))
    c.vivre(c.t + 60_000)
    assert c.accords and c.reglages[2] == 9 and not c.touches(), c.recus
    base, modele = c.t + 5000, Touches()
    J = [x for x in jeu(rng, 2.5e6, vite) if x[2][0] != 0xC0]
    for a, _, _, o in J:
        c.p.midi(base + a, o)
    c.vivre(base + J[-1][1] + 500_000)
    connues = {}
    for _, z, m, _ in J:
        n = len(modele.ordre)
        modele.message(*m)
        if m[0] == 0x90 and m[-1]:
            connues.setdefault((m[1], m[2] >> 2), []).append(base + z)
        assert len(modele.ordre) <= n + 1
    faux = suivre(modele.ordre, c.touches())
    assert faux is None, faux
    assert not modele.sonne and all(c.reglages.get(r) == v for r, v in {**{r: v for x in [Voix()] for _, _, m, _ in J if not x.message(*(list(m) + [0])[:3])
                                                                          for r, v in x.reglages.items()}}.items())
    retards = sorted(t - connues[x[0], x[2]].pop(0) for t, g, x in c.recus if g == "touche" and x[1])
    c.p.finir()
    sonne = sum(1 for x in modele.ordre if x[1] == 1)
    return ("%3d touches enfoncées (une toutes les %4.1f ms), toutes dites, dans l'ordre%s ; connues en %.1f ms (pire %.1f)"
            % (sonne, vite / 1000 + .5, ", malgré %d échanges coupés" % c.coupes if coupures else "", retards[len(retards) // 2] / 1000, retards[-1] / 1000))


def programmes(graine):
    """Un programme, puis un accord collé derrière : à accords, trois touches ; riche, la dernière."""
    rng = random.Random(2000 + graine)
    c, n = CPC(rng), 0
    c.vivre(c.t + 50_000)
    for k in range(40):
        prog, notes, k0 = rng.randrange(16), rng.sample(range(36, 97), 3), len(c.recus)
        octets = [0xC0, prog, 0x90] + [x for n_ in notes for x in (n_, 100)]
        t = c.t + rng.uniform(0, 8000)
        c.p.midi(t, octets)
        c.vivre(t + 60_000, lent=(2000, 20_000))
        r = [(g, x) for _, g, x in c.recus[k0:]]
        assert r[0] == ("programme", prog) and [g for g, _ in r].count("programme") == 1, r
        dites = [x for g, x in r if g == "touche"]
        if prog >= 8:
            assert dites == [(x, 1, 25) for x in notes], (k, notes, dites)
            n += 1
        else:
            assert dites[-1] == (notes[-1], 1, 25) and len(dites) <= 3, (k, notes, dites)
        k0 = len(c.recus)
        c.p.midi(c.t, [0x90] + [x for n_ in notes for x in (n_, 0)])
        c.vivre(c.t + 40_000)
        dites = c.touches(k0)
        assert dites == ([(x, 0, 0) for x in notes] if prog >= 8 else [(notes[-1], 0, 25)]), (k, notes, dites)
    c.p.finir()
    return "40 changements de son suivis aussitôt d'un accord (%d à accords) : rien de perdu" % n


def debordement():
    """Le CPC se tait une demi-seconde pendant que l'on joue ; puis « tout couper »."""
    c = CPC(random.Random(5))
    c.p.midi(c.t, (0xC0, 12))
    c.vivre(c.t + 60_000)
    t, k0 = c.t, len(c.recus)
    for i in range(90):                                # 90 touches, 180 événements : la file en garde 64
        t = c.p.midi(t, (0x90, 30 + i % 60, 90, 30 + i % 60, 0))
    c.t = t + 2000
    c.vivre(c.t + 400_000)
    r = [(g, x) for _, g, x in c.recus[k0:]]
    assert ("carte", 3) in r, r[:5]                    # (le CPC relâche tout)
    etat = {}
    for g, x in r:
        etat = {} if g == "carte" else {**etat, x[0]: x[1]} if g == "touche" else etat
    assert not any(etat.values()), etat
    for notes in (60, 64, 67), (50, 53, 57):
        k0 = len(c.recus)
        c.p.midi(c.t, [0x90] + [x for n in notes for x in (n, 100)])
        c.vivre(c.t + 40_000)
        assert c.touches(k0) == [(n, 1, 25) for n in notes]
        k0 = len(c.recus)
        c.p.midi(c.t, (0xB0, 64, 127, 0xB0, 123, 0))   # (la pédale est oubliée aussi)
        c.vivre(c.t + 40_000)
        assert [x for _, g, x in c.recus[k0:] if g == "carte"] == [3] and not c.touches(k0), c.recus[k0:]
        k0 = len(c.recus)
        c.p.midi(c.t, [0x90] + [x for n in notes for x in (n, 0)])
        c.vivre(c.t + 40_000)
        assert c.touches(k0) == [(n, 0, 0) for n in notes], c.recus[k0:]
    c.p.finir()
    return "180 touches sans être écouté : tout est relâché, la suite est juste ; « tout couper » aussi"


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


def en_messages(serie):
    """Les octets donnés en série -> [(instant, (statut, données...))], sans les réveils (un #80 seul)."""
    r, m = [], []
    for t, o in serie:
        m = [t, o] if o >= 0x80 else m + [o]
        if len(m) == (3 if m[1] & 0xE0 == 0xC0 else 4):
            r.append((m[0], tuple(m[1:])))
    return r


def miditest(graine):
    """Le même jeu MIDI pour les deux programmes, sans impulsion sur STROBE."""
    rng, jeu_, t = random.Random(graine), [], (5_500_000 if graine == 0 else 60_000)     # (d'abord sans clavier : do mi sol)
    tenues = []
    while t < 12_000_000:
        x = rng.random()
        if x < .02:
            t += rng.randrange(1_000_000, 1_600_000)   # un long silence
        elif x < .10:
            for i in range(rng.randrange(5, 60)):      # la molette, toutes les 1 à 4 ms
                jeu_.append((t, (0xE0, rng.randrange(128), rng.randrange(128)) if i % 3 else (0xB0, 1, rng.randrange(128))))
                t += rng.randrange(1000, 4000)
        elif x < .14:
            jeu_.append((t, (0xC0, rng.randrange(24))))
            t += rng.randrange(1500, 30_000)
        elif x < .24:
            jeu_.append((t, (0xF8,)))
            t += 1200
        elif tenues and (x < .55 or len(tenues) > 8):
            jeu_.append((t, (0x90, tenues.pop(rng.randrange(len(tenues))), 0)))
            t += rng.choice((3000, 8000, 40_000))
        else:
            tenues.append(rng.randrange(36, 96))
            jeu_.append((t, (0x90, tenues[-1], rng.randrange(1, 128))))
            t += rng.choice((2000, 5000, 15_000, 120_000))
    r = []
    for programme in (os.environ["MIDITEST_HEX"], P.HEX):
        p = P.ProMicro(programme)
        for quand, octets in jeu_:
            p.midi(quand, octets)
        p.avancer(t + 400_000)
        r.append(en_messages(p.finir()))
    progressif = lambda m: m[0] in (0xE0, 0xB0)        # noqa: E731 (molettes : regroupées selon l'instant, seule la dernière valeur compte)
    avant, apres = [[x for x in l if not progressif(x[1])] for l in r]
    assert [m for _, m in avant] == [m for _, m in apres], next((i, x, y) for i, (x, y) in enumerate(zip(avant, apres)) if x[1] != y[1])
    voulu = [m for _, m in jeu_ if len(m) > 1 and not progressif(m)]
    assert [m for _, m in apres][-len(voulu):] == voulu
    for s in (0xE0, 0xB0):
        fins = [[m for _, m in l if m[0] == s][-1] for l in r] + [[m for _, m in jeu_ if m[0] == s][-1]]
        assert fins[0] == fins[1] == fins[2], fins
    ecarts = sorted(abs(x - y) for (x, _), (y, _) in zip(avant, apres))
    return "MIDITEST : %d messages reçus ; les %d notes et programmes dans l'ordre, comme avec CPC-MIDI v1.1, à %.2f ms près (%.1f au pire)" % (
        len(jeu_), len(apres), ecarts[len(ecarts) // 2] / 1000, ecarts[-1] / 1000)


def main():
    t0 = time.time()
    # (graine, µs entre les notes, instant de lecture après l'impulsion, part d'échanges coupés)
    taches = [(g, v, l, c) for g, (v, l, c) in enumerate(
        [(8000, 40, 0)] * 3 + [(2000, 40, 0)] * 3 + [(30000, 40, 0)] * 2 + [(8000, 40, 0.3)] * 2 + [(8000, 20, 0)] * 2)]
    with Pool(min(12, (os.cpu_count() or 2))) as pool:
        d = [pool.apply_async(f, a) for f, a in [(debranche, ()), (debordement, ())] + [(programmes, (g,)) for g in range(3)]
             + [(miditest, (g,)) for g in range(4 * bool(os.environ.get("MIDITEST_HEX")))]
             + [(accords, ((g, v, c),)) for g, (v, c) in enumerate([(8000, 0), (8000, .3), (2000, 0), (2000, 0), (3000, .2), (30000, 0), (15000, 0)])]]
        R = pool.map(partie, taches, chunksize=1)
        for (g, v, l, c), (notes, jouees, lus, faux, coupes, ret) in zip(taches, R):
            ret.sort()
            print("OK    partie %2d : %3d notes (une toutes les %4.1f ms), %3d dites, les autres dépassées par une plus "
                  "récente ; %4d messages, %d faux%s ; bits lus à %d µs ; note connue en %.1f ms (pire %.1f)"
                  % (g, notes, v / 1000 + .5, jouees, lus, faux, ", %d échanges coupés" % coupes if coupes else "", l,
                     ret[len(ret) // 2] / 1000, ret[-1] / 1000))
        for x in d:
            print("OK   ", x.get())
    print("TOUT EST BON (%.0f s)" % (time.time() - t0))


if __name__ == "__main__":
    main()
