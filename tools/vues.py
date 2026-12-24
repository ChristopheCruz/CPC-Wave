"""vues.py : l'écran du synthé en plein jeu, photographié dans le CPC simulé.

Le programme est lu sur la disquette (build/serum.dsk) ; on y joue une phrase et
on garde la dernière note enfoncée.

    RASM=... python tools/vues.py <dossier> [numéro du son]...     (après build.sh)
"""
import os
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import banc  # noqa: E402
import dessin as D  # noqa: E402
import sons as S  # noqa: E402
import test_disque  # noqa: E402

MS = 1000
DOCS = 1, 3, 9, 12                                     # les sons montrés dans la documentation
GRAVES = 1, 2, 3, 4                                    # les basses se jouent une ou deux octaves plus bas


def vue(numero, dossier):
    """Une image : le son choisi, une petite phrase, la dernière note tenue."""
    code = banc.assembler()
    c = test_disque.charger()
    test_disque.demarrer(c, code[1]["MOTEUR"])
    b = banc.Banc(code, cpc=c)
    b.jouer(c.t + 60 * MS)
    b.pm.reglage(c.t, 2, numero - 1)
    b.jouer(c.t + 60 * MS)
    base = 36 if numero in GRAVES else 60
    tenu = dict(S.DEFAUT, **S.SONS[numero - 1])["amp"][2] < 24          # (sinon le son s'éteint : photo plus tôt)
    for n, duree in ((base, 700), (base + 7, 250), (base + 10, 900 if tenu else 330)):
        b.pm.note(c.t, n, 110)
        b.jouer(c.t + duree * MS)
    assert not b.erreurs, b.erreurs[:3]
    chemin = os.path.join(dossier, "son%02d.png" % numero)
    D.png(chemin, D.points(c.peek(0xC000, 0x4000)))
    return "%s : %s" % (chemin, S.SONS[numero - 1]["nom"])


if __name__ == "__main__":
    dossier, numeros = sys.argv[1], [int(x) for x in sys.argv[2:]] or DOCS
    with Pool(min(8, len(numeros))) as p:
        for l in p.starmap(vue, [(n, dossier) for n in numeros], chunksize=1):
            print("OK   ", l)
