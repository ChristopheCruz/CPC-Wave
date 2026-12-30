"""banc.py : le moteur dans le CPC simulé, avec un Pro Micro rapide écrit en Python.

    b = Banc() ; b.pm.note(t, 60, 100) ; b.pm.relache(t2) ; b.jouer(jusqu_a)
    b.points : (instant, case, niveau) ; b.ondes : chaque onde calculée

À chaque onde, les réglages lus en mémoire passent dans le modèle (modele.py) et
le résultat est comparé case par case.  Il faut RASM et la bibliothèque z80.
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cpcsim  # noqa: E402
import gen_donnees as D  # noqa: E402
import gen_fenetre as F  # noqa: E402
import gen_moteur as G  # noqa: E402
import modele as M  # noqa: E402
import tranches as T  # noqa: E402
from promicro import controle  # noqa: E402


# la puce au départ : la sous-basse sur A, l'onde sur B, le bruit sur C, l'enveloppe à 0
PUCE = (7, 0x1E), (8, 0), (9, 0), (10, 0), (11, 1), (12, 0), (13, 0)


class FauxProMicro:
    """Le protocole de promicro.ino, sans les délais du microcontrôleur.

    accords : le CPC le demande par un coup de plus après chaque échange ; à partir de la version 3, chaque
    touche enfoncée ou relâchée est alors dite, dans l'ordre."""
    def __init__(self, version=3):
        self.version = version
        self.attente = []                     # (instant, octets, urgent) : messages à donner
        self.derniere, self.rang, self.bits, self.niveau = -10**9, 0, 0, 1
        self.donnes, self.t_coup, self.impulsions = [], 0, 0
        self.synthe, self.suite, self.branche = True, 0, True
        self.accords, self.en_plus, self.signaux = False, None, []

    # --- ce que joue le musicien
    def note(self, t, n, v=100):
        self.t_coup = (self.t_coup + 1) & 3
        self.derniere_note = n, v >> 2
        self.attente.append((t, [n, 0x80 | self.t_coup << 5 | v >> 2], True))

    def relache(self, t, n=None):
        """n : pour les accords, une touche précise."""
        if n is None:
            n, v = self.derniere_note
            self.attente.append((t, [n, self.t_coup << 5 | v], False))
        elif self.version >= 3:
            self.t_coup = (self.t_coup + 1) & 3
            self.attente.append((t, [n, self.t_coup << 5], True))
        elif n == self.derniere_note[0]:      # (l'ancien programme ne dit que la dernière note)
            self.attente.append((t, [n, self.t_coup << 5 | self.derniere_note[1]], False))

    def reglage(self, t, k, v):
        self.attente.append((t, [0x80 | k, v], False))

    # --- la ligne BUSY
    def pret(self, t):
        return [m for m in self.attente if m[0] <= t]

    def busy(self, t):
        if not self.branche or not self.synthe:
            return 1
        if self.rang == 0 and t - self.derniere > 60 and any(m[2] for m in self.pret(t)):
            return 0                          # une note attend
        return self.niveau

    def impulsion(self, t):
        self.impulsions += 1
        ecart, self.derniere = t - self.derniere, t
        if self.synthe and ecart > 600_000 and self.impulsions > 1:
            self.synthe, self.suite = False, 0            # le CPC est parti (il enregistre) : tout recommence
        if not self.synthe:
            self.suite = self.suite + 1 if 40 <= ecart <= 160 else 0
            self.synthe = self.suite >= 16
            if self.synthe:                   # « me voici » : la version de la carte, avant tout le reste
                self.attente.insert(0, (t, [0x88, self.version], True))
                self.t_coup, self.rang, self.niveau = 0, 0, 1
            return
        if ecart > 240:                       # un nouvel échange ; combien de coups après la fin du précédent ?
            if self.en_plus in (0, 1):        # (davantage : le CPC lisait à l'aveugle)
                if self.accords != bool(self.en_plus):
                    self.signaux.append((t, bool(self.en_plus)))
                self.accords = bool(self.en_plus)
            self.rang, self.en_plus = 0, None
        if self.rang == 0:
            if self.en_plus is not None and self.version >= 3:
                self.en_plus += 1
                return
            p = self.pret(t)
            if not p:
                self.niveau, self.en_plus = 1, 0
                return
            self.message = next((m for m in p if m[1][0] == 0x88), None) or next((m for m in p if m[2]), p[0])
            a, b = self.message[1]
            self.bits, self.niveau, self.rang = a << 16 | b << 8 | controle(a, b), 0, 1
        elif self.rang <= 24:
            self.niveau = self.bits >> (24 - self.rang) & 1
            self.rang += 1
        else:
            self.niveau, self.rang, self.en_plus = 1, 0, 0
            self.attente.remove(self.message)
            self.donnes.append((t, self.message))


