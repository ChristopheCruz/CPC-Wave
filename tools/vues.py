"""vues.py : l'écran du synthé en plein jeu, photographié dans le CPC simulé.

Le programme est lu sur la disquette de la langue choisie ; on y joue une phrase
et on garde les dernières touches enfoncées.

    LANGUE=en ROM_CPC=cpc6128.rom RASM=... python tools/vues.py <dossier> [jeu accords ondes...] [3.12]...

Sans rien de plus : les sept vues de la documentation (jeu-en.png...).  3.12 : le
son 12 de la banque 3, en jeu.  À faire après build.sh.  ROM_CPC : une ROM de CPC 6128,
pour que les lettres soient celles de la machine ; sans elle, ce sont celles des essais.
"""
import os
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import banques as B  # noqa: E402
import dessin as D  # noqa: E402
import sons as S  # noqa: E402
import test_disque  # noqa: E402
import test_ecran as E  # noqa: E402
import textes as X  # noqa: E402

MS = 1000
# le son montré par chaque vue, et les touches qui y mènent
VUES = dict(jeu=("1.7", ()), accords=("7.2", ()), ondes=("4.1", ("F2", "BAS")), reglages=("1.1", ("F3", "BAS")), volume=("1.6", ("F4", "BAS", "BAS")),
            lfo=("1.3", ("F5", "BAS")), enregistrer=("4.1", ("F6", "BAS", "BAS")))


def vue(quoi, dossier):
    """Une image : le son choisi, une petite phrase, les dernières touches tenues."""
    son, touches = VUES.get(quoi, (quoi, ()))
    banque, son = map(int, son.split("."))
    k = 16 * (banque - 1) + son - 1
    s = dict(S.DEFAUT, **B.tous()[k])
    b = test_disque.pret()
    c = b.c
    b.pm.reglage(0, 8, 3)
    b.jouer(c.t + 60 * MS)
    b.pm.reglage(c.t, 2, k)
    E.attendre(b, 80)
    E.frapper(b, *touches)
    E.tenir_tout(b)
    base = (48 if banque == 2 or k < 4 else 60) - s["transp"] // 12 * 12
    if s.get("accords"):
        for n in (base, base + 4, base + 7):
            b.pm.note(c.t, n, 110)
            b.jouer(c.t + 40 * MS)
        b.jouer(c.t + 900 * MS)
    else:
        for n, duree in ((base, 700), (base + 7, 250), (base + 10, 900 if s["amp"][2] < 24 else 330)):     # (un son qui s'éteint : photo plus tôt)
            b.pm.note(c.t, n, 110)
            b.jouer(c.t + duree * MS)
    t = c.t
    while not (E.fini(b) and not b.v("gr_x") and E.FICHES[b.curieux.posee[0]][0] in (E.sortie, E.melange)):     # la sortie vient d'être tracée en entier
        E.fin_de_ligne(b)
        assert c.t < t + 2000 * MS, "la sortie ne se trace pas"
    assert E.comparer(b)
    E.verifier(b)
    chemin = os.path.join(dossier, "%s-%s.png" % (quoi if quoi in VUES else "son" + quoi, X.LANGUE))
    D.png(chemin, D.points(c.peek(0xC000, 0x4000)))
    return "%s : %s" % (chemin, s["nom"])


if __name__ == "__main__":
    dossier, choix = sys.argv[1], sys.argv[2:] or list(VUES)
    with Pool(min(8, len(choix))) as p:
        for l in p.starmap(vue, [(n, dossier) for n in choix], chunksize=1):
            print("OK   ", l)
