"""test_disque.py : la disquette, du RUN"WAVE aux premières notes, dans le CPC simulé ; puis l'enregistrement des sons.

    LANGUE=fr RASM=... python tools/test_disque.py [nom d'un essai...]       (après build.sh)
"""
import os
import random
import shutil
import subprocess
import sys
import tempfile
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import amsdsk  # noqa: E402
import banc  # noqa: E402
import cpcsim  # noqa: E402
import gen_disque as gd  # noqa: E402
import gen_donnees  # noqa: E402
import gen_fenetre as F  # noqa: E402
import gen_screen as gs  # noqa: E402
import lecteur  # noqa: E402
import panneau as P  # noqa: E402
import sons as S  # noqa: E402
import test_accords  # noqa: E402
import test_ecran  # noqa: E402
import test_moteur  # noqa: E402
import textes as X  # noqa: E402

MS, PROG = 1000, gd.PAQUET
TOUS = gd.LUS[:-1] + [gd.MOI, gd.LUS[-1]]              # l'ordre de lecture


def rom():
    """La ROM basse d'un CPC : ici, seulement les lettres dont l'écran a besoin."""
    m = bytearray(0x4000)
    for lettre, d in X.DESSIN.items():
        a = 0x3800 + 8 * (X.ROM.get(lettre) or ord(lettre))
        m[a:a + 8] = d
    return bytes(m)


def charger(sans=(), memoire=128, nom=gd.CHARGEUR, pannes=None, suivre=None, dsk=None, clavier=None):
    """RUN"nom : le chargeur part ; rend le CPC quand il saute au programme (ou affiche une erreur).

    pannes : {fichier : [combien de fois, "ouvrir", "lire" ou "abîmer"]} ; suivre(c, fichier) à chaque lecture."""
    syms = cpcsim.read_symbols(os.path.join(gd.BUILD, "loader.sym"))
    dsk = dsk or gd.DSK
    c = cpcsim.CPC(amsdsk.read_file(dsk, nom), syms, load=gd.DEBUT)
    c.use_disk(dsk)
    c.rom_basse = rom()
    c.clavier = clavier or c.clavier
    for f in sans:
        del c.files[f]
    if memoire == 64:                                  # pas de banques : rien ne change
        c._ram_config = lambda cfg: None
    ouvrir, lire, pannes, c.lus = c.handlers["CAS_IN_OPEN"], c.handlers["CAS_IN_DIRECT"], {k: list(v) for k, v in (pannes or {}).items()}, []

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
            c.m.a = 0x48                               # (une erreur du contrôleur)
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
    c.poke(0xBE7D, [0x00, 0xA7])                       # AMSDOS : ses variables, et d'abord le lecteur courant
    c.m.sp, c.m.pc = 0xC000, gd.DEBUT
    c.m.iff1 = c.m.iff2 = 1
    for _ in range(4_000_000):
        c.step()
        if c.m.pc in (PROG, syms["LD_TOUCHE"]):
            return c
    raise RuntimeError("le chargeur ne finit pas : PC = #%04X" % c.m.pc)


def demarrer(c, but):
    """Le programme demande ses lettres au CPC, met tout en place ; on l'arrête quand il arrive là."""
    for _ in range(4_000_000):
        c.step()
        c.firmware = c.firmware and c.m.iff1
        if c.m.pc == but:
            return
    raise RuntimeError("le programme ne démarre pas : PC = #%04X" % c.m.pc)


def pret(dsk=None, **options):
    """Le synthé qui vient de démarrer, sur un banc d'essai."""
    code = banc.assembler()
    c = charger(dsk=dsk, **options)
    demarrer(c, code[1]["MOTEUR"])
    b = banc.Banc(code, cpc=c)
    test_ecran.Curieux(b)
    return b


def texte(c):
    return " ".join("".join(l).strip() for l in c.screen if "".join(l).strip())


def image(barre):
    """L'image de chargement et sa barre : barre = les traits, "." à lire, "o" en cours, "x" lu."""
    m = bytearray(gs.to_scr(gs.draw()))
    assert not any(any(m[a:a + 80]) != any(m[a:a + 1]) or len(set(m[a:a + 80])) > 1 for a in (0x3780, 0x3F80)), "l'image couvre la barre"
    for k, x in enumerate(barre):
        if x != ".":
            for a in (0x3781, 0x3F81):
                m[a + 11 * k:a + 11 * k + 10] = bytes([{"o": 0x0C, "x": 0x33}[x]]) * 10
    return visible(m)


