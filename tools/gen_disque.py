"""gen_disque.py : fabrique la disquette d'une langue, build/cpc-wave-<langue>.dsk (format DATA, comme AMSDOS).

    WAVE         le chargeur : RUN"WAVE          WAVE.SCR     l'image de chargement
    WAVES1.BIN   banque 4 : ondes, FM            FILTER.BIN   banque 5 : tables du filtre
    WAVES2.BIN   banque 6 : voix, cloches...     CURVES.BIN   banque 7 : enveloppes, LFO, hauteurs
    SOUNDS.BIN   le programme de l'écran, les 128 sons
    SCREEN.BIN   le tracé des courbes            WAVE.BIN     le programme et le moteur
    USER.BNK     la banque de l'utilisateur, que le synthé enregistre
    FONT.TXT     licence de la police de l'image

Les mêmes noms sur les trois disquettes : une banque passe de l'une à l'autre.
Tout est compressé (lz.py), sauf USER.BNK ; les banques 4 à 7, sous forme d'écarts d'un
octet au suivant.  Le dernier octet de chaque fichier ajuste sa somme : le chargeur la
contrôle.

    LANGUE=fr RASM=... python tools/gen_disque.py       (il faut le projet CPC-DISK, voir cpcdisk.py)
"""
import hashlib
import os
import subprocess
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import amsdsk  # noqa: E402
import banc  # noqa: E402
import gen_donnees  # noqa: E402
import gen_fenetre as F  # noqa: E402
import gen_moteur as G  # noqa: E402
import gen_screen  # noqa: E402
import sons as S  # noqa: E402
import textes as X  # noqa: E402
import tranches  # noqa: E402
from lz import LZ_MIN, lz_pack, lz_unpack  # noqa: E402

BUILD = os.path.join(ROOT, "build")
CACHE = os.path.join(BUILD, "cache")
DSK = os.path.join(BUILD, "%s-%s.dsk" % (X.NOM.lower(), X.LANGUE))
CHARGEUR, PROGRAMME, IMAGE, MOI = X.LANCEUR, X.LANCEUR + ".BIN", X.LANCEUR + ".SCR", "USER.BNK"
BANQUES = {4: "WAVES1.BIN", 5: "FILTER.BIN", 6: "WAVES2.BIN", 7: "CURVES.BIN"}
FENETRE, ECRAN = "SOUNDS.BIN", "SCREEN.BIN"   # la mémoire normale derrière la fenêtre ; les tables de l'écran, le tracé des courbes
LUS = [IMAGE, *BANQUES.values(), FENETRE, ECRAN, PROGRAMME]                   # dans cet ordre (USER.BNK avant le dernier)
DEBUT, PAQUET, LONG_MAX = 0xA300, 0x0200, 0x3E00     # le chargeur ; où il lit une banque compressée, puis le programme
ECRAN_LZ = 0x8800                             # SCREEN.BIN attend là, compressé : derrière le tampon d'AMSDOS
PERSO = F.SONS + 7 * 1024                     # où va USER.BNK
BAS, BAS_FIN, HAUT, COURBES, ABRI = 0x0008, G.LIEN << 8, 0x8000, G.FIN_HAUT, 0xBF00


def memoires():
    """(les 64 Ko de la mémoire principale, {banque : 16 Ko}, étiquettes), prêts à jouer ; mais les lettres de l'écran viendront de la ROM du CPC."""
    code, sym = banc.assembler()
    m, banques = bytearray(0x10000), {b: bytearray(0x4000) for b in BANQUES}
    m[BAS:BAS + len(code)] = code
    for (b, a), d in gen_donnees.zones(lettres=False).items():
        if b:
            banques[b][a - 0x4000:a - 0x4000 + len(d)] = d
        else:
            assert not any(m[a:a + len(d)]), "deux choses en #%04X" % a
            m[a:a + len(d)] = d
    return bytes(m), {b: bytes(d) for b, d in banques.items()}, sym


def ecarts(d):
    return bytes((x - y) & 255 for x, y in zip(d, b"\0" + d))


def presser(d):
    """Compressé ; ce qui l'a déjà été est gardé dans build/cache."""
    chemin = os.path.join(CACHE, hashlib.sha1(d).hexdigest() + ".lz")
    if os.path.exists(chemin):
        with open(chemin, "rb") as f:
            p = f.read()
    else:
        p = lz_pack(d)
        with open(chemin + str(os.getpid()), "wb") as f:
            f.write(p)
        os.replace(chemin + str(os.getpid()), chemin)
    assert lz_unpack(p, len(d)) == d
    return p


def marge(p, taille):
    """La place qu'il faut derrière la fin pour décompresser p par-dessus lui-même (p finit au même
    endroit que cette place) : ce que l'écriture prend d'avance sur la lecture."""
    lu = ecrit = pire = 0
    while ecrit < taille:
        c = p[lu]
        n, lu = (c + 1, lu + c + 2) if c < 128 else (c - 128 + LZ_MIN, lu + 3)
        ecrit += n
        pire = max(pire, ecrit - lu)
    return pire - (taille - len(p))


