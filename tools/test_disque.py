"""test_disque.py : la disquette, du RUN"SERUM (ou RUN"NOEL) aux premières notes, dans le CPC simulé.

    RASM=... python tools/test_disque.py        (après build.sh)
"""
import os
import random
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import amsdsk  # noqa: E402
import banc  # noqa: E402
import cpcsim  # noqa: E402
import dessin  # noqa: E402
import gen_disque as gd  # noqa: E402
import gen_screen as gs  # noqa: E402
import test_ecran  # noqa: E402
import test_moteur  # noqa: E402
import test_noel  # noqa: E402

MS, PROG = 1000, 0x4000


def charger(sans=(), memoire=128, nom="SERUM"):
    """RUN"nom : le chargeur part ; rend le CPC quand il saute au programme (ou affiche une erreur)."""
    syms = cpcsim.read_symbols(os.path.join(gd.BUILD, "loader.sym"))
    c = cpcsim.CPC(amsdsk.read_file(gd.DSK, nom), syms, load=0xA400)
    c.use_disk(gd.DSK)
    for f in sans:
        del c.files[f]
    if memoire == 64:                                  # pas de banques : rien ne change
        c._ram_config = lambda cfg: None
    c.m.sp, c.m.pc = 0xC000, 0xA400
    c.m.iff1 = c.m.iff2 = 1
    for _ in range(4_000_000):
        c.step()
        if c.m.pc in (PROG, syms["LD_TOUCHE"]):
            return c
    raise RuntimeError("le chargeur ne finit pas : PC = #%04X" % c.m.pc)


def demarrer(c, but):
    """Le programme met tout en place ; on l'arrête quand il arrive là."""
    c.firmware = False
    for _ in range(4_000_000):
        c.step()
        if c.m.pc == but:
            return
    raise RuntimeError("le programme ne démarre pas : PC = #%04X" % c.m.pc)


def fichiers():
    noms = amsdsk.list_files(gd.DSK)
    attendus = {"SERUM": 0xA400, "NOEL": 0xA400, "SERUM.SCR": 0x4000, "SERUM.BIN": PROG, **{n: gd.PAQUET for n in list(gd.BANQUES.values()) + ["NOEL.BIN"]}}
    assert set(noms) == set(attendus) | {"POLICE.TXT"}, noms
    for nom, adresse in attendus.items():
        tete = amsdsk.read_file(gd.DSK, nom, keep_header=True)[:128]
        assert tete[0x12] == 2 and tete[0x15] | tete[0x16] << 8 == adresse and tete[0x1A] | tete[0x1B] << 8 == adresse, nom
    return "disquette : %d fichiers, en-têtes justes" % len(noms)


def lancement(nom):
    """Image, banques, programme ; puis tout est exactement là où le moteur l'attend."""
    c, demo = charger(nom=nom), nom == "NOEL"
    assert c.m.pc == PROG and c.m.a == demo and not c.file_errors, c.file_errors
    assert c.peek(0xC000, 0x4000) == gs.to_scr(gs.draw()), "image"
    assert [c.inks[i][0] if isinstance(c.inks[i], tuple) else c.inks[i] for i in range(16)] == gs.INKS, c.inks
    m, banques, sym = gd.memoires()
    for b, d in banques.items():
        assert c.blocks[b] == d, "banque %d" % b
    assert c.ram_block == 1 and not c.m.iff1, "interruptions ouvertes, ou mauvaise banque"
    t = c.t
    c.gate_array.clear()
    demarrer(c, sym["D_DEPART"])
    assert c.m.a == demo
    for quoi, a, z in (("première partie", gd.BAS, gd.BAS_FIN), ("deuxième partie", gd.HAUT, sym["M_FIN_COURBES"]), ("démo", 0x4000, sym["M_NOEL_FIN"])):
        assert c.peek(a, z - a) == m[a:z], quoi
    demarrer(c, sym["MOTEUR"])
    ga = [v for _, v in c.gate_array]
    assert not c.m.iff1 and c.ram_block == 1
    duree = (c.t - t) / 1e6
    if demo:
        assert c.peek(0xC000, 0x4000) == test_noel.fond(), "scène"
        assert [c.ay[r] for r in (7, 8, 9, 10)] == [0x3A, 0, 0, 0] and [v for v in ga if v & 0xC0 == 0x80][-1] == 0x8C and c.crtc[6] == 1, (c.ay, c.crtc)
        return "RUN\"NOEL : tout est en place, la scène aussi, rideau fermé (%.1f s)" % duree
    assert c.peek(0xC000, 0x4000) == dessin.memoire(dessin.page()), "écran"
    assert all(c.ay[r] == v for r, v in banc.PUCE), c.ay
    assert [v for v in ga if v & 0xC0 == 0x80][-1] == 0x8D, "mode 1, ROM coupées"
    encres, choix = {}, 0
    for v in ga:
        if v & 0xC0 == 0:
            choix = 16 if v & 16 else v & 15
        elif v & 0xC0 == 0x40:
            encres[choix] = v
    assert {e: encres[e] for e in (0, 1, 2, 3, 16)} == {0: 0x44, 1: 0x4A, 2: 0x53, 3: 0x4B, 16: 0x44}, encres
    return "RUN\"SERUM : image et palette, quatre banques ; puis moteur, tables, écran et puce en place (%.1f s)" % duree