def visible(m):
    return b"".join(bytes(m[a:a + 2000]) for a in range(0, 0x4000, 0x800))      # (au bout de chaque bloc, rien ne se voit)


def vue(c):
    return visible(c.peek(0xC000, 0x4000))


PLEINE = "x" * (len(gd.LUS) - 1)


def fichiers():
    noms = amsdsk.list_files(gd.DSK)
    attendus = {gd.CHARGEUR: gd.DEBUT, gd.IMAGE: 0x4000, gd.ECRAN: gd.ECRAN_LZ,
                **{n: gd.PAQUET for n in [*gd.BANQUES.values(), gd.FENETRE, gd.PROGRAMME, gd.MOI]}}
    assert set(noms) == set(attendus) | {"FONT.TXT"}, noms
    for nom, adresse in attendus.items():
        tete = amsdsk.read_file(gd.DSK, nom, keep_header=True)[:128]
        assert tete[0x12] == 2 and tete[0x15] | tete[0x16] << 8 == adresse and tete[0x1A] | tete[0x1B] << 8 == adresse, nom
        assert nom not in TOUS or S.somme(amsdsk.read_file(gd.DSK, nom)) == 0, nom
    moi = amsdsk.read_file(gd.DSK, gd.MOI)
    assert len(moi) == 1024 and moi == gen_donnees.sons(gen_donnees.toute())[-1024:]
    return "disquette (%s) : %d fichiers, en-têtes justes" % (X.LANGUE, len(noms))


def touches_attendues(clavier):
    """La table des lettres : ce que chaque touche écrit, si le synthé sait l'écrire."""
    fixes = {8 * l + b: X.CODE[k] for k, (l, b) in [*F.CHIFFRES.items(), *F.PAVE]}
    return bytes(fixes.get(k, X.CODE.get(x.upper(), 0) if "a" <= x <= "z" or x in "+-*.,!'/:#" else 0) for k, x in enumerate(clavier))


def lancement():
    """Image, banques, sons, programme ; puis tout est exactement là où le moteur l'attend."""
    vues = []

    def suivre(c, f):                                  # pendant chaque lecture : la barre
        if f not in (gd.IMAGE, gd.MOI):
            k = gd.LUS.index(f) - 1
            vues.append(vue(c) == image("x" * k + "o"))
    c = charger(suivre=suivre)
    assert c.m.pc == PROG and not c.file_errors and c.lus == TOUS, (c.file_errors, c.lus)
    assert vues == [True] * (len(gd.LUS) - 1) and vue(c) == image(PLEINE), ("image et barre", vues)
    assert [c.inks[i][0] if isinstance(c.inks[i], tuple) else c.inks[i] for i in range(16)] == gs.INKS, c.inks
    m, banques, sym = gd.memoires()
    for b, d in banques.items():
        assert c.blocks[b] == d, "banque %d" % b
    assert c.ram_block == 1 and c.peek(0x4000, 0x4000) == m[0x4000:0x8000], "la mémoire normale derrière la fenêtre"
    t = c.t
    c.gate_array.clear()
    demarrer(c, sym["MOTEUR"])
    m = bytearray(m)
    m[F.FRAPPE:F.FRAPPE + 80] = touches_attendues(cpcsim.QWERTY)
    for a, d in F.police().items():                    # les lettres, copiées de la ROM
        assert not any(m[a:a + 16])
        m[a:a + 16] = d
    for quoi, a, z in (("première partie", gd.BAS, gd.BAS_FIN), ("fenêtre", 0x4000, 0x8000), ("deuxième partie", gd.HAUT, sym["M_FIN_COURBES"]), ("écran", 0xC000, 0x10000)):
        assert c.peek(a, z - a) == m[a:z], (quoi, [hex(a + i) for i in range(z - a) if c.mem[a + i] != m[a + i]][:9])
    ga = [v for _, v in c.gate_array]
    assert not c.m.iff1 and c.ram_block == 1 and c.m.sp == 0xC000
    duree = (c.t - t) / 1e6
    assert all(c.ay[r] == v for r, v in banc.PUCE), c.ay
    assert [v for v in ga if v & 0xC0 == 0x80][-1] == 0x8D, "mode 1, ROM coupées"
    encres, choix = {}, 0
    for v in ga:
        if v & 0xC0 == 0:
            choix = 16 if v & 16 else v & 15
        elif v & 0xC0 == 0x40:
            encres[choix] = v
    assert {e: encres[e] for e in (0, 1, 2, 3, 16)} == {0: 0x44, 1: 0x4D, 2: 0x53, 3: 0x43, 16: 0x44}, encres
    return "RUN\"%s : image et palette, quatre banques, sons ; puis moteur, tables, écran et puce en place (%.1f s)" % (gd.CHARGEUR, duree)


