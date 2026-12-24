"""test_noel.py : la démo de Noël, jouée par le vrai programme dans le CPC simulé.

    air 1 à 8     l'horloge   le temps compté par le programme est le temps réel, à la microseconde
                  le son      un point toutes les 64 µs, chaque onde conforme au modèle
                  la musique  chaque note, basse, frappe et accord de la partition, à l'heure
                  l'écran     dix fois par seconde, chaque octet : la neige ne laisse pas de traces,
                              l'onde, le texte, le traîneau et les bras sont où il faut
                  les éclairs jamais plus de trois par seconde
    boucle        après le dernier air, le premier
    clavier       quelqu'un joue sur un clavier MIDI pendant la démo : ses notes partent
                  aussitôt, le groupe continue ; puis la mélodie revient
    allers        du synthé à la démo et retour, plusieurs fois ; ESPACE : l'air suivant

    RASM=... python tools/test_noel.py [nom d'un essai...]
"""
import functools
import os
import random
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import banc  # noqa: E402
import dessin  # noqa: E402
import gen_noel as N  # noqa: E402
import image_noel as I  # noqa: E402
import musique  # noqa: E402
import partition as P  # noqa: E402
import test_ecran  # noqa: E402
import visuel_noel as V  # noqa: E402

PAIRE, MS = 128, 1000                         # µs
RETURN, ESPACE, ESC = 18, 47, 66              # touches : 8 x ligne + bit
TEMOIN = 0xA5


class BancNoel(banc.Banc):
    """Le banc du moteur ; le programme part comme s'il venait de lancer la démo."""
    def __init__(self, air=0, code=None, controler=True, demo=1, cpc=None, images=False):
        """cpc : un CPC où tout est déjà en place, arrêté en d_depart (test_disque.py)."""
        super().__init__(code, controler, cpc=cpc)
        c, s = self.c, self.sym
        c.strict.append((s["M_NOEL_CODE"], s["M_NOEL_PROG"]))
        self.pm.branche = False
        c.m.pc = s["D_DEPART"]
        if cpc is None:
            c.m.a = demo
        self.pile = s["M_FIN_COURBES"], 0xC000
        c.poke(self.pile[0], bytes([TEMOIN]) * (self.pile[1] - self.pile[0] - 8))
        self.decalages, self.etapes, self.notes, self.airs = set(), [], [], []
        self.arrets.update({s["D_BOUCLE"]: self._boucle, s["V_TEMPS"]: self._temps, s["D_PART"]: self._part})
        self.t0, self.air, self.departs = None, air, 0
        self.scene, self.vues, self.prochaine = Scene(self) if images else None, 0, 0

    def _part(self):
        """L'image est dessinée, le moteur va partir."""
        self.c.poke(self.sym["VERS_AIR"] + 1, bytes([self.air]))
        del self.points[:], self.puce[:]
        self.departs += 1
        self.t0, self.prochaine = None, self.c.t + 300 * MS      # (d'ici là, tout aura été dessiné une première fois)

    def _boucle(self):
        h = (self.v("horloge", 2) + self.c.m.a + (self.c.m.alt_de & 255)) & 0xFFFF
        if self.t0 is None:
            self.t0 = self.c.t
            self.decalages.clear()
        ecart = self.c.t - self.t0 - PAIRE * h
        self.decalages.add(ecart % (PAIRE << 16))
        if self.scene and self.c.t >= self.prochaine:
            self.prochaine = self.c.t + 97 * MS
            self.vues += self.scene.verifier()

    def _temps(self):
        r = (self.v("horloge", 2) - self.v("prochain", 2) + 0x8000 & 0xFFFF) - 0x8000
        self.etapes.append((self.c.t, r))
        if self.v("piste", 2) == self.sym["PISTES"]:
            l = self.c.mem[self.sym["PISTES"] + 2] | self.c.mem[self.sym["PISTES"] + 3] << 8
            if self.c.mem[l] == P.RENVOI:
                self.airs.append((self.c.t - r * PAIRE, self.c.mem[l + 1]))

    def _depart(self):
        super()._depart()
        self.notes.append((self.c.t, self.v("v_note"), self.v("velo"), self.v("son") + 1))

    def debut(self):
        """Le premier air commence."""
        n = len(self.airs)
        while len(self.airs) == n:
            self.jouer(self.c.t + 1 * MS)
        return self.airs[-1][0]

    def reste_de_pile(self):
        """Octets que la pile n'a jamais touchés."""
        m = self.c.mem[self.pile[0]:self.pile[1]]
        return next(i for i, x in enumerate(m) if x != TEMOIN)