def assembler():
    """(octets à partir de #0008, étiquettes)"""
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, "a.asm"), "w") as f:
            f.write("        org #0008\n        include '%s'\n" % G.SORTIE)
        r = subprocess.run([T.RASM, "a.asm", "-o", "a", "-s", "-sq"], cwd=d, capture_output=True, text=True)
        assert r.returncode == 0, r.stdout[-3000:]
        sym = cpcsim.read_symbols(os.path.join(d, "a.sym"))
        F.accorder(sym)
        with open(os.path.join(d, "a.bin"), "rb") as f:
            return f.read(), sym


class Banc:
    def __init__(self, code=None, controler=True, sons=None, cpc=None):
        """cpc : un CPC où tout est déjà en place, arrêté au début du moteur (test_disque.py)."""
        self.code, self.sym = code or assembler()
        self.c = c = cpc or cpcsim.CPC(self.code, self.sym, load=0x8)
        self.zones = D.zones(sons)
        if cpc is None:
            fin = [(self.sym["MOTEUR"], self.sym["S_NOM"] + 10), (F.FENETRE, self.sym["M_FIN_FEN"]), (G.HAUT, self.sym["M_FIN_HAUT"]), (G.COURBES, self.sym["M_FIN_COURBES"])]
            assert not [(hex(a), hex(d)) for (b, a), data in self.zones.items() if not b for d, e in fin if a < e and d < a + len(data)], "deux choses au même endroit"
            for (b, a), data in self.zones.items():
                c.bank_poke(b, a, data) if b else c.poke(a, data)
            for r, v in PUCE:
                c.ay[r] = v
        self.pm = FauxProMicro()
        c.pro_micro = lambda z: self.pm.impulsion(z.t + 3)
        c.ligne_busy = lambda t: self.pm.busy(t + 2)
        c.firmware = False
        c.strict = [(0, 0x2000), (F.FENETRE, F.TEXTES), (G.HAUT, G.FIN_HAUT), (G.COURBES, G.FIN_COURBES)]
        self.points, self.puce, self.ondes, self.erreurs = [], [], [], []
        self.coups, self.heure = [], None     # toutes les écritures du noyau (pendant les accords, dans le registre 15)
        c.on_ay = self._ay
        self.controler = controler
        c.m.pc = self.sym["MOTEUR"]
        self.arrets = {self.sym["M_RAW0"]: self._avant, self.sym["M_ONDE1"]: self._apres, self.sym["M_DEP1"]: self._depart}

    def lire(self, a, n=1):
        """n octets de la mémoire normale, quelle que soit la banque dans la fenêtre."""
        return self.c.bank_peek(1, a, n) if 0x4000 <= a < 0x8000 else self.c.peek(a, n)

    def v(self, nom, n=1):
        return int.from_bytes(self.lire(self.sym[nom.upper()], n), "little")

    def _ay(self, t, reg, val):
        if self.heure is None:
            self.heure = t                    # (la première est du noyau)
        noyau = (t - self.heure) % 64 in (0, T.RETARD_AY, T.RETARD_TOUCHES)     # (les autres viennent 30 µs plus tard)
        if noyau:
            self.coups.append(t + 4)
        if noyau and reg == 9:
            self.points.append((t + 4, self.c.m.l, val))
        elif not noyau:
            self.puce.append((t + 4, reg, val))

    def _page(self, p, banque=None):
        c = self.c
        if banque is None:
            return bytes(c.mem[p << 8:(p << 8) + 256])
        return c.bank_peek(banque, p << 8, 256)

    def _avant(self):
        """Les boucles vont commencer : tout ce qu'elles liront."""
        r, v = M.Reglages(), self.v
        r.t, r.brut, r.deb = self.c.t, self.c.mem[self.sym["M_BX"] + 2], self.c.mem[self.sym["M_FE"] + 1]
        if self.c.m.ixl != r.brut:
            return                            # (la boucle repasse par ici)
        m = self.c.m
        r.pa, r.sa, r.pb, r.sb = m.hl, m.de, m.iy, m.sp
        op = lambda nom: self.c.mem[self.sym[nom] + 1]   # noqa: E731
        self.banque = self.c.ram_block
        r.ia, r.ib = op("M_FA1"), op("M_FB1")
        assert all(op("M_FA%d" % i) == r.ia and op("M_FB%d" % i) == r.ib and op("M_FO%d" % i) == op("M_FO1") for i in (2, 3, 4))
        r.image_a, r.image_b, r.forme = self._page(r.ia), self._page(r.ib), self._page(op("M_FO1"))
        r.x1, r.x2, r.iq, r.isor, r.n = op("M_FL1"), op("M_FL2"), op("M_FLQ"), op("M_SO"), op("M_N")
        r.f1 = self._page(r.x1, 5), self._page(r.x1 + 1, 5)
        r.f2 = self._page(r.x2, 5), self._page(r.x2 + 1, 5)
        r.q, r.niveaux, r.erreurs = self._page(r.iq), self._page(r.isor), self._page(r.isor + 1)
        r.bande = self.c.mem[self.sym["M_TYPE"]] == 0xDD
        r.sx, r.sy, r.err = v("m_sx", 2), v("m_sy", 2), v("m_err")
        r.etape, r.demi, r.moitie = v("etape"), v("demi"), self.c.mem[self.sym["M_MOITIE"] + 1] == 0xFB
        r.t1 = None
        r.e1, r.att, r.e2, r.lfo, r.puce = v("e1_et"), v("e1_att"), v("e2"), M.signe(v("lfo")), bytes(self.c.mem[self.sym["E_AY"] + i] for i in range(4))
        self.courant = r

    def _depart(self):
        self.courant.t1 = self.c.t            # une première onde se met à jouer

    def _apres(self):
        r, c = self.courant, self.c
        haut = 128 if r.moitie else 0
        obtenu = [c.mem[G.ONDE << 8 | haut | i & 127] for i in range(r.deb, 256)]
        r.t2, r.niv = c.t, obtenu
        self.ondes.append(r)
        if not self.controler:
            return
        attendu, sx, sy, err, r.deborde = M.onde(r)
        m = c.m
        if obtenu != attendu or (m.ix, m.iy, m.alt_af >> 8) != (sx, sy, err):
            self.erreurs.append("onde %d : %s" % (len(self.ondes), [k for k in range(len(obtenu)) if obtenu[k] != attendu[k]][:5]))
        if r.deborde:
            self.erreurs.append("onde %d : %d débordements" % (len(self.ondes), r.deborde))

    def recommencer(self):
        """Le moteur redémarre (après un enregistrement) : ce qui suit se contrôle depuis zéro."""
        for l in (self.points, self.puce, self.ondes, self.coups):
            l.clear()
        self.heure = None

    def jouer(self, fin):
        """Jusqu'à cet instant (µs)."""
        c, arrets, m = self.c, self.arrets, self.c.m
        pas = c.step
        while c.t < fin:
            f = arrets.get(m.pc)
            if f:
                f()
            pas()

    def abime(self):
        """Les banques 4 à 7 ne changent jamais.  -> ce que le programme y a écrit par erreur"""
        return ["banque %d, #%04X" % (b, a + i) for (b, a), data in self.zones.items() if b
                for vu in [self.c.bank_peek(b, a, len(data))] if vu != data for i in range(len(data)) if vu[i] != data[i]]

    def cadence(self):
        """Un coup du noyau toutes les 64 µs, quel que soit le genre du son ?  -> liste des écarts anormaux"""
        r = [t - 64 * n for n, t in enumerate(self.coups)]
        juste = min(r)
        return [(n, x - juste) for n, x in enumerate(r) if x - juste not in (0, T.RETARD_AY, T.RETARD_TOUCHES)]