def claviers():
    """Les lettres du clavier du CPC, français ou anglais ; le lecteur courant."""
    r = []
    for nom, clavier, lecteur_ in (("anglais", cpcsim.QWERTY, 0), ("français", cpcsim.AZERTY, 1)):
        c = charger(clavier=clavier)
        sym = banc.assembler()[1]
        c.poke(0xA700, [lecteur_])
        demarrer(c, sym["MOTEUR"])
        assert c.peek(F.FRAPPE, 80) == touches_attendues(clavier), nom
        assert [c.mem[sym[k] + 1] for k in ("DQ_CMD", "DQ_VA", "DQ_RETOUR")] == [lecteur_] * 3
        rangee = "".join(X.LETTRES[c.mem[F.FRAPPE + 8 * l + b]] for l, b in ((8, 3), (7, 3), (7, 2), (6, 2), (6, 3), (5, 3)))
        r.append("%s %s" % (nom, rangee))
    assert [x.split()[1] for x in r] == ["QWERTY", "AZERTY"], r
    return "claviers : " + ", ".join(r)


def jeu(graine):
    """Le programme lu sur la disquette joue : mêmes contrôles que dans test_moteur et test_ecran."""
    b, rng = pret(), random.Random(graine)
    c = b.c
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


def erreurs():
    """Ce qui ne peut pas marcher : le nom du fichier, un message, et rien ne démarre."""
    r = []
    for quoi, options in [("64 Ko", dict(memoire=64))] + [("sans " + f, dict(sans=[f])) for f in gd.LUS] + [
                          (f + " " + p, dict(pannes={f: [99, p]})) for f, p in (("WAVES2.BIN", "lire"), (gd.PROGRAMME, "abîmer"), (gd.MOI, "abîmer"), (gd.MOI, "lire"))]:
        c = charger(**options)
        t = texte(c)
        assert c.m.pc != PROG and t and c.ram_block == 1 and c.mode == 1, (quoi, t)
        if "64" not in quoi:
            f = next(f for f in TOUS if f in quoi)
            assert t.startswith(f) and c.lus.count(f) == 5 + (f == gd.MOI) and c.lus[-1] == f and c.mem[0xBE78] == 0, (quoi, t, c.lus)
            t = t.replace(f + " not found", f).replace(f, "(nom)")
        r.append(t)
    return "%d pannes sans remède : %s" % (len(r), ", ".join("« %s »" % t for t in dict.fromkeys(r)))


def reprises():
    """Une lecture ratée jusqu'à trois fois de suite, de trois façons : l'image reste, et tout finit en place."""
    m, banques, sym = gd.memoires()
    propre = charger()
    n = 0
    for quoi in ("ouvrir", "lire", "abîmer"):
        for fois in (1, 3, 4):
            c = charger(pannes={f: [fois, quoi] for f in (TOUS if fois < 4 else ["CURVES.BIN"])})
            assert c.m.pc == PROG and len(c.lus) == len(TOUS) + (fois * len(TOUS) if fois < 4 else 4), (quoi, fois, c.lus)
            assert all(c.blocks[b] == d for b, d in banques.items()) and c.peek(0x4000, 0x4000) == m[0x4000:0x8000], (quoi, fois)
            n_prog = len(amsdsk.read_file(gd.DSK, gd.PROGRAMME))
            assert c.peek(PROG, n_prog) == propre.peek(PROG, n_prog), (quoi, fois)
            if fois < 4:
                assert not texte(c) and vue(c) == image(PLEINE), (quoi, fois, texte(c))
            else:                                      # la cinquième fois, avec AMSDOS qui parle : le texte reste
                assert texte(c) == "CURVES.BIN" and c.mem[0xBE78] == 0xFF, (quoi, fois, texte(c))
            n += len(c.lus) - len(TOUS)
    demarrer(c, sym["MOTEUR"])
    return "reprises : %d lectures ratées, puis réussies ; mémoire identique" % n


# --- l'enregistrement ----------------------------------------------------------------------------------
def une_copie(dossier):
    return shutil.copy(gd.DSK, os.path.join(dossier, "essai.dsk"))


