"""visuel_noel.py : ce qui bouge dans la démo de Noël (tools/gen_noel.py l'assemble).

De petits travaux, faits à tour de rôle entre deux ondes :
    la neige     32 flocons ; chacun garde l'octet qu'il cache et le remet en partant
    l'onde       celle qui joue, en 24 tirets, sur le moniteur
    le texte     une lettre à la fois : le panneau, et le nom du son
    le traîneau  il traverse le ciel, colonne par colonne
    le décor     encres, rideau
Une frappe de batterie passe devant : les lumières changent, les bras se lèvent, l'image saute.

Et le programme ordinaire (sans noyau, la puce est muette) qui mène du synthé à la
démo et retour.
"""
import hashlib
import os
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dessin  # noqa: E402
import image_noel as I  # noqa: E402
import ondes as O  # noqa: E402
import partition as P  # noqa: E402
import serre  # noqa: E402
import sons as S  # noqa: E402
from gen_screen import pack_pair  # noqa: E402

# --- la mémoire -----------------------------------------------------------------------------
T_VIS, T_PAL, T_COL = 0x42, 0x43, 0x44        # pages : petites tables ; palettes et bras ; traîneau, puis les variables
VIVE, TRACE, NEIGE = 0x3F, 0x10, 0x70         # page libre du moteur : les tirets de l'onde, les flocons
FLOCONS = 32
ONDE, PAS, TOUCHES = 0x3D, 0xAC, 0xB340       # (gen_moteur.py, gen_ecran.py)
V_ENCRES, V_COLONNES, V_COUP, V_SAUTS, V_MUET = 64, 112, 144, 150, 224      # dans la page T_VIS
P_BRAS = 160                                  # dans la page T_PAL, après dix palettes
TROUS = {T_VIS: ((32, 64), (158, 224)), T_PAL: ((224, 256),)}      # où ranger de petites listes
ETAT_ICI = T_COL << 8 | 8 * (I.TRAINEAU[1] + 1)
VIDE = 0xC7D2                                 # 48 octets hors de l'image, après la dernière rangée


def ecran(octet, ligne):
    return 0xC000 + (ligne & 7) * 0x800 + (ligne >> 3) * 80 + octet


def deux(encre, autre=None):
    return pack_pair(encre, encre if autre is None else autre)


# --- les couleurs -----------------------------------------------------------------------------
PUCE_VIDEO = [20, 4, 21, 28, 24, 29, 12, 5, 13, 22, 6, 23, 30, 0, 31, 14, 7, 15, 18, 2, 19, 26, 25, 27, 10, 3, 11]


def couleur(n):
    """Couleur du firmware -> valeur pour le circuit vidéo."""
    return 0x40 | PUCE_VIDEO[n]


# ciel noir blanc rouge | sombre peau sapin vert | jaune bleuté lumières A, B | (coup) éclair - gris
PALETTES = dict(
    nuit=[1, 0, 26, 6, 3, 16, 9, 18, 24, 14, 23, 17, 0, 2, 0, 13],
    hiver=[11, 0, 26, 6, 3, 16, 9, 18, 24, 23, 24, 6, 0, 20, 0, 13],
    minuit=[1, 0, 26, 6, 3, 16, 9, 18, 24, 14, 25, 7, 0, 2, 0, 13],
    neon=[0, 0, 26, 8, 4, 17, 10, 19, 20, 5, 18, 8, 0, 4, 0, 1],
    laser=[4, 0, 26, 7, 1, 25, 5, 21, 24, 8, 20, 24, 0, 5, 0, 10],
    bougie=[1, 0, 25, 6, 3, 16, 9, 21, 24, 15, 24, 15, 0, 2, 0, 12],
    bal=[4, 0, 26, 6, 3, 16, 9, 18, 24, 17, 24, 20, 0, 5, 0, 13],
    acide=[5, 0, 26, 6, 3, 16, 9, 18, 24, 20, 21, 8, 0, 8, 0, 4],
    aurore=[10, 0, 26, 6, 3, 16, 9, 18, 24, 20, 25, 8, 0, 19, 0, 13],
    fete=[3, 0, 26, 6, 4, 16, 9, 18, 24, 25, 24, 26, 0, 6, 0, 12],
)
RANG_PAL = {n: i for i, n in enumerate(PALETTES)}
COUP = [3, 6, 15, 24, 26]                     # la grosse caisse, de plus en plus fort
ECLAIR, REPOS = 13, 12                        # la couleur du ciel sur une frappe ; ensuite, au moins 11 x 33 ms sans éclair
CHOC = dict(bras=1, saut=2, penche=4, eclair=16, valse=32)       # ce que fait une frappe (v_choc)
SAUTS = [41, 1, 40, 39]                       # l'image, décalée d'autant de caractères

# --- le texte -----------------------------------------------------------------------------------
LETTRES = " ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-!',./:?"
COULEURS = {"^": 0, "~": 1, "_": 2}           # jaune, vert, blanc
LARGEUR, HAUTEUR = I.PANNEAU[2] // 2, I.PANNEAU[3] // 8
LARGEUR_NOM = I.ECRAN[2] // 2


