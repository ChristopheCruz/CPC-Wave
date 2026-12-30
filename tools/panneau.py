"""panneau.py : l'écran que le synthé doit montrer, d'après son état.

C'est le même travail que tools/gen_fenetre.py et tools/gen_ecran.py, refait en Python :
les essais comparent les deux, et les images de la documentation s'en servent.
"""
import dessin as D
import reglages as R
import sons as S
import textes as X

JOUER, REGLER, ECRIRE, QUITTER, DISQUE = range(5)
V_JEU, V_DISQUE = X.JEU, X.DISQUE


class Etat:
    """Ce que le synthé affiche.  noms : les 128 noms ; bloc, nom : le son en cours ; notes : les touches qui jouent."""
    def __init__(self, noms, son=0, bloc=b"", nom="", mode=JOUER, page=0, sel=1, curseur=0, place=0, message=0, modif=0, lien=0, notes=()):
        self.noms, self.son, self.bloc, self.nom, self.mode, self.page, self.sel = noms, son, bloc, nom, mode, page, sel
        self.curseur, self.place, self.message, self.modif, self.lien, self.notes = curseur, place, message, modif, lien, tuple(notes)

    @property
    def accords(self):
        return self.bloc[0] == 0

    @property
    def vue(self):
        return {JOUER: V_JEU, QUITTER: V_JEU, REGLER: self.page + 1}.get(self.mode, V_DISQUE)


def rangee(e, i):
    """La rangée i (0 à 17) de la colonne de gauche."""
    r = 3 + i
    if e.vue in (V_JEU, V_DISQUE):
        b = 7 if e.vue == V_DISQUE else e.son >> 4
        if i == 0:
            return X.ligne(r, 0, (X.C_ROSE, "%d %s" % (b + 1, X.capitales(X.BANQUES[b]))), large=14)
        if i == 17:
            return X.ligne(r, 0, (X.C_CYAN, ""), large=8) if e.vue == V_DISQUE else b""
        choisi = i - 1 == (e.place if e.vue == V_DISQUE else e.son & 15)
        c = (X.C_CHOISI, X.C_CHOISI) if choisi else (X.C_CYAN, X.C_JAUNE)
        return X.ligne(r, 0, (c[0], "%02d" % i), (c[1], " " + e.noms[16 * b + i - 1].ljust(11)))
    page = (R.PAGES_ACCORDS if e.accords else R.PAGES_RICHE)[e.page]
    n = page[i] if i < len(page) else None
    if not n:
        return X.ligne(r, 0, (X.C_CYAN, ""), large=22)
    if n[0] == "§":
        return X.ligne(r, 0, (X.C_ROSE, X.SECTIONS[n[1:]]), large=22)
    return X.ligne(r, 0, (X.C_CYAN, X.REGLAGES[n].ljust(15)), (X.C_CHOISI if i == e.sel else X.C_JAUNE, R.ecrire(n, e.bloc)))


def replier(n):
    """Une note comme elle s'écrit : à partir du do 0."""
    while n < 24:
        n += 12
    return n