def mettre(b, dsk, **options):
    """La disquette dans le lecteur."""
    with open(dsk, "rb") as f:
        b.c.fdc = lecteur.Lecteur(amsdsk.Disk(f.read()), **options)
    return b.c.fdc


def regler(b, son, place, q):
    """Choisir un son, en changer un réglage, aller sur cette place dans la page DISQUE."""
    E, poly = test_ecran, son // 16 == 6
    b.pm.reglage(b.c.t, 2, son)
    E.attendre(b, 60)
    E.frapper(b, "RETURN")
    assert b.v("mode") == P.REGLER and b.v("son") == son, (b.v("mode"), b.v("son"))
    b.c.poke(b.sym["S_VAMP" if poly else "S_Q"], [q])
    E.frapper(b, "F6")
    while b.v("place") != place:
        E.frapper(b, "BAS" if (place - b.v("place")) % 16 <= 8 else "HAUT")
    assert b.v("mode") == P.DISQUE and b.v("son") == son and not b.v("enreg")


def enregistrer(b, limite=20_000):
    """RETURN, puis attendre ; -> (le message, la durée du silence en ms)"""
    c, t = b.c, b.c.t
    c.keys = {8 * 2 + 2}
    while not b.v("enreg"):
        b.jouer(c.t + 500)
        assert c.t < t + 500 * MS, "RETURN : rien"
    c.keys = set()
    while c.m.pc != b.sym["M_DISQUE"]:
        b.jouer(c.t + 1)
        assert c.t < t + 2000 * MS, "le message d'abord, puis l'enregistrement"
    while c.m.pc != b.sym["MOTEUR"]:
        c.step()
        assert c.t < t + limite * MS, ("l'enregistrement ne finit pas, PC = #%04X" % c.m.pc, c.fdc.journal[-3:])
    fin = c.t
    coupe = (fin - b.coups[-1]) / MS
    assert [c.ay[r] for r in (8, 9, 10)] == [0, 0, 0] and not b.v("enreg"), "la puce ne se tait pas"
    b.recommencer()
    while not b.v("lien_ok") and c.t < fin + 900 * MS:   # (le Pro Micro a cru le CPC parti : il se fait connaître à nouveau)
        b.jouer(c.t + 5 * MS)
    b.jouer(c.t + 30 * MS)
    return X.MESSAGES[b.v("message")], coupe


AUTREFOIS = " 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz+-*.,!>'/:↑↓←→" + dict(fr="éèêâàçôû", en="", es="áéíóúñÁÓ")[X.LANGUE]


def vieillir(moi, rng):
    """USER.BNK comme la V4 et la V5 l'écrivaient, avec des minuscules et des accents ; et le même tel que le démarrage le remet en capitales."""
    vieux, neuf, noms = bytearray(moi[:-1]), bytearray(moi[:-1]), []
    for i in range(16):
        nom = "".join(rng.choice([x for x in AUTREFOIS if x not in "↑↓←→"]) for _ in range(rng.randrange(1, S.LG_NOM + 1))).ljust(S.LG_NOM)
        a = 64 * i + S.LG
        vieux[a:a + S.LG_NOM] = bytes(AUTREFOIS.index(x) for x in nom)
        neuf[a:a + S.LG_NOM] = X.coder(X.capitales(nom), S.LG_NOM)
        noms.append(nom)
    return S.signer(bytes(vieux)), S.signer(bytes(neuf)), noms


def anciens():
    """Une disquette de la V5, avec des noms en minuscules : le synthé les montre en capitales, et les sons ne changent pas."""
    rng = random.Random(5)
    with tempfile.TemporaryDirectory() as d:
        dsk = une_copie(d)
        vieux, neuf, noms = vieillir(amsdsk.read_file(dsk, gd.MOI), rng)
        amsdsk.remove_file(dsk, gd.MOI)
        amsdsk.add_file(dsk, gd.MOI, vieux, load=gd.PAQUET, exec_addr=gd.PAQUET)
        b = pret(dsk)
        lu = b.lire(gd.PERSO, 1024)
        assert lu[:-1] == neuf[:-1], [(i, x, y) for i, (x, y) in enumerate(zip(lu, neuf)) if x != y][:6]
        b.jouer(b.c.t + 50 * MS)
        b.pm.reglage(b.c.t, 2, 112)
        test_ecran.attendre(b, 200)
        test_ecran.tenir_tout(b)
        assert [X.decoder(lu[64 * i + S.LG:64 * i + S.LG + S.LG_NOM]) for i in range(16)] == [X.capitales(n) for n in noms]
        test_moteur.verifier(b)
    return "anciens noms : « %s » devient « %s »" % (noms[0].strip(), X.capitales(noms[0]).strip())