def coder(texte, largeur, hauteur=1, centre=False):
    """« ^TITRE|_LIGNE » -> des octets : lettre (0 à 44), couleur (64 à 66), 96 + n - 1 : n espaces."""
    lignes = texte.split("|")
    assert len(lignes) <= hauteur, texte
    cases, encre = [], None
    for l in lignes + [""] * (hauteur - len(lignes)):
        n = sum(c not in COULEURS for c in l)
        assert n <= largeur, "trop long (%d) : %s" % (n, l)
        gauche = (largeur - n) // 2 if centre else 0
        cases += [(" ", encre)] * gauche
        for c in l:
            if c in COULEURS:
                encre = COULEURS[c]
            else:
                cases.append((c, encre))
        cases += [(" ", encre)] * (largeur - n - gauche)
    r, vue, k = [], None, 0
    while k < len(cases):
        c, e = cases[k]
        n = 0
        while k + n < len(cases) and cases[k + n][0] == " " and n < 32:
            n += 1
        if n > 1:
            r.append(96 + n - 1)
            k += n
            continue
        if c != " " and e != vue:
            r.append(64 + (e or 0))
            vue = e
        r.append(LETTRES.index(c))
        k += 1
    return r


def sans_accent(nom):
    return unicodedata.normalize("NFD", nom.replace("œ", "oe")).encode("ascii", "ignore").decode().upper()


NOMS = ["_" + sans_accent(s["nom"]) for s in S.SONS] + ["^A TOI !"]


# --- les travaux (voir tools/tranches.py pour l'écriture) ------------------------------------------
UN_FLOCON = """
          ld e,(hl) : inc l : ld d,(hl) : inc l : ld a,(hl) : ld (de),a      ; ce qu'il cachait
          ld a,d : add a,%d : ld d,a                                         ; il descend
          .court c
            ld a,e : add a,80 : ld e,a : ld a,d : adc a,#C0 : ld d,a
          .fin
          ld a,(de) : cp #%02X
          .court z                                                           ; posé sur la neige : il repart d'en haut
            inc l : ld e,(hl) : dec l : ld d,#C1 : ld a,(de)
          .fin
          ld (hl),a : and #%02X : or #%02X : ld (de),a
          dec l : ld (hl),d : dec l : ld (hl),e : inc l : inc l : inc l : inc l
"""


def flocon(lignes, encre, droite):
    return UN_FLOCON % (8 * lignes, deux(I.BLANC), 0xAA if droite else 0x55, deux(0, encre) if droite else deux(encre, 0))


# huit flocons : quatre près (blancs, deux lignes à la fois), quatre loin (bleutés, une ligne)
TOMBE = """
        ld a,(ne_ici) : ld l,a : ld h,#%02X : ld c,4
        .boucle 4
""" % VIVE + flocon(2, I.BLANC, 0) + flocon(1, I.BLEUTE, 1) + """
          dec c
        .jusqua z
        ld a,l : cp %d
        .court z
          ld a,%d
        .fin
        ld (ne_ici),a
""" % (NEIGE + 4 * FLOCONS, NEIGE)

# huit tirets de l'onde qui joue ; SP parcourt la liste (adresse, 2 octets libres : un noyau appelé y écrit)
TIRETS = """
        ld a,(on_col) : or a
        .si z                                    ; un nouveau tour : combien de points par tiret ?
          ld a,(m_debj) : ld b,a : ld a,(m_fin) : sub b : ld e,a : ld d,#%02X : ld a,(de) : ld c,a : set 7,e : ld a,(de) : ld b,a
          sla c : rl b : ld (on_pas),bc : ld hl,0 : ld (on_pos),hl
        .fin
        ld hl,(on_pos) : ld a,(m_debj) : add a,h : ld h,a : push hl : pop ix : ld de,(on_pas)
        ld a,(on_col) : ld c,a : ld b,0 : add a,a : add a,a : add a,%d : ld l,a : ld h,#%02X : ld sp,hl
        .boucle 8
          ld a,ixh : ld l,a : ld h,#%02X : ld a,(hl) : add ix,de
          add a,a : ld l,a : ld h,#%02X : ld a,(hl) : inc l : ld h,(hl) : ld l,a : add hl,bc : inc c
          ex (sp),hl : ld (hl),#%02X : set 3,h : ld (hl),#%02X
          .place 7
          pop hl : inc sp : inc sp
          ld (hl),#%02X : set 3,h : ld (hl),#%02X
          ld a,c : and 7
        .jusqua z
        ld sp,#C000
        ld a,c : cp %d
        .court z
          xor a
        .fin
        ld (on_col),a
        push ix : pop hl : ld a,(m_debj) : ld e,a : ld a,h : sub e : ld h,a : ld (on_pos),hl
""" % (PAS, TRACE, VIVE, ONDE, T_VIS, deux(I.NOIR), deux(I.NOIR), deux(I.VERT), deux(I.VERT), I.ECRAN[2])

