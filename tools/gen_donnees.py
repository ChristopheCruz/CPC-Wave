"""gen_donnees.py : tout ce que le moteur lit en mémoire, et les fichiers de la disquette.

    zones()    {(banque, adresse) : octets} ; banque 0 = mémoire principale
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import banques as B  # noqa: E402
import courbes as K  # noqa: E402
import dessin as D  # noqa: E402
import gen_accords as A  # noqa: E402
import gen_ecran as E  # noqa: E402
import gen_fenetre as F  # noqa: E402
import gen_moteur as G  # noqa: E402
import ondes as O  # noqa: E402
import panneau as P  # noqa: E402
import sons as S  # noqa: E402
import textes as X  # noqa: E402


def sorties():
    """3 gains x 4 baisses de 0,75 dB : niveaux et erreurs."""
    return b"".join(b"".join(O.table_sortie(g, K.PAS_DB * k)) for g in O.GAINS for k in range(4))


def formes():
    return b"".join(O.table_forme(*f) for f in O.FORMES)


def banque7():
    """Les tables du contrôle."""
    m = bytearray(0x4000)

    def met(adresse, data):
        assert not any(m[adresse - 0x4000:adresse - 0x4000 + len(data)]), hex(adresse)
        m[adresse - 0x4000:adresse - 0x4000 + len(data)] = data
    met(G.SQ << 8, K.table_carres())
    lo, hi = K.table_x()
    met(G.X << 8, lo + hi)
    met(G.ATTAQUE << 8, K.attaque())
    met(G.DECLIN << 8, K.declin())
    met(G.EXPO << 8, K.expo())
    for i, f in enumerate(K.formes_lfo()):
        met((G.LFO0 + i) << 8, f)
    met(G.DIVERS << 8 | G.INVERSE, K.inverse_attaque())
    met(G.DIVERS << 8 | G.COUPURE, O.table_coupure())
    met(G.RESON << 8, bytes(G.Q0 + q for q in O.table_resonance(False)))
    met(G.RESON_G << 8, bytes(G.Q0 + q for q in O.table_resonance(True)))
    met(G.REPLI << 8, K.repli())
    met(G.HAUT_DEMI, K.table_hauteurs(1))
    met(G.HAUT_PLEIN, K.table_hauteurs(0))
    return bytes(m)


def sons(liste):
    """64 octets par son : ses réglages, son nom."""
    assert len(liste) == G.NB_SONS and S.LG + S.LG_NOM <= 62
    d = b"".join((S.bloc(s) + X.coder(s["nom"], S.LG_NOM)).ljust(64, b"\0") for s in liste)
    return d[:-1024] + S.signer(d[-1024:-2] + bytes([S.VERSION]))       # (la dernière banque : comme dans USER.BNK)


def toute(liste=None):
    """Les 128 sons (liste : d'autres, pour les essais ; elle se répète)."""
    liste = liste or B.tous()
    return [liste[i % len(liste)] for i in range(G.NB_SONS)]


def ecran(liste=None):
    """Les 16 Ko de l'écran au départ : les textes y sont déjà."""
    m = bytearray(D.memoire(D.page()))
    P.ecrire(m, P.depart(toute(liste)))
    return bytes(m)


def zones(liste=None):
    """liste : d'autres sons, pour les essais."""
    liste = toute(liste)
    z = {(0, G.SORTIE0 << 8): sorties(), (0, G.FORME0 << 8): formes(), (0, G.CRC << 8): K.table_crc(), (0, G.SONS): sons(liste),
         (0, G.Q0 << 8): b"".join(O.table_q(i) for i in range(O.NQ)),
         (5, 0x4000): b"".join(b"".join(O.table_f(i)) for i in range(O.NF)), (7, 0x4000): banque7()}
    z.update({(0, a): d for g in (E, F, A) for a, d in g.zones().items()})
    z[0, F.AFFICHE] = P.affiche(P.depart(liste))
    for b, images in O.banques().items():
        z[b, 0x4000] = b"".join(O.octets(i) for i in images)
    return z


if __name__ == "__main__":
    for (b, a), d in sorted(zones().items()):
        print("banque %d #%04X-#%04X : %5d octets" % (b, a, a + len(d) - 1, len(d)))