def jeu(graine):
    """Le programme lu sur la disquette joue : mêmes contrôles que dans test_moteur et test_ecran."""
    code = banc.assembler()
    c = charger()
    demarrer(c, code[1]["MOTEUR"])
    b, rng = banc.Banc(code, cpc=c), random.Random(graine)
    b.jouer(c.t + 50 * MS)
    test_ecran.tenir_tout(b)
    n = 0
    for _ in range(25):
        t = c.t
        if rng.random() < .4:
            b.pm.reglage(t, 2, rng.randrange(16))
        if rng.random() < .4:
            b.pm.reglage(t, rng.choice((0, 1)), rng.randrange(128))
        b.pm.note(t, rng.randrange(30, 100), rng.randrange(1, 128))
        test_ecran.attendre(b, rng.choice((40, 90, 160)))
        if rng.random() < .5:
            b.pm.relache(c.t)
            test_ecran.attendre(b, 60)
        n += test_ecran.comparer(b)
    test_moteur.verifier(b)
    return "jeu : %d ondes justes, %d écrans justes" % (len(b.ondes), n)


def noel():
    """La démo lue sur la disquette : le dernier air, avec tous les contrôles de test_noel."""
    code, k = banc.assembler(), len(test_noel.musique.AIRS) - 1
    c = charger(nom="NOEL")
    demarrer(c, code[1]["D_DEPART"])
    return "démo : " + test_noel.air(k, test_noel.BancNoel(k, code, cpc=c, images=True))


def erreurs():
    r = []
    for quoi, options in (("64 Ko", dict(memoire=64)), ("sans ondes", dict(sans=["ONDES2.BIN"])), ("sans démo", dict(sans=["NOEL.BIN"])),
                          ("sans programme", dict(sans=["SERUM.BIN"]))):
        c = charger(**options)
        texte = " ".join("".join(l).strip() for l in c.screen if "".join(l).strip())
        assert c.m.pc != PROG and texte and c.ram_block == 1, (quoi, texte)
        r.append("%s : « %s »" % (quoi, texte))
    assert charger(sans=["SERUM.SCR"]).m.pc == PROG
    return " ; ".join(r) + " ; sans image, le programme part quand même"


ESSAIS = [(fichiers, ()), (lancement, ("SERUM",)), (lancement, ("NOEL",)), (noel, ()), (erreurs, ())] + [(jeu, (k,)) for k in range(4)]


def lancer(n):
    f, a = ESSAIS[n]
    try:
        return True, f(*a)
    except Exception as e:                             # noqa: BLE001
        import traceback
        return False, f.__name__ + " : " + "".join(traceback.format_exception(e)[-3:]).strip()


if __name__ == "__main__":
    bons = 0
    test_noel.fond()                                   # (une fois pour toutes, avant de se partager le travail)
    with Pool(len(ESSAIS)) as p:
        for bon, texte in p.imap(lancer, range(len(ESSAIS))):
            bons += bon
            print("%-5s %s" % ("OK" if bon else "FAUTE", texte), flush=True)
    print("%d essais sur %d" % (bons, len(ESSAIS)))
    sys.exit(bons != len(ESSAIS))