# A = la lettre, DE = sa place, IXL = son encre
LETTRE = """
        ld l,a : ld h,0 : add hl,hl : add hl,hl : ld bc,police : add hl,bc : ld b,h : ld c,l : ld h,#%02X : ld ixh,4
        .boucle 4
          ld a,(bc) : and 15 : add a,ixl : ld l,a : ld a,(hl) : ld (de),a : inc l : inc e : ld a,(hl) : ld (de),a : dec e
          ld a,d : add a,8 : ld d,a
          ld a,(bc) : inc bc : rrca : rrca : rrca : rrca : and 15 : add a,ixl : ld l,a : ld a,(hl) : ld (de),a : inc l : inc e
          ld a,(hl) : ld (de),a : dec e : ld a,d : add a,8 : ld d,a : dec ixh
        .jusqua z
""" % T_VIS

# IY = un texte en route : cases restantes, espaces dus, colonnes de la ligne, largeur, lecture, place, encre
ECRIT = """
        ld a,(iy+0) : or a
        .si nz
          dec a : ld (iy+0),a : ld a,(iy+1) : or a
          .si nz                                 ; dans une suite d'espaces
            dec a : ld (iy+1),a : xor a
          .sinon
            ld l,(iy+4) : ld h,(iy+5) : ld a,(hl) : inc hl : cp 64
            .si nc
              cp 96
              .si nc
                sub 96 : ld (iy+1),a : xor a
              .sinon                             ; une couleur, puis une lettre
                and 3 : rrca : rrca : rrca : rrca : add a,%d : ld (iy+8),a : ld a,(hl) : inc hl
              .fin
            .fin
            ld (iy+4),l : ld (iy+5),h
          .fin
          ld b,a : ld a,(iy+8) : ld ixl,a : ld a,b : ld e,(iy+6) : ld d,(iy+7)
          .appel v_lettre
          ld l,(iy+6) : ld h,(iy+7) : inc hl : inc hl : dec (iy+2)
          .court z                               ; la ligne suivante
            ld a,(iy+3) : ld (iy+2),a : ld de,%d : add hl,de
          .fin
          ld (iy+6),l : ld (iy+7),h
        .fin
""" % (V_ENCRES, 80 - 2 * LARGEUR)

PANNEAU = """
        ld a,(v_page) : or a
        .si nz                                   ; une nouvelle page
          ld l,a : xor a : ld (v_page),a : ld h,a : add hl,hl : ld de,pages-2 : add hl,de : ld e,(hl) : inc hl : ld d,(hl)
          ld (tx_p+4),de : ld hl,#%04X : ld (tx_p+6),hl : ld hl,%d : ld (tx_p),hl : ld hl,%d : ld (tx_p+2),hl
        .fin
        ld iy,tx_p
        .appel v_texte
        .appel v_texte
""" % (ecran(I.PANNEAU[0], I.PANNEAU[1]), LARGEUR * HAUTEUR, LARGEUR * 257)

NOM = """
        ld a,(jam) : or a : ld a,(son)
        .court nz                                ; quelqu'un joue sur le clavier
          ld a,16
        .fin
        ld hl,no_vu : cp (hl)
        .si nz                                   ; le son a changé : son nom, sur le moniteur
          ld (hl),a : ld e,a : ld d,0 : ld hl,noms_ou : add hl,de : ld e,(hl) : ld hl,noms : add hl,de : ld (tx_m+4),hl
          ld hl,#%04X : ld (tx_m+6),hl : ld hl,%d : ld (tx_m),hl : ld hl,%d : ld (tx_m+2),hl
        .fin
        ld iy,tx_m
        .appel v_texte
""" % (ecran(I.ECRAN[0], I.ECRAN[1]), LARGEUR_NOM, LARGEUR_NOM * 257)

# six colonnes du traîneau
CIEL_3 = ecran(0, 8 * I.TRAINEAU[0])
GLISSE = """
        ld a,(v_traineau) : or a
        .si nz                                   ; il entre par la droite
          xor a : ld (v_traineau),a : ld (tr_k),a : ld hl,#5001 : ld (tr_oui),hl
        .fin
        ld a,(tr_oui) : or a
        .si nz
          ld a,(tr_k) : add a,a : add a,a : add a,a : ld e,a : ld d,#%02X : ld ixl,6
          .boucle 6
            ld a,(tr_k) : ld l,a : inc a : ld (tr_k),a : ld a,(tr_x) : add a,l : cp 80
            .si c
              add a,#%02X : ld l,a : ld a,0 : adc a,#%02X : ld h,a
""" % (T_COL, CIEL_3 & 255, CIEL_3 >> 8) + """
              ld a,(de) : ld (hl),a : inc e : ld a,h : add a,8 : ld h,a""" * 7 + """
              ld a,(de) : ld (hl),a : ld a,e : sub 7 : ld e,a
            .fin
            ld a,e : add a,8 : ld e,a : dec ixl
          .jusqua z
          ld a,(tr_k) : cp %d
          .si z
            xor a : ld (tr_k),a : ld a,(tr_x) : dec a : ld (tr_x),a : cp %d
            .court z                             ; il est sorti
              xor a : ld (tr_oui),a
            .fin
          .fin
        .fin
""" % (I.TRAINEAU[1] + 1, 255 - I.TRAINEAU[1])

