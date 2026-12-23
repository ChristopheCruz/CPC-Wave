"""test_disque.py : la disquette, du RUN"SERUM au menu, dans le CPC simulé.

    python tools/test_disque.py        (après build.sh)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import amsdsk  # noqa: E402
import cpcsim  # noqa: E402
import gen_disque as gd  # noqa: E402
import gen_screen as gs  # noqa: E402
import test_serum as ts  # noqa: E402


def lancer(sans=(), memoire=128):
    """RUN"SERUM : le chargeur part ; rend le CPC au premier jp vers le programme
    (ou au message d'erreur)."""
    syms = cpcsim.read_symbols(os.path.join(ts.BUILD, "loader.sym"))
    cpc = cpcsim.CPC(amsdsk.read_file(gd.DSK, "SERUM"), syms, load=0xA400)
    cpc.use_disk(gd.DSK)
    for nom in sans:
        del cpc.files[nom]
    if memoire == 64:                                  # pas de banques : rien ne change
        cpc._ram_config = lambda cfg: None
    cpc.m.sp, cpc.m.pc = 0xC000, 0xA400
    cpc.m.iff1 = cpc.m.iff2 = 1
    for _ in range(3_000_000):
        cpc.step()
        if cpc.m.pc in (0x3600, syms["LD_TOUCHE"]):
            return cpc
    raise RuntimeError("le chargeur ne finit pas : PC = #%04X" % cpc.m.pc)


def main():
    noms = amsdsk.list_files(gd.DSK)
    assert set(noms) == {n for n, _, _ in gd.FICHIERS} | {"POLICE.TXT"}, noms
    for nom, fichier, adresse in gd.FICHIERS:
        assert amsdsk.read_file(gd.DSK, nom) == ts.lire(fichier), nom
        tete = amsdsk.read_file(gd.DSK, nom, keep_header=True)[:128]
        assert tete[0x12] == 2 and tete[0x15] | tete[0x16] << 8 == adresse and tete[0x1A] | tete[0x1B] << 8 == adresse, nom
    print("OK    disquette : %d fichiers, en-têtes et contenus justes" % len(noms))

    cpc = lancer()
    assert cpc.m.pc == 0x3600 and not cpc.file_errors, cpc.file_errors
    assert cpc.peek(0xC000, 0x4000) == gs.to_scr(gs.draw()), "image"
    assert [cpc.inks[i][0] if isinstance(cpc.inks[i], tuple) else cpc.inks[i] for i in range(16)] == gs.INKS, cpc.inks
    assert cpc.blocks[4] == ts.lire("ondes1.bin") and cpc.blocks[6][:8960] == ts.lire("ondes2.bin"), "banques"
    b = ts.lire("serum.bin")
    assert cpc.ram_block == 1 and cpc.peek(0x3600, len(b)) == b, "programme"
    assert not cpc.m.iff1, "interruptions ouvertes"
    print("OK    chargeur : image et palette, banques 4 et 6, programme en place")

    # le programme prend la suite : même état que dans test_serum
    cpc.sym = cpcsim.read_symbols(os.path.join(ts.BUILD, "serum.sym"))
    cpc.load = cpc.sym["DEBUT"]
    cpc.run_until("ATTEND")
    ref = ts.allumer()
    ref.run_until("ATTEND")
    assert cpc.peek(0xC000, 0x4000) == ref.peek(0xC000, 0x4000), "écran du menu"
    assert cpc.blocks[5] == ref.blocks[5] and cpc.peek(0x100, 0xF00) == ref.peek(0x100, 0xF00)
    ts.frapper(cpc, 2, "MOTEUR")
    cpc.run_until("M_FLT")
    cpc.keys = {ts.TOUCHES["ESC"]}
    for _ in range(3_000_000):
        cpc.step()
        if cpc.stopped:
            break
    assert cpc.stopped and cpc.ay[7] == 0x3F and cpc.ay[8:11] == [0, 0, 0] and cpc.ram_block == 1, "ESC"
    print("OK    programme lancé par le chargeur : menu, son 2, puis ESC rend la main, puce muette")

    for quoi, cpc in (("64 Ko", lancer(memoire=64)), ("sans ondes", lancer(sans=["ONDES2.BIN"])),
                      ("sans programme", lancer(sans=["SERUM.BIN"]))):
        texte = " ".join("".join(l).strip() for l in cpc.screen if "".join(l).strip())
        assert cpc.m.pc != 0x3600 and texte, (quoi, texte)
        assert cpc.ram_block == 1
        print("OK    %s : « %s »" % (quoi, texte))
    cpc = lancer(sans=["SERUM.SCR"])
    assert cpc.m.pc == 0x3600
    print("OK    sans image : le programme part quand même")
    print("TOUT EST BON")


if __name__ == "__main__":
    main()
