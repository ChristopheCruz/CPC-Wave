"""test_serum.py : le vrai programme (build/serum.bin) dans le CPC simulé.

Pour chaque son, touches comprises :
  - chaque onde calculée est identique à celle du modèle (tools/modele.py) ;
  - chaque point joué est le bon, l'un après l'autre, cycles entiers ;
  - un point toutes les 64 µs, sans jamais en sauter ; 9 par ligne partent en
    retard, de 3 ou 15 µs (écritures dans la puce, clavier) ;
  - chaque ligne dure exactement R tranches, avec les écritures prévues ;
  - la partition boucle, une touche arrête le son et rend la main ;
  - le programme n'écrit que là où il doit.

    python tools/test_serum.py [sons...] [--lignes N] [--strobe] [--wav dossier]
--strobe : avec les impulsions sur STROBE et un Pro Micro simulé qui répond.
Il faut numpy et z80 (pip install z80), et build/ à jour (build.sh).
"""
import argparse
import os
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import cpcsim  # noqa: E402
import demos  # noqa: E402
import gen_donnees as gd  # noqa: E402
import gen_moteur as gm  # noqa: E402
import ondes  # noqa: E402
from modele import Modele  # noqa: E402

BUILD = os.path.join(ROOT, "build")
TOUCHES = {1: 64, 2: 65, 3: 57, 4: 56, 5: 49, 6: 48, " ": 47, "S": 60, "ESC": 66}
ECRAN = 0xC000


def lire(nom):
    with open(os.path.join(BUILD, nom), "rb") as f:
        return f.read()


def allumer():
    """Le CPC au moment où le chargeur lance le programme : fichiers en mémoire."""
    syms = cpcsim.read_symbols(os.path.join(BUILD, "serum.sym"))
    cpc = cpcsim.CPC(lire("serum.bin"), syms, load=syms["DEBUT"])
    cpc.bank_poke(4, 0x4000, lire("ondes1.bin"))
    cpc.bank_poke(6, 0x4000, lire("ondes2.bin"))
    cpc.strict = [(gm.PARTITION - 0xF00, gm.PARTITION)]     # le moteur : durées connues
    cpc.m.pc = syms["START"]
    return cpc


def frapper(cpc, touche, jusque, limite=3_000_000):
    """Enfonce une touche 60 ms, la relâche, et avance jusqu'à l'adresse voulue."""
    cpc.keys = {TOUCHES[touche]}
    fin, vu = cpc.t + 60_000, False
    for _ in range(limite):
        cpc.step()
        if cpc.stopped:
            return
        vu = vu or cpc.m.pc == cpc.addr(jusque)
        if cpc.t >= fin:
            cpc.keys = set()
            if vu or cpc.m.pc == cpc.addr(jusque):
                return
    raise RuntimeError("rien après la touche %s" % touche)


def pages_du_programme(cpc):
    """Ce que le programme ne doit jamais modifier."""
    a, b = cpc.addr("DEBUT"), cpc.addr("FIN")
    return [bytes(cpc.mem[a:cpc.addr("SON")]), bytes(cpc.mem[cpc.addr("CARRE_N") + 40:0x4000]),
            cpc.bank_peek(1, 0x4000, b - 0x4000) if cpc.ram_block != 1 else cpc.peek(0x4000, b - 0x4000),
            cpc.blocks[4], cpc.blocks[5], cpc.blocks[6]]


def essai_tables():
    """Les tables du filtre calculées par le Z80 sont celles du modèle."""
    cpc = allumer()
    cpc.run_until("ATTEND")
    f = b"".join(x for i in range(ondes.NF) for x in ondes.table_f(i))
    q = b"".join(ondes.table_q(i) for i in range(ondes.NQ))
    assert cpc.blocks[5] == f, "tables f"
    assert cpc.peek(gm.Q0 << 8, 4096) == q, "tables q"
    assert cpc.ay[7] == 0x3F and cpc.ay[8:11] == [0, 0, 0], "la puce doit être muette"
    return "tables du filtre : 20 480 octets identiques au modèle ; prêt en %.2f s" % (cpc.t / 1e6)