# le ciel, les lumières, ce qui bat, les rires ; ensuite D = la palette, B = #7F
LUMIERES = """
        ld a,(v_pal) : add a,a : add a,a : add a,a : add a,a : ld d,a : ld hl,eclat : or (hl) : ld l,a : ld h,#%02X
        ld a,(hl) : ld ixl,a : ld bc,#7F00 : out (c),c : out (c),a : ld c,16 : out (c),c : out (c),a
        ld a,(lu_s) : or 10 : or d : ld l,a : ld a,(hl) : ld c,10 : out (c),c : out (c),a
        ld a,l : xor 1 : ld l,a : ld a,(hl) : inc c : out (c),c : out (c),a
        ld a,(co_n) : add a,%d : ld l,a : ld h,#%02X : ld a,(hl) : inc c : out (c),c : out (c),a
        ld a,(v_ho) : ld l,a : ld a,ixl : rr l
        .court c
          ld a,#%02X
        .fin
        inc c : out (c),c : out (c),a : ld a,ixl : rr l
        .court c
          ld a,#%02X
        .fin
        inc c : out (c),c : out (c),a
""" % (T_PAL, V_COUP, T_VIS, couleur(26), couleur(26))

DECOR = """
        xor a : ld (eclat),a : ld a,(co_n) : or a
        .court nz
          dec a : ld (co_n),a
        .fin
        .appel v_lumieres
        ld a,(en_k) : ld h,#%02X : ld ixl,4        ; quatre encres de plus vers la palette voulue
        .boucle 4
          inc a : and 15 : cp 10
          .court z
            ld a,15
          .fin
          ld c,a : or d : ld l,a : ld a,(hl) : out (c),c : out (c),a : ld a,c : dec ixl
        .jusqua z
        ld (en_k),a
        ld bc,#BC0C : out (c),c : ld bc,#BD30 : out (c),c : ld bc,#BC0D : out (c),c : inc b : ld a,(decal) : out (c),a     ; l'image en place
        ld bc,#BC01 : out (c),c : ld bc,#BD28 : out (c),c
        ld hl,rid_n : ld bc,#BC06 : out (c),c : inc b : ld a,(hl) : out (c),a
        ld a,(v_rideau) : cp (hl)
        .si nz                                   ; le rideau s'ouvre ou se ferme
          .court c
            dec (hl)
          .sinon
            inc (hl)
          .fin
        .fin
        ld hl,travaux : ld (a_faire),hl          ; et tout recommence
""" % T_PAL

GROSSE, CLAIRE = (P.OU_FRAPPES + 2 * P.RANG_FRAPPE[c] for c in "KS")
RYTHME = """
        ld a,(v_choc) : ld iyl,a : ld a,(frappe) : cp %d
        .si z                                    ; la grosse caisse
          ld a,4 : ld (co_n),a : ld a,iyl : and %d
          .si nz                                 ; un bras se lève, l'autre descend
            ld a,(br_n) : or a
            .court z
              ld a,8 : ld (br_n),a : ld a,(br_s) : xor 32 : ld (br_s),a
            .fin
          .fin
          ld a,iyl : and %d
          .si nz                                 ; le ciel s'éclaire, jusqu'au prochain décor : jamais plus de trois fois par seconde
            ld a,(horloge+1) : ld b,a : ld hl,ec_t : sub (hl) : cp %d
            .court nc
              ld (hl),b : ld a,%d
            .sinon
              xor a
            .fin
          .fin
          ld (eclat),a
          ld a,iyl : and %d : rlca : rlca : rlca : ld (decal),a      ; la valse : un pas de côté
          ld a,iyl : and %d
          .si nz                                 ; l'image saute
            ld hl,sa_n : inc (hl) : ld a,(hl) : and 3 : add a,a : add a,%d : ld l,a : ld h,#%02X
            ld bc,#BC0C : out (c),c : inc b : ld a,(hl) : out (c),a : inc l : ld bc,#BC0D : out (c),c : inc b : ld a,(hl) : out (c),a
            ld bc,#BC06 : out (c),c : ld bc,#BD18 : out (c),c        ; une rangée de moins, sinon le haut reviendrait en bas ;
            ld a,(rid_n) : cp 25                                     ;   le prochain décor la laisse cachée, le suivant la rend
            .court z
              dec a
            .fin
            ld (rid_n),a
          .sinon
            ld bc,#BC0D : out (c),c : inc b : ld a,(decal) : out (c),a
          .fin
        .sinon
          cp %d
          .si z
            ld a,iyl : and %d
            .si nz                               ; la caisse claire : l'image penche
              ld bc,#BC01 : out (c),c : ld bc,#BD27 : out (c),c
            .fin
          .fin
          xor a : ld (decal),a : ld a,(lu_s) : xor 1 : ld (lu_s),a
        .fin
        .appel v_lumieres
        ld a,(br_n) : or a
        .court z
          ld hl,liste_fin : ld (a_faire),hl
        .fin
""" % (GROSSE, CHOC["bras"], CHOC["eclair"], REPOS, ECLAIR, CHOC["valse"], CHOC["saut"], V_SAUTS, T_VIS, CLAIRE, CHOC["penche"])

