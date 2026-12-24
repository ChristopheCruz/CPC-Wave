"""musique.py : les airs de la démo de Noël, arrangés pour les quatre voix de partition.py.

Tous sont du domaine public ; seules les mélodies traditionnelles sont reprises.
Les seize sons du synthé passent chacun leur tour.  La partition mène aussi l'image :
couleurs, effets des frappes, textes, rires, traîneau (tools/visuel_noel.py).

    python tools/musique.py          la partition, mesure par mesure, et les frottements
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import courbes as K  # noqa: E402
import visuel_noel as V  # noqa: E402
from partition import Partie  # noqa: E402

(ACIDE, BASSE_FM, WOBBLE, BASSE_SUB, SOLO_SCIE, SOLO_CARRE, QUINTE, PINCE, VOIX, CHOEUR, CORDES, NAPPE, ORGUE, CLOCHE, ACCORD,
 FLUTE) = range(1, 17)
PAGES = []


def page(p, t, texte):
    """Une page du panneau : 4 lignes de 26 lettres, centrées ; ^ jaune, ~ vert, _ blanc."""
    if texte not in PAGES:
        PAGES.append(texte)
    p.regle(t, v_page=PAGES.index(texte) + 1)


def image(p, t, palette=None, choc=None, **autres):
    """Les couleurs, et ce que fait une frappe de batterie (V.CHOC)."""
    if palette:
        autres["v_pal"] = V.RANG_PAL[palette]
    if choc is not None:
        autres["v_choc"] = sum(V.CHOC[c] for c in choc.split())
    p.regle(t, **autres)


def ho_ho_ho(p, t, notes, pas=8):
    """Le rire du père Noël : un souffle, puis la voyelle « o » dont la hauteur tombe."""
    p.regle(t, son=VOIX, porte=0)
    # la voix chantée devient une voix parlée : « o » fixe, attaque franche, pas de vibrato
    p.regle(t + 1, s_abase=46, s_bbase=46, s_penv=0, s_vib=0, s_att=K.vitesse(8), s_rel=K.vitesse(90), s_legato=0, s_gliss=0)
    t += 2
    for i, n in enumerate(notes):
        fin = i + 1 == len(notes)
        d = pas + 6 * fin
        p.batterie(t, "H")
        p.regle(t, v_ho=(1, 2, 3)[min(i, 2)])
        p.met(t + 1, "m", n | 128)
        p.rampe(t + 1, "pliage", 150, 70 if fin else 100, d - 2)
        p.met(t + d - 2, "m", 0)
        t += d
    p.regle(t, pliage=128, v_ho=0)
    p.fin = max(p.fin, t)
    return t


# --- 1. la fée Dragée (Tchaïkovski, 1892) : la neige tombe -----------------------------------------
def fee_dragee():
    p = Partie("DANSE DE LA FEE DRAGEE", 560)
    p.regle(0, son=CLOCHE, basse="pizz", accord="plaque", force=26)
    image(p, 0, "nuit", "", v_traineau=1)
    page(p, 0, "^CPC-SERUM|_UN SYNTHE A TABLES D'ONDES|POUR L'AMSTRAD CPC 6128|~DEMO DE NOEL")
    page(p, 24 * 5, "^DANSE DE LA FEE DRAGEE|~P. TCHAIKOVSKI, 1892|_ESPACE : AIR SUIVANT|ESC : LE SYNTHE")
    p.batterie(0, "V")
    phrase = "G5e F#5e D#5e E5e | D5s D5s D5e C#5s C#5s C#5e | C5s C5s C5e B4s E5s C5s E5s | B4e"
    p.melodie(42, "G5s E5s " + phrase + " -e -e G5s E5s " + phrase + " -e")
    t = 0
    for basses, accords in [("E2 B2", "Em Em"), ("E2 B2", "Em Em")] + 2 * [
            ("E2 B2", "Em B7"), ("G2 A2", "G A7"), ("C3 B2", "C Em"), ("E3 E2", "Em -")]:
        b1, b2 = basses.split()
        p.basse(t, "%se -e %se -e" % (b1, b2))
        for x, a in zip((6, 18), accords.split()):
            if a != "-":
                p.accord(t + x, a)
        t += 24
    p.basse(24 * 5 + 6, "B3s A3s G3s F#3s E3s")                    # la clarinette basse
    p.batterie(24 * 9 + 6, "g.g.gg", 3)
    p.fin = 24 * 10
    p.accord(24 * 10 - 3, "-")
    ho_ho_ho(p, 24 * 10, [50, 48, 43], 9)
    return p


# --- 2. Vive le vent (J. Pierpont, 1857) : 200 à la noire --------------------------------------------
BASSES = {"G": "G2q D3q G2q D3q", "C": "C3q G2q C3q G2q", "A": "A2q E3q A2q E3q", "E": "E2q B2q E3q B2q", "D": "D3q A2q D3q A2q"}


def vive_le_vent():
    p = Partie("VIVE LE VENT", 300)
    p.regle(0, son=PINCE, basse="courte", accord="plaque", force=24, porte=230)
    image(p, 0, "hiver", "bras")
    page(p, 0, "^VIVE LE VENT|~J. PIERPONT, 1857||_LE PERE NOEL AUX PLATINES")
    image(p, 48 * 3, v_traineau=1)
    page(p, 48 * 5, "^UNE PUCE, TROIS CANAUX|_MELODIE, BASSE, BATTERIE|ET ACCORDS EN ARPEGES :|~ON ENTEND QUATRE VOIX")
    image(p, 48 * 9, "minuit")
    page(p, 48 * 13, "^15625 POINTS PAR SECONDE|_SORTENT DU Z80, UN PAR UN,|SANS JAMAIS UN RETARD|~MEME PENDANT LA NEIGE")
    image(p, 48 * 17, "fete", "bras saut")
    p.batterie(0, "Cg T T t t t t"), p.basse(0, "D2q -q D2e D2e D2e D2e")
    t = 48
    p.melodie(t, "D4q B4q A4q G4q | D4h. D4e D4e | D4q B4q A4q G4q | E4w | E4q C5q B4q A4q | F#4w | D5q D5q C5q A4q | G4h B4q> D5q>")
    for m, a in enumerate("G G G C Am D7 D7 G".split()):
        p.basse(t, BASSES[a[0]] if m < 7 else "G2q D3q G2e G2e G2e G2e")
        for b in range(4) if m < 7 else (0, 1):
            p.accord(t + 12 * b + 6, a)
        p.batterie(t, ("KgSgKgSg" if m != 3 else "KgSgK.SS") if m < 7 else "KgSg", 6)
        t += 48
    p.batterie(t - 24, "TTttSSSS", 3)
    # le refrain, au solo carré ; un ton plus haut la deuxième fois, au solo scie
    debut = "B4q B4q B4h | B4q B4q B4h | B4q D5q G4q. A4e | B4h. -q | C5q C5q C5q. C5e | C5q B4q B4q B4e B4e | "
    for son, dec, suite in (SOLO_CARRE, 0, "B4q A4q A4q B4q | B4h E5h"), (SOLO_SCIE, 2, "D5q> D5q> C5q> A4q> | G4h. -q"):
        p.regle(t, son=son)
        p.melodie(t, debut + suite, dec)
        p.rampe(t + 48 * 3, "molette", 0, 80, 30)
        p.regle(t + 48 * 4, molette=0)
        t += 48 * 8
    t -= 48 * 16
    for m, a in enumerate("G G G G C G A7 E7  A A A A D A E7 A".split()):
        x = t + 48 * m
        p.basse(x, BASSES[a[0]] if m < 15 else "A2q E3q A2q -q")
        for b in range(4) if m < 15 else (0, 1):
            p.accord(x + 12 * b + 6, a)
        p.batterie(x, {3: "KgSgK.SS", 7: "KgSgTTtt", 11: "KgSgK.SS", 14: "K.S.K.S.", 15: "KgSgC..."}.get(m, "KgSgKgSg"), 6)
        if m in (0, 8):
            p.batterie(x, "C")
    p.fin = t + 48 * 16
    return p


# --- 3. Carol of the Bells (Leontovytch, 1916) : les cloches, puis le dubstep ----------------------------
MOTIF = "Bb4q A4e Bb4e G4q"


def carol():
    p = Partie("CAROL OF THE BELLS", 320)
    m = 36                                    # une mesure
    p.regle(0, son=CLOCHE, basse="tenue", accord="nappe", force=26)
    image(p, 0, "nuit", "")
    page(p, 0, "^CAROL OF THE BELLS|~M. LEONTOVYTCH, 1916")
    page(p, m * 7, "||_ATTENTION AUX VOISINS...")
    image(p, m * 8, "minuit", "bras")
    p.batterie(0, "V")
    p.melodie(0, " | ".join([MOTIF] * 12), dec=12)
    p.basse(m * 4, "G3h. F3h. Eb3h. D3h.")
    p.regle(m * 8, basse="courte")
    for i, b in enumerate("G3 F3 Eb3 D3".split()):
        p.accord(m * (4 + i), "G5")
        p.basse(m * (8 + i), " ".join([b + "e"] * 6)), p.accord(m * (8 + i), "G5")
        p.batterie(m * (8 + i), "K.h.h.", 6) if i < 3 else p.batterie(m * 11, "SSSSSSSSSSSS", 3)
    # le son se renverse : la basse prend la grande voix, la voie A garde les cloches
    t = m * 12
    page(p, t, "^WOBBLE !|_UN LFO OUVRE ET FERME|LE FILTRE RESONANT|~EN MESURE")
    for i in range(8):
        image(p, t + m * i, ("neon", "laser")[i // 2 % 2], "bras saut penche eclair")
    p.accord(t, "-")
    p.regle(t, son=WOBBLE, basse="pizz", force=31)
    p.basse(t, " | ".join([MOTIF] * 8), dec=12)
    for i, (n, periodes) in enumerate([("G2", (320, 320)), ("G2", (160, 107)), ("Eb3", (320, 213)), ("Eb3", (160, 640)),
                                       ("C3", (320, 320)), ("C3", (107, 160)), ("D3", (213, 213)), ("D3", (160, 80))]):
        x = t + m * i
        p.regle(x, s_lfov=K.vitesse(periodes[0])), p.regle(x + 24, s_lfov=K.vitesse(periodes[1]))
        p.melodie(x, n + "h.")
        p.batterie(x, "K..h....h.K." if i % 2 == 0 else "S..h..h.g.hh" if i < 7 else "S..hS.S.SSSS", 3)
    # le deuxième thème, à la basse FM
    t += 8 * m
    p.regle(t, son=BASSE_FM, basse="pizz", accord="plaque", force=26)
    image(p, t, "acide", "bras saut")
    p.melodie(t, " | ".join(["D5q C5e D5e Bb4q"] * 3 + ["D5q C5e D5e Bb4e A4e"]), dec=-12)
    for i, (b, a) in enumerate([("G2", "Gm"), ("C3", "Cm"), ("Eb3", "Eb"), ("D3", "D")]):
        x = t + m * i
        p.basse(x, " ".join([b + "e"] * 6))
        for y in (6, 18, 30):
            p.accord(x + y, a)
        p.batterie(x, "K.hhS.hhK.hh" if i < 3 else "K.SSS.SSSSSS", 3)
    # la grande phrase, au solo scie
    t += 4 * m
    p.regle(t, son=SOLO_SCIE, porte=135)
    image(p, t, "laser", "bras"), image(p, t + 4 * m, "neon", "bras saut eclair")
    page(p, t, "^DEUX OSCILLATEURS|_ET UN FILTRE, RECALCULES|30 FOIS PAR SECONDE|~PAR UN Z80 A 4 MHZ")
    course = "D4e E4e F#4e G4e A4e Bb4e | C5e> D5e C5q Bb4q"
    p.melodie(t, "G5q G5e G5e F5e Eb5e | D5q D5e D5e C5e Bb4e | C5q C5e C5e D5e C5e | G4q G4e G4e G4q | " + course + " | " + course)
    for i, (b, a) in enumerate([("Eb3", "Eb"), ("G2", "Gm"), ("C3", "Cm"), ("G2", "Gm")] + 4 * [("D3", "D7")]):
        x = t + m * i
        p.basse(x, " ".join([b + "e"] * 6))
        for y in (6, 18, 30):
            p.accord(x + y, a)
        p.batterie(x, "K.h.S.h.S.h." if i < 7 else "KKSSKKSSTTtt", 3)
        if i % 4 == 0:
            p.batterie(x, "C")
    # tout s'arrête, une cloche reste
    t += 8 * m
    p.regle(t, son=CLOCHE, force=31, porte=0)
    image(p, t, "nuit", "")
    p.melodie(t, MOTIF + " | " + MOTIF + " | G4h.", dec=12)
    p.basse(t, "G2q -h | G2q -h | G2h."), p.accord(t, "-"), p.batterie(t, "C"), p.batterie(t + 2 * m, "C")
    p.fin = t + 3 * m
    return p


# --- 4. Douce nuit (F. X. Gruber, 1818) ---------------------------------------------------------------------
def douce_nuit():
    p = Partie("DOUCE NUIT", 760)
    m = 36
    p.regle(0, son=VOIX, basse="tenue", accord="harpe", force=22)
    image(p, 0, "bougie", "")
    page(p, 0, "^DOUCE NUIT|~F. X. GRUBER, 1818")
    image(p, m * 2, v_traineau=1)
    page(p, m * 4, "^LA VOIX, LE CHOEUR,|LA FLUTE, LES CORDES :|_AUCUN ENREGISTREMENT,|~SEULEMENT DES FORMULES")
    image(p, m * 9, "aurore")
    p.batterie(0, "V")
    deux = "G4e. A4s G4e E4q."
    trois = "A4q A4e C5e. B4s A4e | " + deux
    p.melodie(0, deux + "|" + deux + "| D5q D5e B4q. | C5q C5e G4q. |" + trois + "|" + trois + "| D5q D5e F5e. D5s B4e | C5q. E5q. |"
                 " C5e G4e E4e G4e. F4s D4e | C4h. -q")
    for i, son in ((2, CHOEUR), (4, FLUTE), (6, VOIX), (8, CORDES), (10, FLUTE), (11, NAPPE)):
        p.regle(m * i, son=son)
    p.rampe(m * 9 + 18, "molette", 0, 60, 16)
    p.regle(m * 10, molette=0)
    harpe = {"C": "C5e E5e G5e C6e G5e E5e", "G": "B4e D5e F5e G5e F5e D5e", "F": "C5e F5e A5e C6e A5e F5e"}
    for i, a in enumerate("C C G C F C F C G C".split()):
        p.second(m * i, harpe[a]), p.basse(m * i, {"C": "C3h.", "G": "G2h.", "F": "F2h."}[a])
    p.second(m * 10, "C5e E5e G5e B4e F5e D5e"), p.basse(m * 10, "G2h.")
    p.second(m * 11, "C5s E5s G5s C6s E6s G6s E6s C6s G5s E5s C5q -e"), p.basse(m * 11, "C3h. -q")
    p.fin = m * 12 + 12
    return p


# --- 5. Mon beau sapin (traditionnel) : au bal musette ------------------------------------------------------------
def sapin():
    p = Partie("MON BEAU SAPIN", 312)
    m = 36
    p.regle(0, son=ORGUE, basse="pizz", accord="plaque", force=26, molette=40, porte=135)
    image(p, 0, "bal", "bras valse")
    page(p, 0, "^MON BEAU SAPIN|~AIR TRADITIONNEL||_AU BAL MUSETTE")
    image(p, 18 + 8 * m, "fete")
    page(p, 18 + 8 * m, "^UN CLAVIER MIDI ?|_JOUE : LA MELODIE|T'APPARTIENT,|~LE GROUPE ACCOMPAGNE")
    p.batterie(0, "S.S.SS", 3)
    a1 = "G4e. G4s G4q A4q | B4e. B4s B4q. B4e | A4e B4e C5q F#4q | A4q G4q -e D4e"
    # la reprise tourne autour de chaque note, comme à l'accordéon
    a2 = "G4s A4s G4s F#4s G4q A4q | B4s C5s B4s A4s B4q. B4e | A4s B4s C5s B4s C5q F#4q | A4s B4s A4s G4s G4q -e "
    b = "D5e B4e E5q. D5e | D5e C5e C5q. C5e | C5e A4e D5q. C5e | C5e B4e B4q -e D4e"
    p.melodie(12, " | ".join(["D4e", a1, a2 + "D5e", b, a2 + "G5e"]))
    t = 18
    p.regle(t + 8 * m - 6, son=CORDES), p.regle(t + 12 * m - 6, son=ORGUE)
    graves = {"G": "G2 D3", "A": "A2 E3", "D": "D3 A2", "C": "C3 G2"}
    a = ["G G", "G G", "Am D7", "D7 G"]
    for i, ac in enumerate(a + a + ["G C", "D7 D7", "D7 D7", "G G"] + a):
        x, (u, v) = t + m * i, ac.split()
        p.basse(x, graves[u[0]].split()[i % 2] + "q"), p.accord(x + 12, v if ac != "Am D7" else "Am"), p.accord(x + 24, v)
        p.batterie(x, "K...h...h...", 3)
    p.batterie(t + m * 7, "K...SSSSSSSS", 3), p.batterie(t + m * 15, "K...S...C", 3)
    p.fin = t + m * 16
    return p


# --- 6. Nos Galan / Deck the Halls (traditionnel gallois) : la rave --------------------------------------------------
def acide():
    p = Partie("DECK THE HALLS", 414)
    m = 48
    p.regle(0, son=ACIDE, basse="chant", accord="plaque", force=20, resonance=100, coupure=20, volume=100)
    p.regle(1, s_gliss=K.vitesse(2 * 128))
    image(p, 0, "acide", "bras")
    page(p, 0, "^DECK THE HALLS|~TRADITIONNEL GALLOIS||_A LA RAVE DU POLE NORD")
    image(p, m * 2, "acide", "bras saut")
    image(p, m * 6, "aurore")
    page(p, m * 6, "^16 SONS|_2 OSCILLATEURS, 1 FILTRE|2 ENVELOPPES, 1 LFO|~ET 0 CARTE SON")
    image(p, m * 10, "laser", "bras")
    page(p, m * 12, "_TOUT TIENT EN 128 KO :|LE SYNTHE, LES ONDES,|LA DEMO ET LE PERE NOEL")
    for i in range(4):
        image(p, m * (14 + i), ("neon", "acide")[i % 2], "bras saut eclair" + " penche" * (i == 3))
    # au milieu, la basse sub prend le relais
    p.regle(m * 10, son=BASSE_SUB), p.regle(m * 13, son=ACIDE), p.regle(m * 13 + 1, s_gliss=K.vitesse(2 * 128))
    # le motif : fondamentale, octave, quinte ; les accents ouvrent le filtre
    pas = [0, 0, 12, 0, 7, 0, 12, 0, 0, 12, 0, 0, 7, 12, 0, 10]
    accents = {0, 2, 6, 9, 13, 15}
    a = "C5q. Bb4e A4q G4q | F4q G4q A4q F4q | G4e A4e Bb4e G4e A4q. G4e | F4q E4q F4h"
    b = "G4q. A4e Bb4q G4q | A4q. Bb4e C5q G4q | A4e B4e C5q D5e E5e F5q | E5q D5q C5h"
    racines = {"F": 41, "C": 36, "Bb": 46}
    for i, r in enumerate("F F  F F C F  F F C F  C F F C  F F C F".split()):
        x = m * i
        for k in range(16):
            p.met(x + 3 * k, "m", racines[r] + pas[k] | (128 if k in accents else 0))
        p.batterie(x, "K..oK..oK..oK..o" if i < 2 else "K.hoS.hoK.hoS.ho", 3)
        for y in (6, 30) if i > 1 else ():
            p.accord(x + y, {"F": "F", "C": "C7"}[r])
    p.batterie(m, "K..oK..oSSSSSSSS", 3), p.batterie(m * 9, "K.hoS.hoK.SSSSSS", 3)
    p.batterie(m * 13, "K.hoS.hoSSSSTTtt", 3), p.batterie(m * 17, "K.K.S.S.SSSSSSSS", 3)
    p.batterie(m * 10, "C")
    p.rampe(0, "coupure", 20, 70, m * 2)
    p.rampe(m * 2, "coupure", 40, 100, m * 8)
    p.rampe(m * 10, "coupure", 100, 30, m * 3)
    p.rampe(m * 14, "coupure", 50, 127, m * 4)
    p.basse(m * 2, " | ".join([a, a, b, a]), dec=12)
    p.fin = m * 18
    return p


# --- 7. We Wish You a Merry Christmas (traditionnel anglais) : le grand final ------------------------------------------
COUPLET = "G4q G4e A4e G4e F#4e | E4q E4q E4q | A4q A4e B4e A4e G4e | F#4q D4q D4q | B4q B4e C5e B4e A4e | G4q E4q D4e D4e | E4q A4q F#4q"


def voeux():
    p = Partie("WE WISH YOU A MERRY CHRISTMAS", 292)
    m = 36
    p.regle(0, son=QUINTE, basse="courte", accord="plaque", force=26, porte=240)
    image(p, 0, "fete", "bras", v_traineau=1)
    page(p, 0, "^WE WISH YOU|A MERRY CHRISTMAS|~TRADITIONNEL ANGLAIS|_TOUT LE MONDE ENSEMBLE !")
    p.batterie(0, "C...SSSS", 3)
    p.melodie(12, "D4q " + COUPLET + " | G4h D4q")
    t = 24

    def groupe(t, accords, dec=0):
        noms = "C C# D Eb E F F# G Ab A Bb B".split()
        for i, ac in enumerate(accords.split()):
            parts = ac.split("/")
            for k, x in enumerate((0, 12, 24)):
                u = parts[min(len(parts) - 1, k * len(parts) // 3)]
                racine = u.rstrip("m7")
                rang = (noms.index(racine) + dec) % 12
                p.accord(t + m * i + x + 6, noms[rang] + u[len(racine):])
                if k != 1 or len(parts) > 1:
                    p.met(t + m * i + x, "b", 36 + (rang + (7 if k == 2 and len(parts) == 1 else 0)) % 12)
            p.batterie(t + m * i, "K.h.S.h.S.hh" if i % 8 < 7 else "K.h.S.SSTTtt", 3)

    groupe(t, "G C A7 D7 B7 Em C/D7 G")
    # « good tidings » : le son Accord plaque les harmonies, la voie A chante
    t += 8 * m
    image(p, t, "hiver")
    p.regle(t, son=ACCORD, basse="chant", accord="plaque", porte=170)
    p.basse(t, "G4q G4q G4q | F#4h F#4q | G4q F#4q E4q | D4h A4q | B4q A4e A4e G4q | D5q D4q D4e D4e | E4q A4q F#4q | G4h -q", dec=12)
    for i, ac in enumerate("G D A D G D C G".split()):
        for x in (0, 12, 24):
            p.met(t + m * i + x, "m", {"G": 67, "D": 62, "A": 69, "C": 60}[ac if i != 6 or x == 0 else "D"])
        p.batterie(t + m * i, "K.g.S.g.S.g." if i < 7 else "K.S.SSSSTTtt", 3)
    # un ton plus haut, tout le monde ensemble
    t += 8 * m
    p.regle(t - 12, son=SOLO_SCIE), p.regle(t, basse="courte")
    image(p, t, "fete", "bras saut", v_traineau=1)
    page(p, t, "^GOOD TIDINGS WE BRING|_TO YOU AND YOUR KIN")
    p.melodie(t - 12, "D4q> " + COUPLET, dec=2)
    groupe(t, "G C A7 D7 B7 Em C/D7", dec=2)
    p.batterie(t, "C"), p.batterie(t + 4 * m, "C"), p.batterie(t + 6 * m, "K.SSS.SSSSSS", 3)
    p.fin = t + 7 * m
    return p


def final():
    p = Partie("JOYEUX NOEL !", 440)
    p.regle(0, son=ACCORD, basse="tenue", accord="nappe", force=31, porte=0)
    image(p, 0, "minuit", "bras")
    page(p, 0, "^JOYEUX NOEL !|~MERRY CHRISTMAS !|_FELIZ NAVIDAD !|^ET BONNE ANNEE 2027 !")
    p.melodie(0, "A4h. -q A4s -s A4s -s")
    p.basse(0, "A2h. -q A2s -s A2s -s"), p.accord(0, "A"), p.accord(36, "-")
    p.batterie(0, "C"), p.batterie(36, "SSSSK.K.C", 3)
    t = ho_ho_ho(p, 66, [50, 48, 43], 10)
    p.regle(t, son=CLOCHE)
    p.melodie(t + 2, "A4s C#5s E5s A5s C#6h")
    p.batterie(t + 20, "V")
    image(p, t + 4, v_rideau=1)
    p.fin = t + 60
    return p


AIRS = [fee_dragee(), vive_le_vent(), carol(), douce_nuit(), sapin(), acide(), voeux(), final()]


# --- relecture --------------------------------------------------------------------------------------------------------
NOMS = "C C# D Eb E F F# G Ab A Bb B".split()


def nom(n):
    return NOMS[n % 12] + str(n // 12 - 1)


def relire(p):
    import partition as P
    sortes = list(P.SORTES.values())
    accord, basse, frottements = None, None, 0
    ligne = []
    for t in sorted(p.ev):
        e = p.ev[t]
        if "a" in e:
            v = e["a"]
            accord = None if not v else [P.ACCORD_0 + (v >> 3) + i for i in sortes[v & 7]]
        if "b" in e:
            basse = e["b"] or None
        ici = "%5d " % t
        ici += "%-6s" % ("." if "m" not in e else nom(e["m"] & 127) + ">" * (e["m"] >> 7) if e["m"] else "-")
        ici += "%-5s" % ("." if "b" not in e else nom(e["b"]) if e["b"] else "-")
        ici += "%-3s" % e.get("d", ".")
        ici += "%-14s" % ("." if "a" not in e else "/".join(nom(x) for x in accord[:3]) if accord else "-")
        if e.get("m") and (accord or basse):
            c = {x % 12 for x in accord or []} | ({basse % 12} if basse else set())
            n = (e["m"] & 127) % 12
            if accord and n not in c and any((n - x) % 12 in (1, 11) for x in c):
                ici += "  <- frotte"
                frottements += 1
        if "r" in e:
            ici += "  " + " ".join("%s=%s" % x for x in e["r"].items())
        ligne.append(ici)
    return ligne, frottements


if __name__ == "__main__":
    choix = [int(a) for a in sys.argv[1:]] or range(len(AIRS))
    total = 0
    for k in choix:
        p = AIRS[k]
        l, f = relire(p)
        d = p.fin * p.noire / 12000
        total += d
        print("=== %d. %s : %.1f s, %d étapes, %d frottements" % (k, p.nom, d, len(l), f))
        if len(sys.argv) > 1:
            print("\n".join(l))
    print("durée totale : %.1f s" % total)