def attendu(avant, place, bloc, nom):
    """USER.BNK, avec ce son à cette place."""
    d = bytearray(avant)
    d[64 * place:64 * place + S.LG + S.LG_NOM] = bloc + nom
    return S.signer(bytes(d[:-1]))


def sauver(graine):
    """Régler, enregistrer, éteindre, rallumer : le son est là ; le reste de la disquette n'a pas changé."""
    rng = random.Random(graine)
    with tempfile.TemporaryDirectory() as d:
        dsk = une_copie(d)
        if graine % 2:                                 # le fichier ailleurs : d'autres blocs, une autre place au catalogue
            moi = amsdsk.read_file(dsk, gd.MOI)
            amsdsk.remove_file(dsk, gd.MOI)
            for i in range(rng.randrange(8, 45)):
                amsdsk.add_file(dsk, "F%d.BIN" % i, bytes(rng.randrange(1, 900)))
            for i in range(0, 8, 3):
                amsdsk.remove_file(dsk, "F%d.BIN" % i)
            vieux, neuf, _ = vieillir(moi, rng)        # (et des noms d'autrefois)
            amsdsk.add_file(dsk, gd.MOI, vieux, load=gd.PAQUET, exec_addr=gd.PAQUET)
        b, r = pret(dsk), []
        c, suivi = b.c, test_accords.Suivi(b)
        b.jouer(c.t + 50 * MS)
        test_ecran.tenir_tout(b)
        f = mettre(b, dsk, rates={(p, s): rng.randrange(4) for p in range(40) for s in range(0xC1, 0xCA)} if graine > 1 else None)
        moi = neuf if graine % 2 else amsdsk.read_file(dsk, gd.MOI)
        for essai in range(2):
            poly = essai == graine // 2                # un son riche, et un son à accords
            son, place, q = 96 + rng.randrange(16) if poly else rng.randrange(96), rng.randrange(16), rng.randrange(15)
            regler(b, son, place, q)
            bloc = b.lire(b.sym["S_" + S.CHAMPS[0].upper()], S.LG)
            nom = b.lire(b.sym["S_NOM"], S.LG_NOM)
            if essai:                                  # une note tenue : elle s'arrête, sans dégât
                b.pm.note(c.t, 40, 100)
                b.jouer(c.t + 100 * MS)
            avant = bytes(f.disque.raw)
            m, coupe = enregistrer(b)
            assert m == X.MESSAGES[X.BON_MSG] and not f.fautes, (m, f.fautes[:4], f.journal[-6:])
            moi = attendu(moi, place, bloc, nom)
            image_ = os.path.join(d, "lu.dsk")
            with open(image_, "wb") as h:
                h.write(f.disque.raw)
            assert amsdsk.read_file(image_, gd.MOI) == moi == b.lire(gd.PERSO, 1024), "USER.BNK"
            ecrits = {j[2:] for j in f.journal if j[1] == "écrit"}
            ici = {k for (p, s), a in f.disque.sect_off.items() if (p, s) in ecrits for k in range(a, a + 512)}
            assert all(k in ici for k in range(len(avant)) if avant[k] != f.disque.raw[k]) and len(ecrits) == 3, ecrits
            f.journal.clear()
            vu = [b.v(k) for k in ("son", "modif", "porte", "lien_ok")]
            assert vu == [112 + place, 0, 0, 1], (vu, son, place)
            test_ecran.calme(b)
            assert bool(b.v("poly")) == poly == b.pm.accords
            for n in (57, 60) if poly else (57,):      # et le synthé joue
                b.pm.note(c.t, n, 100)
            b.jouer(c.t + 200 * MS)
            assert sorted(v["note"] for v in b.suivi_voix() if v["et"] in (1, 2)) == [57, 60] if poly else b.v("porte") and len(b.ondes) > 5
            for n in (57, 60) if poly else (None,):
                b.pm.relache(c.t, n)
            b.jouer(c.t + 100 * MS)
            test_ecran.frapper(b, "ESC")
            test_ecran.calme(b)
            test_moteur.verifier(b)
            assert not suivi.fautes, suivi.fautes[:3]
            r.append(coupe)
        b = pret(image_)                               # le CPC redémarre avec cette disquette
        assert b.lire(gd.PERSO, 1024) == moi
        b.jouer(b.c.t + 50 * MS)
        test_ecran.tenir_tout(b)
        b.pm.reglage(b.c.t, 2, 112 + place)
        test_ecran.attendre(b, 60)
        assert b.lire(b.sym["S_" + S.CHAMPS[0].upper()], S.LG) == bloc and bool(b.v("poly")) == poly
        test_ecran.calme(b, 3000)
        test_moteur.verifier(b)
    return "enregistré, relu, rejoué après redémarrage%s%s ; silence %s" % (
        ", fichier ailleurs" * (graine % 2), ", lectures ratées" * (graine > 1), " et ".join("%.1f s" % (x / 1000) for x in r))