# une rangée d'un bras : huit lignes de six octets
MONTE = """
        ld a,(br_n) : or a
        .si nz
          dec a : ld (br_n),a : xor 7 : add a,a : add a,a : ld hl,br_s : add a,(hl) : add a,%d
          ld l,a : ld h,#%02X : ld e,(hl) : inc l : ld d,(hl) : inc l : ld a,(hl) : inc l : ld h,(hl) : ld l,a : ld bc,#08FF
          .boucle 8
            ldi : ldi : ldi : ldi : ldi : ldi
            ld a,l : sub 6 : ld l,a : ld a,h : add a,8 : ld h,a : ld a,e : sub 6 : ld e,a : ld a,d : add a,8 : ld d,a : dec b
          .jusqua z
        .fin
""" % (P_BRAS, T_PAL)

REPREND = """
        ld hl,(a_suite) : ld (a_faire),hl : ld hl,0 : ld (a_suite),hl
"""

# dans la partition, une frappe (A) passe devant les autres travaux
DECLENCHE = """
          ld (frappe),a : push hl : ld a,(a_suite+1) : or a
          .court z
            ld hl,(a_faire) : ld (a_suite),hl
          .fin
          ld hl,liste_frappe : ld (a_faire),hl : pop hl : ld a,(frappe)
"""

SOUS = (("v_lettre", LETTRE), ("v_texte", ECRIT), ("v_lumieres", LUMIERES))
TRAVAUX = dict(j_neige=TOMBE, j_onde=TIRETS, j_texte=PANNEAU, j_nom=NOM, j_traineau=GLISSE, j_decor=DECOR, j_rythme=RYTHME, j_bras=MONTE,
               j_reprend=REPREND)
TOUR = ("j_clavier j_neige j_onde j_texte j_neige j_onde j_nom j_traineau j_neige j_onde j_texte j_neige j_traineau j_decor").split()

VARIABLES = """
v_page:   db 0                  ; ce que la partition demande à l'image : une page de texte,
v_pal:    db 0                  ;   une palette,
v_choc:   db 0                  ;   l'effet d'une frappe,
v_ho:     db 0                  ;   les rires (1, 2),
v_rideau: db 25                 ;   les rangées visibles,
v_traineau: db 0                ;   le traîneau
"""

ETAT = """
frappe:   db 0                  ; la dernière frappe
a_suite:  dw 0                  ; où reprendre après elle
co_n:     db 0                  ; ce qui bat : 0 à 4
eclat:    db 0                  ; l'éclair : 0, ou sa place dans la palette
ec_t:     db 0                  ; quand il est parti
lu_s:     db 0                  ; les lumières : 0 ou 1
en_k:     db 0                  ; la dernière encre envoyée
decal:    db 0                  ; l'image, décalée d'autant
sa_n:     db 0
rid_n:    db 0
br_n:     db 0                  ; rangées de bras à copier
br_s:     db 0                  ; le bras qui se lève : 0 ou 32
ne_ici:   db 0
on_col:   db 0
on_pas:   dw 0
on_pos:   dw 0
no_vu:    db 0
tr_oui:   db 0
tr_x:     db 0
tr_k:     db 0
tx_p:     ds 9
tx_m:     ds 9
"""
INITIAL = {"rid_n": 1, "ne_ici": NEIGE, "no_vu": 255, "tx_p+8": V_ENCRES, "tx_m+8": V_ENCRES}      # (le reste : zéro)


# --- les tables -------------------------------------------------------------------------------------
def hauteur(n):
    """Un niveau de la puce -> la ligne de son tiret, sous le nom du son."""
    _, y, _, h = I.ECRAN
    rangs = (h - 8) // 2
    return y + 8 + 2 * (rangs - 1 - int(round(float(O.DAC[n]) * (rangs - 1))))


