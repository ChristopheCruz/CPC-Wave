"""test_ensemble.py : toute la chaîne.  Des octets MIDI entrent dans le vrai programme du Pro
Micro (.hex, dans un ATmega32U4 simulé) ; il parle par BUSY et STROBE au vrai programme du CPC,
lu sur la disquette ; la puce sonore reçoit ses points.

    parties        un jeu au hasard, jusqu'à 400 notes par minute : accords, trilles, molettes,
                   pédale, programmes, horloge MIDI mêlée au reste
    plaqués        trois à huit touches enfoncées d'un coup : la dernière joue, et elle seule l'arrête
    débranché      le Pro Micro perd son alimentation en plein jeu, puis la retrouve
    sans clavier   il joue do mi sol tout seul : de quoi vérifier le montage

    AVR8JS=... RASM=... python tools/test_ensemble.py [nom d'un essai...]     (après build.sh)
"""
import os
import random
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import banc  # noqa: E402
import promicro as P  # noqa: E402
import test_disque  # noqa: E402
import test_ecran  # noqa: E402
import test_liaison  # noqa: E402
import test_moteur  # noqa: E402

MS = 1000


class Ensemble:
    def __init__(self, allume=0.0, controler=True):
        """allume : combien de temps le Pro Micro a tourné avant le programme du CPC (µs)"""
        code = banc.assembler()
        cpc = test_disque.charger()
        test_disque.demarrer(cpc, code[1]["MOTEUR"])
        self.b = b = banc.Banc(code, controler, cpc=cpc)
        b.pm = self.pm = P.ProMicro()
        self.t0 = cpc.t - allume                       # le temps du Pro Micro commence là
        c = b.c
        c.pro_micro = lambda z: self.pm.impulsion(z.t + 3 - self.t0)
        c.ligne_busy = lambda t: self.pm.busy(t + 2 - self.t0)
        self.departs = []                              # (instant, note, son)
        ancien = b._depart

        def depart():
            ancien()
            self.departs.append((c.t, b.v("v_note"), b.v("son")))
        b.arrets[b.sym["M_DEP1"]] = depart

    def midi(self, t, octets):
        return self.pm.midi(t - self.t0, octets) + self.t0

    def relie(self, limite=700 * MS):
        t = self.b.c.t
        while not self.b.v("lien_ok"):
            self.b.jouer(self.b.c.t + 500)
            assert self.b.c.t < t + limite, "pas reconnu"
        return (self.b.c.t - t) / MS