def textes(e):
    """Tous les textes, dans le langage de textes.py."""
    v, r = e.vue, X.place(0, 0) + bytes([X.C_CHOISI]) + X.coder(X.LANCEUR)
    for i, m in enumerate(X.ONGLETS[e.accords]):
        r += bytes([X.C_ONGLET if i == v else X.C_JAUNE]) + X.coder(" %d" % (i + 1)) + bytes([X.C_ONGLET if i == v else X.C_CYAN]) + X.coder(m)
    r += X.ligne(1, 0, (X.C_CYAN, X.MOT_SON), (X.C_JAUNE, "%02d %s" % ((e.son & 15) + 1, e.nom.ljust(10))), (X.C_ROSE, "*" if e.modif else " "))
    r += X.ligne(1, 19, (X.C_CYAN, X.MOT_MIDI), (X.C_JAUNE, X.MIDI[e.lien]))
    notes = [replier(n) for n in e.notes if n]
    noms = " ".join(X.note(n, e.accords) for n in notes)
    r += X.ligne(1, 28, (X.C_ROSE, ("►" + noms if noms else "").rjust(12)))
    if e.accords and v != V_DISQUE:
        for i, n in enumerate(e.notes):
            r += X.ligne(3 + 4 * i, 25 if v == V_JEU else 32, (X.C_JAUNE, X.note(replier(n)) if n else "   "))
    r += X.titres(v, e.accords)[:-1] + X.aide(e.mode)[:-1]
    for i in range(18):
        r += rangee(e, i)
    if v == V_DISQUE:
        r += X.ligne(5, 26, (X.C_JAUNE, e.nom.ljust(10))) + X.ligne(6, 26, (X.C_JAUNE, "%02d %s" % (e.place + 1, e.noms[112 + e.place])))
        r += X.ligne(9, 17, (X.C_JAUNE, X.MESSAGES[e.message].ljust(X.LARGE_MESSAGE)))
        if e.mode == ECRIRE:
            r += X.ligne(5, 26 + e.curseur, (X.C_CURSEUR, e.nom.ljust(10)[e.curseur]))
    return r


def ecrire(m, d):
    """Dessine un texte dans une image de la mémoire de l'écran (16 Ko)."""
    i, a, (fond, encre) = 0, 0, X.COULEURS[0]

    def lettre(c):
        for k, l in enumerate(X.DESSIN[X.LETTRES[c]]):
            for j, n in enumerate((l >> 4, l & 15)):
                m[a + 0x800 * k + j] = fond ^ (17 * n & (fond ^ encre))
    while i < len(d):
        x = d[i]
        i += 1
        if x < 0x80:
            lettre(x)
            a += 2
        elif x == X.AT:
            a = (d[i] | d[i + 1] << 8) - 0xC000
            i += 2
        elif x < X.BLANCS:
            fond, encre = X.COULEURS[x - 0x88]
        elif x != X.FIN:
            for _ in range(x - X.BLANCS):
                lettre(0)
                a += 2


def cadres(e):
    """Les courbes de cette vue : [(nom, cadre)]"""
    v = e.vue
    if e.accords:
        k = int(0 < v < V_DISQUE)
        return ([] if v == V_DISQUE else [("v%d" % i, c) for i, c in enumerate(D.VOIX[k])]) + [("m", D.MELANGE[k])]
    if v == V_JEU:
        return list(D.JEU.items())
    if v == V_DISQUE:
        return [("s", D.JEU["s"])]
    g = D.REGLAGE
    return [[("a", g["haut"]), ("b", g["bas"])], [("f", g["filtre"]), ("e2", g["env2"])], [("e", g["env"]), ("vol", g["volume"])],
            [("lfo", g["haut"]), ("dir", g["bas"])]][v - 1] + [("s", g["s"])]


def memoire(e, limites):
    """L'écran entier ; limites : {rang : limite affichée}"""
    m = bytearray(0x4000)
    ecrire(m, textes(e))
    if e.vue == V_JEU:
        p = [[D.MARINE] * D.W for _ in range(D.H)]
        D.piano(p, [plier(n) for n in e.notes if n])
        for i, x in enumerate(D.memoire(p)):
            m[i] |= x
    for _, c in cadres(e):
        D.remplir(m, c, [limites[c.rang + i] for i in range(c.n)])
    return m


def plier(n):
    """La touche du piano d'une note."""
    while n < D.NOTE_0:
        n += 12
    while n > D.NOTE_FIN:
        n -= 12
    return n


def depart(sons):
    """L'état au démarrage, d'après la liste des 128 sons."""
    noms = [X.capitales(s["nom"]).ljust(10) for s in sons]
    return Etat(noms, 0, S.bloc(sons[0]), noms[0])
