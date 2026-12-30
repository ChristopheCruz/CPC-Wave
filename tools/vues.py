"""vues.py : l'écran du synthé en plein jeu, photographié dans le CPC simulé.

Le programme est lu sur la disquette de la langue choisie ; on y joue une phrase
et on garde les dernières touches enfoncées.

    LANGUE=en RASM=... python tools/vues.py <dossier> [jeu accords reglages enregistrer] [3.12]...

Sans rien de plus : les quatre vues de la documentation (jeu-en.png...).  3.12 : le
son 12 de la banque 3, en jeu.  À faire après build.sh.
"""
import os
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import banc  # noqa: E402
import banques as B  # noqa: E402
import dessin as D  # noqa: E402
import sons as S  # noqa: E402
import test_disque  # noqa: E402
import test_ecran as E  # noqa: E402
import textes as X  # noqa: E402

MS = 1000
VUES = dict(jeu="1.3", accords="7.2", reglages="1.1", enregistrer="4.1")      # le son montré par chaque vue


def vue(quoi, dossier):
    """Une image : le son choisi, une petite phrase, les dernières touches tenues."""
    banque, son = map(int, VUES.get(quoi, quoi).split("."))
    k = 16 * (banque - 1) + son - 1
    s = dict(S.DEFAUT, **B.tous()[k])
    code = banc.assembler()
    c = test_disque.charger()
    test_disque.demarrer(c, code[1]["MOTEUR"])
    b = banc.Banc(code, cpc=c)
    b.pm.reglage(0, 8, 3)
    b.jouer(c.t + 60 * MS)
    b.pm.reglage(c.t, 2, k)
    E.attendre(b, 80)
    E.tenir_tout(b)
    if quoi in ("reglages", "enregistrer"):
        E.frapper(b, "RETURN", "F3" if quoi == "reglages" else "F7", "BAS")
    if quoi == "enregistrer":
        E.frapper(b, "DROITE", "DROITE", "BAS")
    base = (48 if banque == 2 or k < 4 else 60) - s["transp"] // 12 * 12
    if s.get("accords"):
        accord, duree = (base, base + 4, base + 7), 300
        for n in accord:
            b.pm.note(c.t, n, 110)
    else:
        for n, duree in ((base, 700), (base + 7, 250), (base + 10, 900 if s["amp"][2] < 24 else 330)):     # (un son qui s'éteint : photo plus tôt)
            b.pm.note(c.t, n, 110)
            b.jouer(c.t + duree * MS)
    b.jouer(c.t + 300 * MS if s.get("accords") else c.t)
    assert not b.erreurs, b.erreurs[:3]
    chemin = os.path.join(dossier, "%s-%s.png" % (quoi if quoi in VUES else "son" + quoi, X.LANGUE))
    D.png(chemin, D.points(c.peek(0xC000, 0x4000)))
    return "%s : %s" % (chemin, s["nom"])


if __name__ == "__main__":
    dossier, choix = sys.argv[1], sys.argv[2:] or list(VUES)
    with Pool(min(8, len(choix))) as p:
        for l in p.starmap(vue, [(n, dossier) for n in choix], chunksize=1):
            print("OK   ", l)
