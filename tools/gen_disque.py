"""gen_disque.py : fabrique build/serum-essai.dsk (format DATA, comme AMSDOS).

    SERUM        le chargeur : RUN"SERUM        SERUM.SCR   l'image de chargement
    ONDES1.BIN   ondes de la banque 4           ONDES2.BIN  ondes de la banque 6
    SERUM.BIN    le programme                   POLICE.TXT  licence de la police

    python tools/gen_disque.py       (il faut le projet CPC-DISK, voir cpcdisk.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import amsdsk  # noqa: E402

DSK = os.path.join(ROOT, "build", "serum-essai.dsk")
# nom sur la disquette, fichier, adresse (0xA400 : chargeur, lancé par RUN")
FICHIERS = [("SERUM", "loader.bin", 0xA400), ("SERUM.SCR", "serum.scr", 0x4000), ("ONDES1.BIN", "ondes1.bin", 0x4000),
            ("ONDES2.BIN", "ondes2.bin", 0x4000), ("SERUM.BIN", "serum.bin", 0x3600)]


def main():
    if os.path.exists(DSK):
        os.remove(DSK)
    amsdsk.amsdos.new_data_disk().save(DSK)
    total = 0
    for nom, fichier, adresse in FICHIERS:
        with open(os.path.join(ROOT, "build", fichier), "rb") as f:
            total += amsdsk.add_file(DSK, nom, f.read(), load=adresse, exec_addr=adresse)
    with open(os.path.join(ROOT, "docs", "OFL-PressStart2P.txt"), encoding="ascii") as f:
        amsdsk.add_text(DSK, "POLICE.TXT", f.read())
    print("OK : build/serum-essai.dsk, %d Ko à charger" % round(total / 1024))


if __name__ == "__main__":
    main()