# --- l'écran, refait en Python d'après l'état du programme ------------------------------------------
def lettres(p, x, y, texte, encre):
    for c in texte:
        for l, v in enumerate(I.POLICE[c]):
            for k in range(3):
                if v >> 2 - k & 1:
                    p[y + l][x + k] = encre
        x += 4


@functools.lru_cache(None)
def fond():
    return I.memoire(I.dessine())


class Scene:
    def __init__(self, b):
        self.b = b
        self.fond = fond()
        l = V.bras()
        copies = [(l[i] | l[i + 1] << 8, l[i + 2] | l[i + 3] << 8) for i in range(0, 64, 4)]

        def copier(m, c):
            m = bytearray(m)
            for vers, depuis in c:
                for y in range(0, 0x4000, 0x800):
                    m[vers - 0xC000 + y:vers - 0xC000 + y + 6] = m[depuis - 0xC000 + y:depuis - 0xC000 + y + 6]
            return bytes(m)
        self.bras = {32: copier(self.fond, copies[8:])}
        self.bras[0] = copier(self.bras[32], copies[:8])
        assert self.bras[0] == self.fond, "les bras ne reviennent pas à leur place"
        self.z_bras = [i for o in I.BRAS for r in range(4, 9) for i in self.zone(o, 8 * r, I.GANT[0], 8)]
        self.z_panneau = self.zone(*I.PANNEAU)
        self.z_nom = self.zone(I.ECRAN[0], I.ECRAN[1], I.ECRAN[2], 8)
        self.z_ciel = self.zone(0, 8 * I.TRAINEAU[0], 80, 8)
        self.traineau = I.traineau()
        self.pages, self.noms = {}, {}
        self.palette, self.depuis = None, 0

    @staticmethod
    def zone(o, y, n, h):
        return [V.ecran(o + k, y + l) - 0xC000 for k in range(n) for l in range(h)]

    def texte(self, garde, k, texte, zone, largeur, centre):
        """Les octets d'un texte dans sa zone."""
        if k not in garde:
            p = [[I.NOIR] * 160 for _ in range(200)]
            encre = None
            for r, l in enumerate(texte.split("|")):
                n = sum(c not in V.COULEURS for c in l)
                x = 2 * zone[0] + 4 * ((largeur - n) // 2 if centre else 0)
                for c in l:
                    if c in V.COULEURS:
                        encre = (I.JAUNE, I.VERT, I.BLANC)[V.COULEURS[c]]
                    else:
                        lettres(p, x, zone[1] + 8 * r, c, encre)
                        x += 4
            garde[k] = I.memoire(p)
        return garde[k]

    def verifier(self):
        """Compare l'écran entier ; rend 1."""
        b, s, mem = self.b, self.b.sym, self.b.c.mem
        v, mot = b.v, lambda a: mem[a] | mem[a + 1] << 8
        vu, veut, sauf = bytes(mem[0xC000:0x10000]), bytearray(self.fond), []
        # les bras
        if v("br_n"):
            sauf += self.z_bras
        else:
            for i in self.z_bras:
                veut[i] = self.bras[v("br_s")][i]
        # le traîneau
        if v("tr_k"):
            sauf += self.z_ciel
        elif v("tr_oui"):
            for i in self.z_ciel:
                veut[i] = 0
            for l, t in enumerate(self.traineau):
                for c in range(I.TRAINEAU[1]):
                    x = (v("tr_x") + 1 + c) & 255
                    if x < 80:
                        veut[V.ecran(x, 8 * I.TRAINEAU[0] + l) - 0xC000] = V.pack_pair(int(t[2 * c]), int(t[2 * c + 1]))
        # le panneau et le nom du son
        a = s["TX_P"]
        if mem[a]:
            sauf += self.z_panneau
        elif mot(a + 4):
            ou = mot(a + 4)                                   # la page qui commence juste avant (l'une d'elles est ailleurs)
            k = max(range(len(musique.PAGES)), key=lambda k: s["PAGE_%d" % k] if s["PAGE_%d" % k] < ou else -1)
            t = self.texte(self.pages, k, musique.PAGES[k], I.PANNEAU, V.LARGEUR, True)
            for i in self.z_panneau:
                veut[i] = t[i]
        if mem[s["TX_M"]]:
            sauf += self.z_nom
        elif v("no_vu") < 255:
            t = self.texte(self.noms, v("no_vu"), V.NOMS[v("no_vu")], I.ECRAN, V.LARGEUR_NOM, False)
            for i in self.z_nom:
                veut[i] = t[i]
        # l'onde : un tiret par colonne
        for k in range(I.ECRAN[2]):
            a = mot((V.VIVE << 8 | V.TRACE) + 4 * k)
            assert (a & 0x7FF) % 80 == I.ECRAN[0] + k and I.ECRAN[1] + 8 <= (a & 0x7FF) // 80 * 8 + (a >> 11 & 7) < I.ECRAN[1] + I.ECRAN[3], hex(a)
            veut[a - 0xC000] = veut[a + 0x800 - 0xC000] = V.deux(I.VERT)
        # la neige : près, loin, près...
        for k in range(V.FLOCONS):
            a = mot((V.VIVE << 8 | V.NEIGE) + 4 * k)
            cache = mem[(V.VIVE << 8 | V.NEIGE) + 4 * k + 2]
            assert cache == veut[a - 0xC000] or a - 0xC000 in sauf, "le flocon %d cache %02X au lieu de %02X" % (k, cache, veut[a - 0xC000])
            veut[a - 0xC000] = cache & 0xAA | V.deux(0, I.BLEUTE) if k & 1 else cache & 0x55 | V.deux(I.BLANC, 0)
        sauf = set(sauf)
        faux = [i for i in range(0x4000) if vu[i] != veut[i] and i not in sauf]
        assert not faux, "écran : %d octets faux : %s" % (len(faux), ["%d,%d : %02X au lieu de %02X" % (
            (i & 0x7FF) % 80, (i & 0x7FF) // 80 * 8 + (i >> 11), vu[i], veut[i]) for i in faux[:4]])
        # les couleurs : une seconde après un changement de palette, chacune est à sa place
        if v("v_pal") != self.palette:
            self.palette, self.depuis = v("v_pal"), b.c.t
        if b.c.t - self.depuis > 1000 * MS and v("rid_n") == v("v_rideau"):
            pal = list(V.PALETTES.values())[self.palette]
            vues = [b.c.encres[e] for e in list(range(1, 10)) + [15]]
            assert vues == [V.couleur(pal[e]) & 31 for e in list(range(1, 10)) + [15]], ("couleurs", self.palette, vues)
        return 1


def eclairs(b, debut):
    """Le plus grand nombre d'éclairs (le ciel change, puis revient) en une seconde."""
    ciel, encre, vu = [], 0, None
    for t, x in b.c.gate_array:
        if x & 0xC0 == 0:
            encre = 16 if x & 16 else x & 15
        elif x & 0xC0 == 0x40 and encre == 0 and t >= debut:
            if x != vu:
                ciel.append(t)
            vu = x
    changements = max([sum(t <= u < t + 1_000_000 for u in ciel) for t in ciel] or [0])
    return (changements + 1) // 2


# --- ce que dit la partition --------------------------------------------------------------------------
def attendu(k):
    """{mélodie, basse, batterie, accords : [(ms, valeur)]}, durée en ms"""
    p = musique.AIRS[k]
    ms = p.noire / P.TICS
    r = {}
    for q in "mbda":
        r[q] = [(t * ms, e[q]) for t, e in sorted(p.ev.items()) if q in e and t < p.fin and (e[q] or q != "m")]
    return r, p.fin * ms


def groupe(b, but, debut, fin):
    """La basse et la batterie, jusqu'à cet instant (ms) : (ce qui ne va pas, retards de la basse, de la batterie)"""
    dit, basses, r0, frappes = [], [], None, []
    for t, r, v in b.puce:
        t = (t - debut) / 1000
        if r == 0:
            r0 = v
        elif r == 1:
            basses.append((t, r0 | v << 8))
        elif r == 6:
            frappes.append(t)
    basses = [x for x in basses if x[0] >= 0]
    voulu = [(t, P.periode(n)) for t, n in but["b"] if n and t < fin]
    if len(basses) < len(voulu) - 1:
        dit.append("basse : %d notes voulues, %d jouées" % (len(voulu), len(basses)))
    rb = [y[0] - x[0] for x, y in zip(voulu, basses) if x[1] == y[1]]
    if len(rb) < len(voulu) - 1:
        dit.append("basse : %d justes sur %d" % (len(rb), len(voulu)))
    if rb and max(rb) > 45:
        dit.append("basse en retard : %.0f ms" % max(rb))
    frappees = [(t, d) for t, d in but["d"] if t < fin - 30]
    rd = [min((f - t for f in frappes if f >= t), default=99) for t, _ in frappees]      # à chaque frappe voulue, une écriture du bruit
    if rd and max(rd) > 45:
        dit.append("batterie en retard : %s" % [(round(t), d, round(r)) for (t, d), r in zip(frappees, rd) if r > 45][:8])
    return dit, rb, rd


def q(v):
    v = sorted(v)
    return "%.0f/%.0f/%.0f" % (v[len(v) // 10], v[len(v) // 2], v[-1]) if v else "-"


def air(k, b=None):
    """Un air entier."""
    b = b or BancNoel(k, code=CODE, images=True)
    but, duree = attendu(k)
    debut = b.debut()
    b.jouer(int(debut + duree * 1000 - 20000))
    dit = []
    if len(b.decalages) != 1:
        dit.append("l'horloge dérive : %s" % sorted(b.decalages)[:4])
    if b.erreurs or b.cadence():
        dit.append("son : %s %s" % (b.erreurs[:2], b.cadence()[:2]))
    joue = [((t - debut) / 1000, n | (128 if v == 31 else 0)) for t, n, v, _ in b.notes]
    m = [(t, n) for t, n in but["m"] if t < duree - 40]
    retards = []
    if [n & 127 for _, n in m] != [n & 127 for _, n in joue][:len(m)]:
        i = next((i for i, (a, c) in enumerate(zip(m, joue)) if a[1] & 127 != c[1] & 127), min(len(m), len(joue)))
        dit.append("mélodie, note %d : voulu %s, joué %s" % (i, m[i:i + 3], joue[i:i + 3]))
    else:
        retards = [b_[0] - a[0] for a, b_ in zip(m, joue)]
    g, rb, rd = groupe(b, but, debut, duree)
    dit += g
    if retards:
        r = sorted(retards)
        if r[len(r) * 9 // 10] - r[len(r) // 10] > 14 or r[-1] > 40:
            dit.append("mélodie irrégulière : %s" % [(round(t), round(r)) for (t, _), r in zip(m, retards) if r > 24][:8])
    n = eclairs(b, debut)
    if n > 3:
        dit.append("%d éclairs en une seconde" % n)
    reste = b.reste_de_pile()
    if reste < 8:
        dit.append("la pile déborde")
    if b.scene and not b.vues:
        dit.append("écran jamais vérifié")
    assert not dit, " ; ".join(dit)
    return "%-30s %5.1f s, %3d ondes/s ; retard en ms (10 %%, médiane, pire) : notes %s, basse %s, batterie %s ; %3d écrans justes ; %d éclairs/s ; pile : reste %d" % (
        musique.AIRS[k].nom, duree / 1000, len(b.ondes) / (duree / 1000), q(retards), q(rb), q(rd), b.vues, n, reste)


def boucle():
    """Le dernier air, puis le premier recommence."""
    k = len(musique.AIRS) - 1
    b = BancNoel(k, code=CODE)
    duree = attendu(k)[1]
    debut = b.debut()
    while len(b.airs) < 2:
        b.jouer(b.c.t + 5 * MS)
        assert b.c.t < debut + duree * MS + 500 * MS, "l'air ne finit pas"
    (t1, a1), (t2, a2) = b.airs[:2]
    assert (a1, a2) == (k, 0) and abs(t2 - t1 - duree * MS) < 3 * MS, (b.airs, duree)
    b.notes.clear()
    b.jouer(t2 + 2500 * MS)
    voulu = [n & 127 for t, n in attendu(0)[0]["m"] if t < 2400]
    assert [n for _, n, _, _ in b.notes][:len(voulu)] == voulu and not b.erreurs and not b.cadence()
    return "après l'air %d, l'air 1 commence, %.2f ms à côté de la partition" % (k + 1, abs(t2 - t1 - duree * MS) / MS)


def clavier(graine):
    """Un clavier MIDI pendant la démo."""
    rng = random.Random(graine)
    k = graine % len(musique.AIRS)
    b = BancNoel(k, code=CODE, images=True)
    b.pm.branche = True
    but, duree = attendu(k)
    debut = b.debut()
    fin, retards, n = min(duree, 11000) * MS + debut, [], 0
    b.jouer(debut + 1500 * MS)
    jeu = b.c.t
    while b.c.t < fin - 2500 * MS:                     # il joue...
        t, note = b.c.t, rng.randrange(40, 90)
        b.pm.note(t, note, rng.randrange(40, 128))
        b.jouer(t + rng.choice((70, 120, 200, 350)) * MS)
        ici = [x for x in b.notes if x[0] >= t and x[1] == note]
        assert ici, ("note jamais jouée", note, (t - debut) / 1e6)
        retards.append((ici[0][0] - t) / MS)
        n += 1
        if rng.random() < .6:
            b.pm.relache(b.c.t)
            b.jouer(b.c.t + rng.choice((30, 90)) * MS)
    arret = b.c.t
    b.pm.relache(arret)
    b.jouer(fin - 25 * MS)
    dit, rb, rd = groupe(b, but, debut, (fin - debut) / MS - 40)
    assert not dit and not b.erreurs and not b.cadence() and len(b.decalages) == 1, (dit, b.erreurs[:2], b.cadence()[:2], len(b.decalages))
    assert max(retards) < 60, sorted(retards)[-4:]
    # le groupe reprend la mélodie quand personne n'a joué pendant N.JAM de ses notes
    m = [t for t, _ in but["m"]]
    dernier = max(i for i, t in enumerate(m) if t * MS + debut < arret)
    reprise = [t for t, _, _, _ in b.notes if t > arret + 100 * MS]
    retour = "la mélodie revient %.1f s après" % ((reprise[0] - arret) / 1e6) if reprise else "le groupe attend encore"
    assert not reprise or dernier + N.JAM - 3 <= sum(t * MS + debut < reprise[0] for t in m), "la mélodie revient trop tôt"
    return "%s : %d notes jouées par-dessus en %.1f s, retard %s ms ; basse %s, batterie %s ; %d écrans justes ; %s" % (
        musique.AIRS[k].nom, n, (arret - jeu) / 1e6, q(retards), q(rb), q(rd), b.vues, retour)


def allers(graine):
    """Synthé, démo, synthé... avec un clavier MIDI."""
    b = BancNoel(0, code=CODE, demo=0, images=True)
    b.pm.branche, b.pm.synthe = True, False            # (il vient de s'allumer : le CPC doit se faire reconnaître)
    c, s, rng = b.c, b.sym, random.Random(graine)
    lieux = [(e.split("+")[0].upper(), v) for e, v in N.ECHANGES if "+" not in e]
    lieux = [(s[e], int(v[1:], 16) if isinstance(v, str) else v) for e, v in lieux]
    avant = [c.mem[a] for a, _ in lieux]
    attente, retour, airs = 0, 0, []

    def appuyer(touche, ms=60):
        c.keys = {touche}
        b.jouer(c.t + ms * MS)

    def synthe(notes):
        t, n = c.t, b.departs
        while b.v("noel") or not b.v("lien_ok") or b.departs == n:
            b.jouer(c.t + 1 * MS)
            assert c.t < t + 4000 * MS, "le synthé ne revient pas"
        assert c.mode_video == 1 and c.crtc[6] == 25 and c.crtc[13] == 0 and c.crtc[1] == 40
        assert [c.mem[a] for a, _ in lieux] == avant, "le moteur n'est pas remis en état"
        b.jouer(c.t + 50 * MS)
        if notes:
            b.pm.note(c.t, 60, 100)                    # assez longtemps pour que chaque cadre soit tracé en entier
            test_ecran.attendre(b, 200)
            colonnes = set()
            while len(colonnes) < 24:
                test_ecran.attendre(b, 5)
                colonnes.add(b.v("mod_x"))
            test_ecran.attendre(b, 200)
            b.pm.relache(c.t)
            test_ecran.attendre(b, 100)
        for _ in range(notes):
            b.pm.reglage(c.t, 2, rng.randrange(16))
            n, t = rng.randrange(40, 90), c.t
            b.pm.note(t, n, 100)
            test_ecran.attendre(b, 150)
            assert [x for x in b.notes if x[0] >= t and x[1] == n], "le synthé ne joue pas"
            while not test_ecran.comparer(b):          # (la liste des sons défile encore)
                test_ecran.attendre(b, 5)
            b.pm.relache(c.t)
            test_ecran.attendre(b, 60)
        assert not b.erreurs and not b.cadence(), (b.erreurs[:2], b.cadence()[:3])

    synthe(0)
    for tour in range(2):
        t, n = c.t, len(b.airs)
        appuyer(RETURN)
        c.keys = set() if graine & 1 else {RETURN}     # (une touche gardée enfoncée ne doit rien changer)
        while len(b.airs) == n:
            b.jouer(c.t + 1 * MS)
        attente = max(attente, (c.t - t) / 1e6)
        assert c.mode_video == 0 and [c.mem[a] for a, _ in lieux] == [v for _, v in lieux]
        b.jouer(c.t + rng.choice((300, 900, 1700)) * MS)
        c.keys = set()
        for _ in range(graine):
            n = len(b.airs)
            appuyer(ESPACE)
            assert len(b.airs) == n + 1 and b.airs[-1][1] == (b.airs[-2][1] + 1) % 8, b.airs[-2:]
            airs.append(b.airs[-1][1] + 1)
            c.keys = set()
            b.jouer(c.t + rng.choice((150, 500)) * MS)
        assert not b.erreurs and not b.cadence() and len(b.decalages) == 1, (b.erreurs[:2], b.cadence()[:3], b.decalages)
        t = c.t
        appuyer(ESC, 5)                                # (gardé bien trop longtemps : le synthé ne doit pas s'arrêter)
        synthe(3 * tour)
        retour = max(retour, (c.t - t) / 1e6) if not tour else retour
        c.keys = set()
        b.jouer(c.t + 50 * MS)
    reste = b.reste_de_pile()
    assert reste >= 8, "la pile déborde"
    return "deux allers-retours ; la démo commence %.1f s après RETURN, le synthé revient en %.1f s ; ESPACE : airs %s ; %d écrans de démo justes ; pile : reste %d" % (
        attente, retour, airs, b.vues, reste)


ESSAIS = dict([("air %d" % (k + 1), lambda k=k: air(k)) for k in range(len(musique.AIRS))] + [("boucle", boucle)]
              + [("allers %d" % (g + 1), lambda g=g: allers(g)) for g in range(4)] + [("clavier %d" % (g + 1), lambda g=g: clavier(g)) for g in range(4)])


def lancer(nom):
    t = time.time()
    try:
        return nom, True, ESSAIS[nom](), time.time() - t
    except Exception as e:                             # noqa: BLE001
        import traceback
        return nom, False, "".join(traceback.format_exception(e)[-3:]).strip(), time.time() - t


if __name__ == "__main__":
    CODE = banc.assembler()
    fond()                                             # (une fois pour toutes, avant de se partager le travail)
    noms = [n for n in ESSAIS if not sys.argv[1:] or any(n == a or n.startswith(a + " ") for a in sys.argv[1:])]
    noms.sort(key=lambda n: -(attendu(int(n[4:]) - 1)[1] if n.startswith("air ") else 15000))      # les plus longs d'abord
    bons = 0
    with Pool(min(13, len(noms))) as p:
        for nom, bon, texte, duree in p.imap_unordered(lancer, noms, chunksize=1):
            bons += bon
            print("%-5s %-10s %s (%.0f s)" % ("OK" if bon else "FAUTE", nom, texte, duree), flush=True)
    print("%d essais sur %d" % (bons, len(noms)))
    sys.exit(bons != len(noms))