def ecrire(nom, data):
    with open(os.path.join(BUILD, nom), "wb") as f:
        f.write(data)


def assembler(source):
    """src/<source>.asm -> build/<source>.bin et ses étiquettes (-fq : textes en UTF-8)"""
    r = subprocess.run([tranches.RASM, os.path.join("src", source + ".asm"), "-fq", "-o", os.path.join("build", source), "-s", "-sq"],
                       cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-2000:]
    with open(os.path.join(BUILD, source + ".bin"), "rb") as f:
        return f.read()


def pour_le_chargeur():
    """build/textes.asm : les noms des fichiers, les messages de cette langue."""
    noms = "\n".join('        db %d,"%s"' % (len(n), n) for n in LUS)
    with open(os.path.join(BUILD, "textes.asm"), "w", encoding="ascii", newline="\n") as f:
        f.write("PERSO     equ #%04X\nGRAINE    equ #%02X\nECRAN_LZ  equ #%04X\n" % (PERSO, S.GRAINE, ECRAN_LZ))
        for nom, corps in (("LD_NOMS", noms), ("LD_USER", '        db %d,"%s"' % (len(MOI), MOI)), ("LD_128", '        db "%s",0' % X.TXT_128),
                           ("LD_LECTURE", '        db 13,10,"%s",13,10,13,10,"%s",0' % (X.TXT_LECTURE, X.TXT_GOTEK))):
            f.write("        macro %s\n%s\n        mend\n" % (nom, corps))


def main():
    os.makedirs(CACHE, exist_ok=True)
    m, banques, sym = memoires()
    fin = sym["M_FIN_COURBES"]
    image = gen_screen.main()
    blocs = [m[BAS:BAS_FIN], m[HAUT:COURBES], m[COURBES:fin], m[0x4000:0x8000], image] + [ecarts(d) for d in banques.values()]
    with Pool(len(blocs)) as p:
        bas, haut, ecran, fenetre, image, *paquets = p.map(presser, blocs)
    assert marge(bas, BAS_FIN - BAS) <= 0x4000 - BAS_FIN, "la première partie se rattraperait"
    for nom, d in (("bas.lz", bas), ("haut.lz", haut), ("signes.bin", X.signes()), ("ordre.bin", X.ordre_rom()), ("anciennes.bin", X.anciennes()),
                   ("frappe.bin", bytes(v if v and X.LETTRES[v] in X.CHIFFRES or F.PAVE[2][1] == (i // 8, i % 8) else 0
                                        for i, v in enumerate(F.table_frappe())))):
        ecrire(nom, d)
    with open(os.path.join(BUILD, "adresses.asm"), "w", newline="\n") as f:
        for nom, v in (("MOTEUR", sym["MOTEUR"]), ("BAS_FIN", BAS_FIN), ("HAUT_FIN", fin), ("ABRI", ABRI), ("FRAPPE_", F.FRAPPE), ("DQ_CMD", sym["DQ_CMD"]),
                       ("DQ_VA", sym["DQ_VA"]), ("DQ_RETOUR", sym["DQ_RETOUR"]), ("LETTRE_A", X.CODE["A"]), ("POLICE_", F.ADR["POLICE"]), ("NOMS_", PERSO + S.LG), ("LG_NOM_", S.LG_NOM), ("ECRAN_LZ", ECRAN_LZ), ("COURBES_", COURBES)):
            f.write("%-9s equ #%04X\n" % (nom, v))
    assert fin <= ABRI
    pour_le_chargeur()
    # nom sur la disquette, contenu, adresse
    fichiers = [(CHARGEUR, assembler("loader"), DEBUT), (IMAGE, S.signer(image), 0x4000)]
    for nom, d in zip([*BANQUES.values(), FENETRE], [*paquets, fenetre]):
        assert len(d) < LONG_MAX, (nom, len(d))
        fichiers.append((nom, S.signer(d), PAQUET))
    fichiers += [(ECRAN, S.signer(ecran), ECRAN_LZ), (MOI, m[PERSO:PERSO + 1024], PAQUET), (PROGRAMME, S.signer(assembler("demarrage")), PAQUET)]
    assert len(fichiers[-1][1]) < LONG_MAX and len(ecran) < DEBUT - ECRAN_LZ, (len(fichiers[-1][1]), len(ecran))
    neuf = DSK + ".neuf"
    if os.path.exists(neuf):
        os.remove(neuf)
    amsdsk.amsdos.new_data_disk().save(neuf)
    total = 0
    for nom, d, adresse in fichiers:
        total += amsdsk.add_file(neuf, nom, d, load=adresse, exec_addr=adresse)
    with open(os.path.join(ROOT, "docs", "OFL-PressStart2P.txt"), encoding="ascii") as f:
        amsdsk.add_text(neuf, "FONT.TXT", f.read())
    os.replace(neuf, DSK)
    print("OK : build/%s, %d Ko à charger (%s)" % (os.path.basename(DSK), round(total / 1024), ", ".join("%s %d" % (n, len(d)) for n, d, _ in fichiers)))


if __name__ == "__main__":
    main()