class Suivi:
    """Suit le moteur pendant qu'il joue."""

    def __init__(self, cpc, nom, bits=False):
        _, banque, forme, gain = demos.DEMOS[nom]
        self.cpc, self.P = cpc, demos.DEMOS[nom][0]()
        self.B = gd.lignes(nom, gm.fixes())
        self.modele = Modele(ondes.banques()[banque], forme, gain)
        self.ligne = -1                                # lignes commencées - 1
        self.cycles, self.prete, self.joue = {}, None, None
        self.pos = None
        self.t0, self.n, self.retards, self.debuts, self.autres = None, -1, {}, [], []
        self.faux = self.points = self.bits_lus = self.bits_faux = 0
        self.att = None
        cpc.on_ay = self.ecriture

    def ecriture(self, t, reg, val):
        m = self.cpc.m
        if m.h != gm.LIEN or reg != gm.MAIN_REG:
            self.autres.append((reg, val))
            return
        # un point : le n-ième, à 64 n µs du premier
        if self.t0 is None:
            self.t0 = t
        n, retard = divmod(t - self.t0, 64)
        assert n == self.n + 1 and retard in (0, gm.RETARD_AY, gm.RETARD_MAX), (n, self.n, retard)
        self.n = n
        self.retards[retard] = self.retards.get(retard, 0) + 1
        L = m.l
        if self.joue is None:                          # l'onde muette du départ
            if self.prete is None or not L & 128:      # (la 1re vraie onde est dans la moitié haute)
                assert val & 16 or val == 0, val
                self.pos = L
                return
        # quelle onde ?  Elle ne change qu'à la fin d'un cycle.
        if self.joue is None or (L ^ self.pos) & 128:
            assert self.joue is None or self.pos & 127 == 127, (self.pos, L)
            self.joue, neuf = self.prete, True
        else:
            neuf = L < self.pos
            if neuf:
                assert self.pos & 127 == 127, (self.pos, L)
            else:
                assert L - self.pos <= 1, (self.pos, L)
        onde = self.cycles[self.joue]
        i = (L & 127) - (128 - len(onde))
        if neuf:
            assert i == 0, i                           # depuis le début du cycle
        self.points += 1
        attendu = onde[i] - m.e
        if val != attendu & 255 or i < 0:
            self.faux += 1
        self.pos = L

    def debut_ligne(self):
        cpc, n = self.cpc, self.ligne
        if n >= 0:
            i = n % len(self.P)
            c = self.modele.cycle(self.P[i])           # l'onde que le Z80 vient de calculer
            haut = 128 if i % 2 == 0 else 0
            a = (gm.ONDE << 8) + haut + 128 - len(c)
            assert cpc.peek(a, len(c)) == bytes(c), "onde différente, ligne %d" % n
            self.cycles[n] = c
            self.cycles.pop(n - 3, None)
            self.prete = n
            b = self.B[i]
            attendu = [(b[2 + 2 * k], b[3 + 2 * k]) for k in range(7)]
            assert self.autres == attendu, (n, self.autres, attendu)
            deb, pas = b[18], b[31] | b[32] << 8       # le dessin : 40 points de cette onde
            niv = [c[((deb << 8 | 128) + k * pas >> 8) - deb] for k in range(40)]
            assert list(cpc.peek((gm.OSC << 8) + gm.COL0, 40)) == [2 * x for x in niv], "dessin"
            self.niveaux = niv
        self.autres = []
        self.debuts.append(cpc.t)
        self.ligne += 1


