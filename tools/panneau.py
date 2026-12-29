"""panneau.py : les 27 lignes de texte que l'écran doit montrer, d'après l'état du synthé.

C'est le même travail que tools/gen_fenetre.py, refait en Python : les essais
comparent les deux, et les images de la documentation s'en servent.
"""
import dessin as D
import gen_fenetre as F
import reglages as R
import sons as S
import textes as X

JOUER, REGLER, ECRIRE, QUITTER = range(4)


class Etat:
    """Ce que le synthé affiche.  noms : les 128 noms ; bloc, nom : le son en cours."""
    def __init__(self, noms, son=0, bloc=b"", nom="", mode=JOUER, page=0, sel=1, curseur=0, place=0, message=0, modif=0):
        self.noms, self.son, self.bloc, self.nom, self.mode, self.page, self.sel = noms, son, bloc, nom, mode, page, sel
        self.curseur, self.place, self.message, self.modif = curseur, place, message, modif

    @property
    def accords(self):
        return self.bloc[0] == 0


def reglage(e, i):
    """La ligne i du panneau, dans l'éditeur."""
    vide = X.Ligne("", X.JAUNE)
    page = e.page + len(R.PAGES_RICHE) * e.accords
    if i == 0:
        return X.titres_pages()[page]
    if i == 15:
        return X.Ligne(X.MESSAGES[e.message], X.JAUNE)
    if i > len(R.PAGES[page]):
        return vide
    n = R.PAGES[page][i - 1]
    f, choisi = R.REGLAGES[n]["f"], i == e.sel
    style = X.INVERSE if choisi else X.BLANC_CYAN | (13 if f in "MK" else 8)
    if f == "M":
        return X.Ligne(e.nom, X.CURSEUR | e.curseur if e.mode == ECRIRE else style)
    if f == "O":
        return X.Ligne("→ " + e.noms[7 * 16 + e.place], style if choisi else X.CYAN_BLANC | 2)
    if f == "K":
        return X.Ligne(X.ACTIONS[R.REGLAGES[n]["arg"]], style)
    valeur = "%5d" % (e.place + 1) if f == "L" else R.ecrire(n, e.bloc)
    return X.Ligne(X.REGLAGES[n].ljust(8) + valeur, style)


def lignes(e):
    regle = e.mode in (REGLER, ECRIRE)
    r = []
    for i in range(16):
        r.append(reglage(e, i) if regle else X.Ligne("%2d %s" % (i + 1, e.noms[e.son & 0x70 | i]), X.INVERSE if i == e.son & 15 else X.CYAN_BLANC | 3))
    r.append(X.Ligne(e.nom.ljust(11) + "*" * e.modif, X.JAUNE) if regle else X.titres()[e.son >> 4])
    r += X.aides()[4 * e.mode:][:4]
    r += X.cadres()[6 * e.accords:][:6]
    return r


def ecrire(memoire, e):
    """Pose les lignes dans une image de la mémoire de l'écran (16 Ko, #C000)."""
    for l, (octet, rangee, large) in zip(lignes(e), F.SEGMENTS):
        genre, place = l.style >> 4, l.style & 15
        combien = 1 if l.style & 0x70 == X.CURSEUR else 16
        for i, c in enumerate(l.texte.ljust(large)[:large]):
            fond, encre = F.COUPLES[F.SORTES[genre][place <= i < place + combien]]
            for k, b in enumerate(X.DESSIN[c]):
                a = (rangee * 80 + octet + 2 * i) + 0x800 * k
                for j, n in enumerate((b >> 4, b & 15)):
                    memoire[a + j] = fond & ~(17 * n) & 255 | encre & 17 * n


def affiche(e):
    """Ce que le programme retient des lignes affichées (F.AFFICHE)."""
    return b"".join(X.coder(l.texte, large).ljust(15, b"\0") + bytes([l.style]) for l, (_, _, large) in zip(lignes(e), F.SEGMENTS))


def depart(sons):
    """L'état au démarrage, d'après la liste des 128 sons."""
    noms = [s["nom"].replace("œ", "oe") for s in sons]
    return Etat(noms, 0, S.bloc(sons[0]), noms[0])


def image(e):
    """L'écran au repos (sans les courbes) : 200 lignes de 320 encres."""
    m = bytearray(D.memoire(D.page()))
    ecrire(m, e)
    return D.points(m)