def refus():
    """Ce qui empêche d'enregistrer : le message, le synthé continue, et rien n'est abîmé."""
    r = []
    with tempfile.TemporaryDirectory() as d:
        for quoi, veut, options in (("pas de disquette", X.ABSENT_MSG, dict(present=False)), ("rien ne tourne", None, dict(tourne=False)),
                                    ("protégée", X.PROTEGE_MSG, dict(protege=True)), ("sans USER.BNK", X.FICHIER_MSG, {}),
                                    ("catalogue illisible", X.ERREUR_MSG, dict(rates={(0, 0xC2): 99, (0, 0xC1): 99})), ("autre format", X.ERREUR_MSG, {})):
            dsk = une_copie(d)
            if "sans" in quoi:
                amsdsk.remove_file(dsk, gd.MOI)
            b = pret()
            b.jouer(b.c.t + 50 * MS)
            test_ecran.tenir_tout(b)
            f = mettre(b, dsk, **options)
            if "format" in quoi:                       # (format VENDOR : secteurs #41 à #49)
                f.disque.sect_off = {(p, s - 0x80): a for (p, s), a in f.disque.sect_off.items()}
            avant = bytes(f.disque.raw)
            regler(b, 3, 5, 7)
            m, coupe = enregistrer(b, 60_000)
            assert veut is None and m in X.MESSAGES[3:] or m == X.MESSAGES[veut or 0], (quoi, m, f.journal[-5:])
            assert bytes(f.disque.raw) == avant and not f.fautes, (quoi, f.fautes[:3])
            assert f.moteur is None, "le moteur du lecteur tourne encore"
            test_ecran.calme(b)
            b.pm.note(b.c.t, 57, 100)
            b.jouer(b.c.t + 200 * MS)
            assert b.v("porte") and b.v("lien_ok"), quoi
            test_moteur.verifier(b)
            r.append("%s « %s » (%.1f s)" % (quoi, m, coupe / 1000))
    return "refus : " + ", ".join(r)


def langues():
    """Un seul moteur pour les trois disquettes : le fichier qui les fabrique est bien celui de cette langue."""
    code = "import sys, gen_moteur as G; G.SORTIE = sys.argv[1]; G.ecrire()"
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, "moteur.asm")
        r = subprocess.run([sys.executable, "-c", code, f], cwd=HERE, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr[-2000:]
        with open(f, "rb") as h, open(banc.G.SORTIE, "rb") as h2:
            assert h.read() == h2.read(), "tools/gen_moteur.py donne un autre moteur dans cette langue"
    return "src/moteur.asm est à jour, et le même en %s" % X.LANGUE


ESSAIS = [(langues, ()), (fichiers, ()), (lancement, ()), (claviers, ()), (anciens, ()), (erreurs, ()), (reprises, ()), (refus, ())] + [(jeu, (k,)) for k in range(4)] + [
    (sauver, (k,)) for k in range(4)]


def lancer(n):
    f, a = ESSAIS[n]
    try:
        return True, f(*a)
    except Exception as e:                             # noqa: BLE001
        import traceback
        return False, f.__name__ + " : " + "".join(traceback.format_exception(e)[-3:]).strip()


if __name__ == "__main__":
    choix = [n for n, (f, _) in enumerate(ESSAIS) if not sys.argv[1:] or f.__name__ in sys.argv[1:]]
    bons = 0
    with Pool(min(9, len(choix))) as p:
        for bon, texte_ in p.imap(lancer, choix):
            bons += bon
            print("%-5s %s" % ("OK" if bon else "FAUTE", texte_), flush=True)
    print("%d essais sur %d" % (bons, len(choix)))
    sys.exit(bons != len(choix))
