"""gen_disque.py : fabrique build/serum.dsk (format DATA, comme AMSDOS).

    SERUM        le chargeur : RUN"SERUM         NOEL         le même, pour la démo : RUN"NOEL
    SERUM.SCR    l'image de chargement
    ONDES1.BIN   banque 4 : ondes, FM            FILTRE.BIN   banque 5 : tables f
    ONDES2.BIN   banque 6 : voix, cloches...     COURBES.BIN  banque 7 : enveloppes, LFO, hauteurs
    NOEL.BIN     la démo de Noël                 SERUM.BIN    le programme et le moteur
    POLICE.TXT   licence de la police

Tout est compressé (lz.py) ; les banques, sous forme d'écarts d'un octet au suivant.
Le dernier octet de chaque fichier ajuste sa somme : le chargeur la contrôle.

    RASM=... python tools/gen_disque.py       (il faut le projet CPC-DISK, voir cpcdisk.py)
"""
import os
import subprocess
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import amsdsk  # noqa: E402
import banc  # noqa: E402
import cpcsim  # noqa: E402
import gen_donnees  # noqa: E402
import gen_moteur as G  # noqa: E402
import gen_noel  # noqa: E402
import tranches  # noqa: E402
from lz import lz_pack, lz_unpack  # noqa: E402

BUILD = os.path.join(ROOT, "build")
DSK = os.path.join(BUILD, "serum.dsk")
BANQUES = {4: "ONDES1.BIN", 5: "FILTRE.BIN", 6: "ONDES2.BIN", 7: "COURBES.BIN"}
PAQUET, LONG_MAX = 0x0200, 0x3E00             # où le chargeur lit une banque compressée, ou la démo
BAS, BAS_FIN, HAUT = 0x0008, G.LIEN << 8, 0x8000
GRAINE = 0xA5                                 # (comme dans src/loader.asm)


def memoires():
    """(les 64 Ko de la mémoire principale, {banque : 16 Ko}, étiquettes), prêts à jouer."""
    code, sym = banc.assembler()
    m, banques = bytearray(0x10000), {b: bytearray(0x4000) for b in BANQUES}
    m[BAS:BAS + len(code)] = code
    for (b, a), d in gen_donnees.zones().items():
        if b:
            banques[b][a - 0x4000:a - 0x4000 + len(d)] = d
        else:
            m[a:a + len(d)] = d
    return bytes(m), {b: bytes(d) for b, d in banques.items()}, sym


def ecarts(d):
    return bytes((x - y) & 255 for x, y in zip(d, b"\0" + d))


def presser(d):
    p = lz_pack(d)
    assert lz_unpack(p, len(d)) == d
    return p


def somme(d):
    """Comme le chargeur (src/loader.asm, lire)."""
    s = GRAINE
    for x in d:
        s = s + x & 255
        s = (s << 1 | s >> 7) & 255
    return s


def signer(d):
    """Le fichier et son dernier octet : la somme tombe à zéro."""
    return d + bytes([-somme(d) & 255])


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


def main():
    os.makedirs(BUILD, exist_ok=True)
    m, banques, sym = memoires()
    fin, noel_fin = sym["M_FIN_COURBES"], sym["M_NOEL_FIN"]
    blocs = [m[BAS:BAS_FIN], m[HAUT:fin], m[gen_noel.DEBUT:noel_fin]] + [ecarts(d) for d in banques.values()]
    with Pool(len(blocs)) as p:
        bas, haut, noel, *paquets = p.map(presser, blocs)
    for nom, d in (("bas.lz", bas), ("haut.lz", haut)):
        ecrire(nom, d)
    with open(os.path.join(BUILD, "adresses.asm"), "w", newline="\n") as f:
        f.write("D_DEPART equ #%04X\nBAS_FIN equ #%04X\nHAUT_FIN equ #%04X\nNOEL_FIN equ #%04X\nNOEL_LONG equ %d\n"
                % (sym["D_DEPART"], BAS_FIN, fin, noel_fin, len(noel)))
    with open(os.path.join(BUILD, "serum.scr"), "rb") as f:                  # (tools/gen_screen.py)
        image = f.read()
    # nom sur la disquette, contenu, adresse (0xA400 : chargeur, lancé par RUN)
    chargeur = assembler("loader")
    quoi = cpcsim.read_symbols(os.path.join(BUILD, "loader.sym"))["LD_QUOI"] + 1 - 0xA400
    assert chargeur[quoi - 1:quoi + 1] == b"\x3E\0"                         # ld a,0 : le synthé
    fichiers = [("SERUM", chargeur, 0xA400), ("NOEL", chargeur[:quoi] + b"\1" + chargeur[quoi + 1:], 0xA400), ("SERUM.SCR", signer(image), 0x4000)]
    for nom, d in list(zip(BANQUES.values(), paquets)) + [("NOEL.BIN", noel)]:
        assert len(d) < LONG_MAX, (nom, len(d))
        fichiers.append((nom, signer(d), PAQUET))
    fichiers.append(("SERUM.BIN", signer(assembler("serum")), 0x4000))
    if os.path.exists(DSK):
        os.remove(DSK)
    amsdsk.amsdos.new_data_disk().save(DSK)
    total = 0
    for nom, d, adresse in fichiers:
        total += amsdsk.add_file(DSK, nom, d, load=adresse, exec_addr=adresse)
    with open(os.path.join(ROOT, "docs", "OFL-PressStart2P.txt"), encoding="ascii") as f:
        amsdsk.add_text(DSK, "POLICE.TXT", f.read())
    print("OK : build/serum.dsk, %d Ko à charger (%s)" % (round(total / 1024), ", ".join("%s %d" % (n, len(d)) for n, d, _ in fichiers)))


if __name__ == "__main__":
    main()