def colonnes(mem):
    """32 colonnes pour les flocons (un près, un loin, un près...) : celles d'où l'on tombe assez longtemps, sauf derrière les bras."""
    bras = {o + k for o in I.BRAS for k in range(I.GANT[0])}

    def chute(x, pas):
        y = 32
        while mem[ecran(x, y) - 0xC000] != deux(I.BLANC):
            y += pas
            assert y < 200, x
        return y
    bonnes = [x for x in range(80) if x not in bras and min(chute(x, 2), chute(x, 1)) >= 56]
    o, y, n, _ = I.ECRAN                      # (jamais devant l'onde)
    assert all(chute(x, p) <= y for x in bonnes if o <= x < o + n for p in (1, 2))
    assert len(bonnes) >= FLOCONS, len(bonnes)
    choix = [bonnes[k * len(bonnes) // FLOCONS] for k in range(FLOCONS)]
    return [choix[k * 11 % FLOCONS] for k in range(FLOCONS)]


def bras():
    """16 copies de rangées : vers, depuis.  Les 8 premières lèvent le bras gauche et baissent le droit."""
    r = []
    for monte, descend in (I.BRAS, I.BRAS[::-1]):
        haut = [(ecran(monte, 8 * k), ecran(monte, 8 * k + 8)) for k in (4, 5, 6, 7)]
        bas = [(ecran(descend, 8 * k), ecran(descend, 8 * k - 8)) for k in (7, 6, 5)] + [(ecran(descend, 32), VIDE)]
        r += [x for c in zip(haut, bas) for x in c]
    return b"".join(v.to_bytes(2, "little") for c in r for v in c)


def tables(listes):
    """(les trois pages, ce qui n'a pas trouvé de place) ; les variables finissent la dernière page.
    listes : [(taille, lignes)], à ranger dans les trous."""
    scene = I.memoire(I.dessine())
    vis, pal, col = bytearray(256), bytearray(256), bytearray()
    for n in range(16):
        vis[2 * n:2 * n + 2] = ecran(I.ECRAN[0], hauteur(n)).to_bytes(2, "little")
    vis[V_MUET:V_MUET + 32] = vis[:2] * 16                        # (un niveau négatif est un silence)
    for k, e in enumerate((I.JAUNE, I.VERT, I.BLANC)):
        for n in range(8):
            p = [e if n << 1 >> 3 - x & 1 else I.NOIR for x in range(4)]
            vis[V_ENCRES + 16 * k + 2 * n:V_ENCRES + 16 * k + 2 * n + 2] = bytes([pack_pair(*p[:2]), pack_pair(*p[2:])])
    vis[V_COLONNES:V_COLONNES + FLOCONS] = bytes(0x40 + x for x in colonnes(scene))
    vis[V_COUP:V_COUP + len(COUP)] = bytes(couleur(c) for c in COUP)
    vis[V_SAUTS:V_SAUTS + 8] = b"".join((0x3000 + s).to_bytes(2, "big") for s in SAUTS)
    for k, p in enumerate(PALETTES.values()):
        pal[16 * k:16 * k + 16] = bytes(couleur(c) for c in p)
    b = bras()
    pal[P_BRAS:P_BRAS + len(b)] = b
    t = I.traineau()
    for c in range(I.TRAINEAU[1]):
        col += bytes(pack_pair(int(l[2 * c]), int(l[2 * c + 1])) for l in t)
    col += bytes(8)
    places, reste = {(p, a): [b - a] for p, t in TROUS.items() for a, b in t}, []
    for n, l in sorted(listes, key=lambda x: -x[0]):              # la plus grande d'abord, là où il restera le moins
        ou = min((k for k, v in places.items() if v[0] >= n), key=lambda k: places[k][0], default=None)
        if ou:
            places[ou][0] -= n
            places[ou] += l
        else:
            reste += l
    r = []
    for page, d in (T_VIS, vis), (T_PAL, pal), (T_COL, col):
        k = 0
        for a, b in TROUS.get(page, ()):
            assert not any(d[a:b])
            r += ["        org #%04X" % (page << 8 | k)] * (b > a) + octets(d[k:a]) + ["        org #%04X" % (page << 8 | a)] + places[page, a][1:]
            r += ["        assert $ <= #%04X" % (page * 256 + b)]
            k = b
        r += (["        org #%04X" % (page << 8 | k)] + octets(d[k:])) if k < 256 else ["        org #%04X" % (page + 1 << 8)]
    return r, reste


def octets(d, n=32):
    return ["        db " + ",".join("#%02X" % x for x in d[i:i + n]) for i in range(0, len(d), n)]


def serree(nom, m):
    """Une image de 16 Ko, colonne par colonne, serrée (gardée dans build/ : la recherche prend quelques secondes)."""
    d = bytes(m[ecran(x, y) - 0xC000] for x in range(80) for y in range(200))
    ou = os.path.join(os.path.dirname(HERE), "build")
    f = os.path.join(ou, "%s-%s.serre" % (nom, hashlib.md5(d).hexdigest()[:10]))
    if not os.path.exists(f):
        os.makedirs(ou, exist_ok=True)
        s = serre.serrer(d)
        assert serre.desserrer(s) == d
        with open(f, "wb") as h:
            h.write(s)
    with open(f, "rb") as h:
        return h.read()


def police():
    r = ["police:                         ; celle de la démo : quatre octets par lettre"]
    for c in LETTRES:
        l = [v << 1 for v in I.POLICE[c]] + [0]
        r.append("        db " + ",".join("#%02X" % (l[k] | l[k + 1] << 4) for k in range(0, 8, 2)) + "     ; " + c)
    return r


def noms():
    """(où commence chaque nom de son, les noms)"""
    t = [coder(n, LARGEUR_NOM) for n in NOMS]
    return ["noms_ou:  db " + ",".join(str(sum(map(len, t[:k]))) for k in range(len(t)))], ["noms:"] + ["        db " + ",".join(map(str, n)) for n in t]


def page(k, texte):
    return ["page_%d:   ; %s" % (k, texte), "        db " + ",".join(map(str, coder(texte, LARGEUR, HAUTEUR, True)))]


def donnees(pages, ailleurs):
    """Les pages de texte (sauf celle qui est ailleurs), les deux images."""
    r = noms()[1]
    r += ["pages:    dw " + ",".join("page_%d" % k for k in range(len(pages)))]
    for k, p in enumerate(pages):
        if k != ailleurs:
            r += page(k, p)
    r += ["im_scene:"] + octets(serree("scene", I.memoire(I.dessine())))
    return r + ["im_panneau:"] + octets(serree("panneau", dessin.memoire(dessin.page())))


# --- du synthé à la démo, et retour ------------------------------------------------------------------
PROGRAMME = """
d_depart:                       ; A = 0 : le synthé ; sinon la démo
        or a
        jr nz,d_lance

d_retour:                       ; le synthé (on y vient aussi de la démo, par ESC)
        ld sp,#C000
        ld a,(noel)
        or a
        call nz,d_echange       ; le moteur sans la démo
        ld a,#1E                ; la puce : la sous-basse sur A, le bruit sur C
        call d_page
        ld bc,#7F8D             ; mode 1
        out (c),c
        xor a                   ; quatre encres, puis la bordure
        ld hl,encres_synthe
dr_1:   out (c),a
        ld c,(hl)
        out (c),c
        inc hl
        inc a
        cp 4
        jr c,dr_1
        ld a,16
        jr z,dr_1
        ld hl,im_panneau
        call d_image
        ld hl,aff_note          ; rien d'autre n'est encore affiché
        ld b,tache-aff_note
        xor a
dr_2:   ld (hl),a
        inc hl
        djnz dr_2
        ld hl,taches
        ld (tache),hl
        ld (touche),a
        ld a,#FB                ; ESC est peut-être encore enfoncé : il ne compte pas
        ld (#%(esc)04X),a
        ld hl,ctl_repos
        ld de,ctl
        ld bc,8
        ldir
        jr d_part

d_lance:                        ; la démo
        ld sp,#C000
        call d_echange
        ld a,#3A                ; la puce : la basse sur A, les accords et la batterie sur C
        call d_page
        ld bc,#7F8C             ; mode 0
        out (c),c
        ld hl,im_scene
        call d_image
        ld hl,etat              ; ses variables à zéro,
        ld de,etat+1
        ld bc,etat_fin-etat-1
        ld (hl),b
        ldir
        ld hl,initial           ;   sauf celles-ci
        ld d,etat>>8
dl_1:   ld e,(hl)
        inc hl
        ld a,(hl)
        inc hl
        ld (de),a
        ld a,(hl)
        inc a
        jr nz,dl_1
        ld a,(coup)
        ld (coup_vu),a
        ld hl,#%(neige)04X            ; les flocons partent de sous le titre, sur quatre hauteurs
        ld bc,#%(colonnes)04X
dl_2:   ld a,(bc)
        ld e,a
        ld d,#C1
        ld a,c
        and 3
        jr z,dl_4
        push hl
        ld hl,80
dl_3:   ex de,hl
        add hl,de
        ex de,hl
        dec a
        jr nz,dl_3
        pop hl
dl_4:   ld (hl),e
        inc l
        ld (hl),d
        inc l
        ld a,(de)
        ld (hl),a
        inc l
        ld a,(bc)
        ld (hl),a
        inc l
        inc c
        ld a,c
        cp #%(colonnes_fin)02X
        jr nz,dl_2
        ld hl,#%(trace)04X            ; les tirets de l'onde, tous en bas
        ld de,#%(bas)04X
        ld b,%(tirets)d
dl_5:   ld (hl),e
        inc l
        ld (hl),d
        inc l
        inc l
        inc l
        inc de
        djnz dl_5
        ld bc,#BC06             ; le rideau est fermé
        out (c),c
        ld bc,#BD01
        out (c),c

d_part: xor a                   ; le moteur repart, sans aucune note
        exx                     ; (E' compte le temps des morceaux facultatifs)
        ld e,a
        exx
        ld h,a
        ld l,a
        ld (horloge),hl
        ld (etape),a
        ld (premiere),a
        ld (porte),a
        ld (neuve),a
        ld (chemin),a
        ld (e1_et),a
        ld (e2_et),a
        ld (e2),a
        dec a
        ld (son),a
        ld h,a
        ld l,a
        ld (e_ay),hl
        ld (e_ay+2),hl
        ld a,1
        ld (muet),a
        jp moteur

d_echange:                      ; ce qui distingue la démo du synthé dans le moteur : l'un remplace l'autre
        ld hl,echanges
        ld b,%(echanges)d
de_n:   ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,(de)
        ld c,(hl)
        ld (hl),a
        inc hl
        ld a,c
        ld (de),a
        djnz de_n
        ret

d_page: ld (puce_7),a           ; la puce se tait ; tout en noir, l'écran vide et à sa place
        ld hl,puce_page
dg_0:   ld a,(hl)
        inc hl
        cp #FF
        jr z,dg_1
        ld b,#F4
        out (c),a
        ld bc,#F6C0
        out (c),c
        out (c),0
        ld b,#F4
        ld a,(hl)
        inc hl
        out (c),a
        ld bc,#F680
        out (c),c
        out (c),0
        jr dg_0
dg_1:   ld bc,#7F54
        ld a,16
dg_2:   out (c),a
        out (c),c
        dec a
        jp p,dg_2
        ld d,5
dg_3:   ld b,#BC
        ld a,(hl)
        out (c),a
        inc hl
        inc b
        ld a,(hl)
        out (c),a
        inc hl
        dec d
        jr nz,dg_3
        ld hl,#C000
        ld de,#C001
        ld bc,#3FFF
        ld (hl),l
        ldir
        ret

; HL = une image serrée (tools/serre.py) : la dessine colonne par colonne, de gauche à droite.
; DE = où écrire, IX = combien d'octets le sont déjà, BC = combien il en reste, A = des bits en
; réserve (A' pendant les copies) ; sur la pile, la distance, négative.
d_image:
        ld de,#C000
        ld ix,0
        ld bc,#FFFF
        push bc
        inc bc
        ld a,#80
di_brut:
        call di_nombre          ; des octets tels quels
        ex af,af'
di_1:   ld a,(hl)
        inc hl
        ld (de),a
        call di_avance
        jr nz,di_1
        ex af,af'
        add a,a
        jr c,di_loin
        call di_nombre          ; une copie, à la même distance
di_copie:
        ex (sp),hl
        push hl
        ex af,af'
        push bc
        push de
        push ix
        pop de
        add hl,de               ; ce qu'il faut relire : son rang
        ld bc,-200
        ld a,-1
di_2:   inc a                   ; A = la colonne
        add hl,bc
        jr c,di_2
        ld c,a
        ld a,l
        add a,200               ; la ligne, 0 à 199
        ld b,a
        and #F8
        ld l,a
        ld h,0
        ld d,h
        ld e,l
        add hl,hl
        add hl,hl
        add hl,de
        add hl,hl               ; sa rangée x 80
        ld a,b
        and 7
        add a,a
        add a,a
        add a,a
        or #C0
        ld b,a
        add hl,bc
        pop de
        pop bc
di_3:   ld a,(hl)
        ld (de),a
        call di_suivant
        call di_avance
        jr nz,di_3
        ex af,af'
        pop hl
        ex (sp),hl
        add a,a
        jr nc,di_brut
di_loin:                        ; une copie, à une nouvelle distance
        call di_nombre
        ex af,af'
        pop af
        xor a
        sub c
        ret z                   ; 256 : c'est fini
        ld b,a
        ex af,af'
        ld c,(hl)
        inc hl
        rr b
        rr c
        push bc
        ld bc,1
        call nc,di_n2
        inc bc
        jr di_copie

di_nombre:                      ; BC = 0 -> un nombre
        inc c
di_n1:  add a,a
        jr nz,di_n3
        ld a,(hl)
        inc hl
        rla
di_n3:  ret c
di_n2:  add a,a
        rl c
        rl b
        jr di_n1

di_avance:
        inc ix
        ex de,hl
        call di_suivant
        ex de,hl
        dec bc
        ld a,b
        or c
        ret

di_suivant:                     ; HL : une ligne plus bas ; après la dernière, la colonne suivante
        ld a,h
        add a,8
        ld h,a
        ret nc
        ld a,l
        add a,#50
        ld l,a
        ld a,h
        adc a,#C0
        ld h,a
        ld a,l
        sub #D0
        ld a,h
        sbc a,#C7
        ret c
        ld a,l
        sub #CF
        ld l,a
        ld h,#C0
        ret

"""


def listes(echanges):
    """[(taille, lignes)] ; echanges : [(étiquette, octet)], ce que la démo change dans le moteur."""
    return [
        (len(NOMS), noms()[0]), (3 * len(echanges), ["echanges:"] + ["        dw %s : db %s" % e for e in echanges]),
        (2 * len(TOUR), ["travaux:  dw " + ",".join(TOUR)]),
        (20, ["liste_frappe: dw " + ",".join(["j_rythme"] + ["j_bras"] * 8), "liste_fin: dw j_reprend"]),
        (25, ["puce_page: db 8,0, 9,0, 10,0, 11,1, 12,0, 13,0, 7", "puce_7:   db 0,#FF",
              "          db 1,40, 2,46, 6,25, 12,#30, 13,0     ; le contrôleur vidéo, comme au départ"]),
        (5, ["encres_synthe: db " + ",".join("#%02X" % couleur(c) for c in dessin.ENCRES + dessin.ENCRES[:1])]),
        (8, ["ctl_repos: db 128,0,0,127,64,64,64,64"])]


def programme(echanges):
    p = PROGRAMME % dict(esc=TOUCHES + 8, neige=VIVE << 8 | NEIGE, colonnes=T_VIS << 8 | V_COLONNES, colonnes_fin=V_COLONNES + FLOCONS,
                         trace=VIVE << 8 | TRACE, bas=ecran(I.ECRAN[0], hauteur(0)), tirets=I.ECRAN[2], echanges=len(echanges))
    return p.split("\n")