def partie(graine, vite, duree=3e6):
    rng = random.Random(graine)
    e = Ensemble(allume=rng.uniform(20, 900) * MS)
    b, voix = e.b, test_liaison.Voix()
    lien = e.relie()
    t = e.midi(b.c.t + 1 * MS, (0x90, 60, 100))        # (que chaque cadre de l'écran soit tracé en entier)
    b.jouer(t + 900 * MS)
    b.jouer(e.midi(b.c.t + 1 * MS, (0x80, 60, 0)) + 100 * MS)
    e.departs.clear()
    base = b.c.t + 10 * MS
    J = [(base + a, base + z, m, o) for a, z, m, o in test_liaison.jeu(rng, duree, vite)]
    for a, _, _, o in J:
        e.midi(a, o)
    b.jouer(J[-1][1] + 400 * MS)
    demandes = []                                      # (instant où la note est connue, note)
    for _, z, m, _ in J:
        if voix.message(*(list(m) + [0])[:3]) == "note":
            demandes.append((z, m[1]))
    # chaque départ est la note la plus récente ; une note sans départ a été dépassée aussitôt
    retards, k, avant = [], 0, None
    for t, n, son in e.departs:
        ici = [j for j in range(k, len(demandes)) if demandes[j][0] < t - 5 * MS and demandes[j][1] == n]
        if ici:
            for j in range(k, ici[-1]):
                assert demandes[j + 1][0] - demandes[j][0] < 32 * MS, ("note oubliée", demandes[j])
            retards.append((t - demandes[ici[-1]][0]) / MS)
            k = ici[-1] + 1
        else:                                          # (un changement de son relance la note tenue)
            assert son != avant, ("note inventée", t - base, n)
        avant = son
    assert k == len(demandes), ("la dernière note n'est pas partie", k, len(demandes))
    # au bout du compte : même note, même touche, mêmes réglages
    assert bool(b.v("porte")) == bool(voix.porte) and b.v("note") == voix.note, (b.v("porte"), voix.porte, b.v("note"), voix.note)
    for r, v in voix.reglages.items():
        assert b.c.mem[b.sym["CTL"] + r] == v, ("réglage", r)
    if 2 in voix.reglages:
        assert b.v("son") == voix.reglages[2] & 127
    test_moteur.verifier(b)
    test_ecran.comparer(b)
    retards.sort()
    return ("%3d notes (une toutes les %5.1f ms), %3d parties, les autres dépassées aussitôt ; de la touche au son %.1f ms, 9 fois sur 10 "
            "sous %.1f, au pire %.1f ; reconnu en %.0f ms" % (len(demandes), vite / 1000 + .5, len(retards), retards[len(retards) // 2] + .96,
                                                             retards[len(retards) * 9 // 10] + .96, retards[-1] + .96, lien))


def plaques(graine, fois=40):
    """Jusqu'à huit notes pendant un seul échange : le compteur de la liaison (deux bits) a fait le tour."""
    rng = random.Random(graine)
    e = Ensemble()
    b = e.b
    e.relie()
    for k in range(fois):
        notes = rng.sample(range(36, 97), rng.randrange(3, 9))
        octets = [0x90] + [x for n in notes for x in (n, 100)]            # (statut implicite : deux octets par note)
        t = e.midi(b.c.t + rng.uniform(1, 9) * MS, octets)
        b.jouer(t + 45 * MS)
        assert b.v("porte") and b.v("v_note") == notes[-1] == e.departs[-1][1], (k, notes, b.v("v_note"), e.departs[-1])
        for n in notes[:-1]:
            t = e.midi(b.c.t, (0x80, n, 0))
            b.jouer(t)
        assert b.v("porte"), (k, "arrêtée par une autre touche")
        t = e.midi(b.c.t + 1 * MS, (0x80, notes[-1], 0))
        b.jouer(t + 40 * MS)
        assert not b.v("porte"), (k, "pas relâchée")
    test_moteur.verifier(b)
    return "%d accords de trois à huit touches : la dernière enfoncée joue, elle seule arrête le son" % fois


def debranche():
    e = Ensemble()
    b = e.b
    e.relie()
    t = e.midi(b.c.t + 1 * MS, (0x90, 48, 100))
    b.jouer(t + 300 * MS)
    assert e.departs[-1][1] == 48
    e.pm.rebrancher()                                  # il redémarre : il a tout oublié, et parle comme à MIDITEST
    t = b.c.t
    b.jouer(t + 900 * MS)
    assert not b.v("porte"), "la note d'avant reste tenue"
    r = []
    for note in (55, 60, 64):
        t = e.midi(b.c.t + 1 * MS, (0x90, note, 90))
        b.jouer(t + 60 * MS)
        r.append(e.departs[-1][1])
        t = e.midi(b.c.t + 1 * MS, (0x80, note, 0))
        b.jouer(t + 60 * MS)
        assert not b.v("porte")
    assert r == [55, 60, 64] and b.v("lien_ok"), r
    test_moteur.verifier(b)
    return "Pro Micro coupé en plein jeu puis rallumé : reconnu, les notes suivantes passent"


def sans_clavier():
    e = Ensemble()
    e.b.jouer(e.b.c.t + 2200 * MS)
    assert [n for _, n, _ in e.departs] == [60, 64, 67], e.departs
    test_moteur.verifier(e.b)
    return "do mi sol tout seul"


ESSAIS = dict([("partie %d" % g, lambda g=g, v=v: partie(g, v)) for g, v in enumerate((8000, 8000, 8000, 2000, 2000, 30000, 30000, 80000, 80000, 15000))]
              + [("plaqués %d" % g, lambda g=g: plaques(g)) for g in range(2)] + [("débranché", debranche), ("sans clavier", sans_clavier)])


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
