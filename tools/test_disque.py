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


LUS = ["SERUM.SCR"] + list(gd.BANQUES.values()) + ["NOEL.BIN", "SERUM.BIN"]


def charger(sans=(), memoire=128, nom="SERUM", pannes=None, suivre=None):
    """RUN"nom : le chargeur part ; rend le CPC quand il saute au programme (ou affiche une erreur).

    pannes : {fichier : [combien de fois, "ouvrir", "lire" ou "abîmer"]} ; suivre(c, fichier) à chaque lecture."""
    syms = cpcsim.read_symbols(os.path.join(gd.BUILD, "loader.sym"))
    c = cpcsim.CPC(amsdsk.read_file(gd.DSK, nom), syms, load=0xA400)
    c.use_disk(gd.DSK)
    for f in sans:
        del c.files[f]
    if memoire == 64:                                  # pas de banques : rien ne change
        c._ram_config = lambda cfg: None
    ouvrir, lire, pannes, c.lus = c.handlers["CAS_IN_OPEN"], c.handlers["CAS_IN_DIRECT"], dict(pannes or {}), []

    def en_panne(*quoi):
        p = pannes.get(c.lus[-1])
        if not p or p[1] not in quoi or p[0] <= 0:
            return False
        p[0] -= 1
        return True

    def ouvrir_():
        c.lus.append(c._name())
        ouvrir()
        if en_panne("ouvrir"):
            c.cas_in = None
            c._carry(False)

    def lire_():
        a, n = c.m.hl, len(c.cas_in)
        if suivre:
            suivre(c, c.lus[-1])
        lire()
        if en_panne("lire"):
            c._carry(False)
        elif en_panne("abîmer"):
            k = a + n * 5 // 7
            c.poke(k, [c.peek(k)[0] ^ 0x10])
    c.handlers.update(CAS_IN_OPEN=ouvrir_, CAS_IN_DIRECT=lire_)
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


def texte(c):
    return " ".join("".join(l).strip() for l in c.screen if "".join(l).strip())


def image(barre):
    """L'image de chargement et sa barre : barre = les traits, "." à lire, "o" en cours, "x" lu."""
    m = bytearray(gs.to_scr(gs.draw()))
    assert not any(any(m[a:a + 80]) != any(m[a:a + 1]) or len(set(m[a:a + 80])) > 1 for a in (0x3780, 0x3F80)), "l'image couvre la barre"
    for k, x in enumerate(barre):
        if x != ".":
            for a in (0x3781, 0x3F81):
                m[a + 13 * k:a + 13 * k + 12] = bytes([{"o": 0x0C, "x": 0x33}[x]]) * 12
    return bytes(m)


def fichiers():
    noms = amsdsk.list_files(gd.DSK)
    attendus = {"SERUM": 0xA400, "NOEL": 0xA400, "SERUM.SCR": 0x4000, "SERUM.BIN": PROG, **{n: gd.PAQUET for n in list(gd.BANQUES.values()) + ["NOEL.BIN"]}}
    assert set(noms) == set(attendus) | {"POLICE.TXT"}, noms
    for nom, adresse in attendus.items():
        tete = amsdsk.read_file(gd.DSK, nom, keep_header=True)[:128]
        assert tete[0x12] == 2 and tete[0x15] | tete[0x16] << 8 == adresse and tete[0x1A] | tete[0x1B] << 8 == adresse, nom
        assert nom not in LUS or gd.somme(amsdsk.read_file(gd.DSK, nom)) == 0, nom
    return "disquette : %d fichiers, en-têtes justes" % len(noms)


def lancement(nom):
    """Image, banques, programme ; puis tout est exactement là où le moteur l'attend."""
    vues = []

    def suivre(c, f):                                  # pendant chaque lecture : la barre
        if f != "SERUM.SCR":
            k = LUS.index(f) - 1
            vues.append(c.peek(0xC000, 0x4000) == image("x" * k + "o"))
    c, demo = charger(nom=nom, suivre=suivre), nom == "NOEL"
    assert c.m.pc == PROG and c.m.a == demo and not c.file_errors and c.lus == LUS, (c.file_errors, c.lus)
    assert vues == [True] * 6 and c.peek(0xC000, 0x4000) == image("xxxxxx"), ("image et barre", vues)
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
    """Ce qui ne peut pas marcher : le nom du fichier, un message, et rien ne démarre."""
    r = []
    for quoi, options in [("64 Ko", dict(memoire=64))] + [("sans " + f, dict(sans=[f])) for f in LUS] + [
                          ("ONDES2.BIN illisible", dict(pannes={"ONDES2.BIN": [99, "lire"]})), ("NOEL.BIN abîmé", dict(pannes={"NOEL.BIN": [99, "abîmer"]}))]:
        c = charger(**options)
        t = texte(c)
        assert c.m.pc != PROG and t and c.ram_block == 1 and c.mode == 1, (quoi, t)
        if "64" not in quoi:
            f = next(f for f in LUS if f in quoi)
            assert t.startswith(f) and c.lus.count(f) == 5 and c.lus[-1] == f and c.mem[0xBE78] == 0, (quoi, t, c.lus)
            t = t.replace(f, "(nom)")
        r.append(t)
    return "%d pannes sans remède : %s" % (len(r), ", ".join("« %s »" % t for t in dict.fromkeys(r)))


def reprises():
    """Une lecture ratée jusqu'à trois fois de suite, de trois façons : l'image reste, et tout finit en place."""
    m, banques, sym = gd.memoires()
    propre = charger()
    n = 0
    for quoi in ("ouvrir", "lire", "abîmer"):
        for fois in (1, 3, 4):
            c = charger(pannes={f: [fois, quoi] for f in (LUS if fois < 4 else ["COURBES.BIN"])})
            assert c.m.pc == PROG and len(c.lus) == len(LUS) + (fois * len(LUS) if fois < 4 else 4), (quoi, fois, c.lus)
            assert all(c.blocks[b] == d for b, d in banques.items()), (quoi, fois)
            for a, z in ((0x0200, 0x0200 + len(gd.amsdsk.read_file(gd.DSK, "NOEL.BIN"))), (PROG, PROG + len(gd.amsdsk.read_file(gd.DSK, "SERUM.BIN")))):
                assert c.peek(a, z - a) == propre.peek(a, z - a), (quoi, fois, hex(a))
            if fois < 4:
                assert not texte(c) and c.peek(0xC000, 0x4000) == image("xxxxxx"), (quoi, fois, texte(c))
            else:                                      # la cinquième fois, avec AMSDOS qui parle : le texte reste
                assert texte(c) == "COURBES.BIN" and c.mem[0xBE78] == 0xFF, (quoi, fois, texte(c))
            n += len(c.lus) - len(LUS)
    demarrer(c, sym["D_DEPART"])
    demarrer(c, sym["MOTEUR"])
    return "reprises : %d lectures ratées, puis réussies ; mémoire identique" % n


ESSAIS = [(fichiers, ()), (lancement, ("SERUM",)), (lancement, ("NOEL",)), (noel, ()), (erreurs, ()), (reprises, ())] + [(jeu, (k,)) for k in range(4)]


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