def dessin_attendu(niv):
    """Les 32 lignes de points de la zone de l'onde."""
    e = {}
    for k, n in enumerate(niv):
        for x in (k, k + 40):
            for y in (2 * (15 - gm.hauteur(n)), 2 * (15 - gm.hauteur(n)) + 1):
                e[ECRAN + (gm.ONDE_RANG + y // 8) * 80 + y % 8 * 0x800 + x] = 0xF0
    return e


def zone_onde(cpc):
    e = {}
    for r in range(gm.ONDE_RANG, gm.ONDE_RANG + 4):
        for y in range(8):
            a = ECRAN + r * 80 + y * 0x800
            e.update({a + x: v for x, v in enumerate(cpc.peek(a, 80)) if v})
    return e


def essai_son(arg):
    nom, n_lignes, wav, strobe = arg
    t0 = time.time()
    cpc = allumer()
    cpc.run_until("ATTEND")
    temoin = pages_du_programme(cpc)
    num = gd.SONS.index(nom) + 1
    if strobe:
        frapper(cpc, "S", "ATTEND")
        alea = [(i * 7919 >> 5 ^ i * 104729 >> 9) & 1 for i in range(4001)]
        cpc.pro_micro = lambda c: alea[c.tops % 4001]
    t_touche = cpc.t
    frapper(cpc, num, "MOTEUR")
    s = Suivi(cpc, nom)
    ligne, moitie = cpc.addr("M_LIGNE"), cpc.addr("M_MOITIE")
    debut_ecr = len(cpc.ay_writes)
    bits = bits_faux = 0
    t_son = cpc.t
    while s.ligne < n_lignes:
        cpc.step()
        pc = cpc.m.pc
        if pc == ligne:
            s.debut_ligne()
        elif pc == moitie and strobe:                  # un bit vient d'entrer dans D'
            m = cpc.m
            bits += 1
            bits_faux += (m.alt_de >> 8 & 1) != cpc.busy
    R = demos.R
    durees = {b - a for a, b in zip(s.debuts, s.debuts[1:])}
    assert durees == {R * 64}, durees
    lignes = s.n / demos.R                             # par ligne : 7 écritures, 2 lignes du clavier
    assert abs(s.retards[gm.RETARD_AY] / lignes - 7) < 0.6 and abs(s.retards[gm.RETARD_MAX] / lignes - 2) < 0.2, s.retards
    assert s.faux == 0, "%d points faux" % s.faux
    assert zone_onde(cpc) == dessin_attendu(s.niveaux), "écran : onde"
    # ESPACE : le moteur rend la main
    t_arret = cpc.t
    cpc.on_ay = None
    cpc.keys = {TOUCHES[" "]}
    cpc.run_until("ARRET")
    retard = (cpc.t - t_arret) / 1000
    cpc.keys = set()
    cpc.run_until("ATTEND")
    assert cpc.ay[7] == 0x3F and cpc.ay[8:11] == [0, 0, 0], cpc.ay
    assert pages_du_programme(cpc) == temoin, "mémoire modifiée"
    if wav:
        ecrire_wav(os.path.join(wav, nom + ".wav"), cpc.ay_writes[debut_ecr:], t_son, t_arret)
    return ("%-8s %d lignes : %d ondes identiques au modèle, %d points joués justes, 1 toutes les 64 µs, "
            "aucun sauté ; débordements %d ; arrêt en %.0f ms%s ; %.0f s de calcul"
            % (nom, s.ligne, s.ligne, s.points, s.modele.debord, retard,
               " ; STROBE : %d bits lus, %d faux" % (bits, bits_faux) if strobe else "", time.time() - t0))


def ecrire_wav(chemin, ecr, debut, fin):
    import wave
    import numpy as np
    import ay_render
    x = ay_render.render([(t - debut, r, v) for t, r, v in ecr if t < fin], fin - debut)
    x = np.clip((x - x.mean()) * 0.6, -1, 1)           # même gain pour tous les sons
    with wave.open(chemin, "wb") as w:
        w.setparams((1, 2, ay_render.RATE, 0, "NONE", ""))
        w.writeframes((x * 32767).astype("<i2").tobytes())


def essai_puce(arg):
    """« Aujourd'hui » : les écritures prévues, à la même cadence."""
    _, n_lignes, wav, _ = arg
    cpc = allumer()
    cpc.run_until("ATTEND")
    temoin = pages_du_programme(cpc)
    frapper(cpc, 1, "JOUE_PUCE")
    B, t = gd.lignes_puce(), []
    debut_ecr, t_son = len(cpc.ay_writes), cpc.t
    for n in range(n_lignes):
        cpc.run_until("JP_1")
        t.append(cpc.t)
        k = len(cpc.ay_writes)
        cpc.run_until("JP_5")
        ecr = [(r, v) for _, r, v in cpc.ay_writes[k:]]
        b = B[n % 256]
        assert ecr == [(b[2 + 2 * i], b[3 + 2 * i]) for i in range(10)], (n, ecr)
        assert zone_onde(cpc) == dessin_attendu([b[7]] * 20 + [0] * 20), "écran : carré"
    durees = {b - a for a, b in zip(t, t[1:])}
    t_arret = cpc.t
    cpc.keys = {TOUCHES[" "]}
    cpc.run_until("ARRET")
    cpc.keys = set()
    cpc.run_until("ATTEND")
    assert cpc.ay[7] == 0x3F and cpc.ay[8:11] == [0, 0, 0], cpc.ay
    assert pages_du_programme(cpc) == temoin, "mémoire modifiée"
    if wav:
        ecrire_wav(os.path.join(wav, "carre.wav"), cpc.ay_writes[debut_ecr:], t_son, t_arret)
    e = sorted(d - demos.R * 64 for d in durees)
    assert -16 <= e[0] and e[-1] <= 16, "durée des lignes : %s NOP d'écart avec le moteur" % e
    return "carre    %d lignes, écritures prévues, lignes à %+d..%+d µs de la cadence du moteur" % (n_lignes, e[0], e[-1])


def essai_touches():
    """Passer d'un son à l'autre, S en cours de jeu, une touche sans rôle, ESPACE."""
    cpc = allumer()
    cpc.run_until("ATTEND")
    temoin, vide = pages_du_programme(cpc), cpc.peek(ECRAN, 0x4000)

    def jouer(ms):
        fin = cpc.t + ms * 1000
        while cpc.t < fin:
            cpc.step()

    def depart(n):
        return "MOTEUR" if n > 1 else "JOUE_PUCE"
    for n in (2, 1, 6, 3, 5, 4, 4):
        frapper(cpc, n, depart(n))
        jouer(150)
        assert cpc.mem[cpc.addr("SON")] == n - 1 and cpc.ay[7] != 0x3F, n
    for k in (0xE6, 0xF6):                             # S : le même son repart
        frapper(cpc, "S", "MOTEUR")
        assert cpc.mem[cpc.addr("M_STROBE") + 1] == k and cpc.mem[cpc.addr("SON")] == 3
        jouer(100)
    TOUCHES["V"] = 55                                  # sans rôle : le même son repart
    frapper(cpc, "V", "MOTEUR")
    jouer(100)
    assert cpc.mem[cpc.addr("SON")] == 3 and cpc.ay[7] != 0x3F
    cpc.keys = {TOUCHES[" "]}
    cpc.run_until("ARRET")
    cpc.keys = set()
    cpc.run_until("ATTEND")
    assert cpc.ay[7] == 0x3F and cpc.ay[8:11] == [0, 0, 0]
    assert cpc.peek(ECRAN, 0x4000) == vide, "l'écran du menu n'est pas revenu à l'identique"
    assert pages_du_programme(cpc) == temoin, "mémoire modifiée"
    return "touches  sept changements de son, S deux fois, une touche sans rôle, ESPACE : écran et mémoire intacts"


def lancer(tache):
    f, arg = tache
    try:
        return True, f(*arg)
    except Exception as exc:                           # noqa: BLE001 (affiché plus bas)
        import traceback
        return False, "%s : %s\n%s" % (f.__name__, exc, traceback.format_exc(limit=-3))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sons", nargs="*", default=gd.SONS)
    ap.add_argument("--lignes", type=int, default=520)
    ap.add_argument("--strobe", action="store_true", help="avec les impulsions STROBE et un Pro Micro simulé")
    ap.add_argument("--wav", help="dossier où écrire le son")
    a = ap.parse_args()
    taches = [(essai_tables, ()), (essai_touches, ())]
    for n in a.sons:
        taches.append((essai_puce if n == "carre" else essai_son, ((n, a.lignes, a.wav, a.strobe),)))
    bon = True
    with Pool(min(len(taches), max(1, (os.cpu_count() or 2) - 2))) as p:
        for ok, texte in p.imap_unordered(lancer, taches):
            print("OK   " if ok else "FAUX ", texte, flush=True)
            bon = bon and ok
    print("TOUT EST BON" if bon else "ÉCHEC")
    return 0 if bon else 1


if __name__ == "__main__":
    sys.exit(main())
