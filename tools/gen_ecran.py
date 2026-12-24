"""gen_ecran.py : l'écran et le clavier du CPC pendant que le moteur joue.

Après chaque onde calculée, le moteur (tools/gen_moteur.py) donne une vingtaine
de tranches de 64 µs à cette partie :

    le clavier     trois lignes de touches (une fois sur deux si le MIDI est là)
    modulations    une colonne : volume, enveloppe 2, LFO (l'autre fois)
    une tâche      une touche du piano, la liste des sons, ou un morceau de courbe

Une courbe = des tirets de 4 points sur 2 lignes, un par colonne.  L'adresse de
chaque tiret affiché est gardée dans une liste : on l'efface, on trace le nouveau.
La pile sert à parcourir cette liste (les interruptions sont coupées).

    python tools/gen_ecran.py        les tables en mémoire
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dessin as D  # noqa: E402
import ondes as O  # noqa: E402

PILE, ONDE = 0xC000, 0x3D                     # comme dans gen_moteur.py
ECRAN = 0xC000

# --- la mémoire (pages) ---------------------------------------------------------------
T_OSC = 0xA4                                  # valeur d'une image -> où est le tiret (2 pages)
T_DIV = 0xA6                                  # de même : 0 à 15 niveaux de la puce, 16 à 28 filtre, 32 à 48 modulations
COURBES = 0xA8                                # réponses du filtre : 8 résonances x 128
PAS = 0xAC                                    # nombre de points de l'onde - 1 -> pas pour en montrer 48
ANCIENS = 0xAD00                              # les tirets affichés
OLD_A, OLD_B, OLD_F, OLD_S = ANCIENS, ANCIENS + 48, ANCIENS + 96, ANCIENS + 160
OLD_M, PHOTO = 0xAE00, 0xAE90                 # modulations : 24 x 3 tirets ; copie de l'onde de sortie
TR_OUI, TR_NOM, TR_NUM = 0xAF, 0xB0, 0xB1     # octets de la liste : vers la vidéo inverse, et retour
PIANO = 0xB2                                  # 61 notes : adresse, deux masques
TOUCHES = 0xB3                                # état des 9 lignes (#40), actions (#80), adresses de la liste (0)
FIN = 0xB400

# actions des touches : 1 à 127, une note ; puis
SON_MOINS, SON_PLUS, OCTAVE_MOINS, OCTAVE_PLUS, SILENCE, QUITTER, DEMO = range(0x80, 0x87)
TIRETS = 12                                   # colonnes tracées d'un coup


def adresse(octet, rangee, ligne=0):
    return ECRAN + 80 * (rangee + ligne // 8) + 0x800 * (ligne % 8) + octet


BASE_A, BASE_B = adresse(D.GAUCHE, D.R_OSC), adresse(D.DROITE, D.R_OSC)
BASE_F, BASE_M = adresse(D.GAUCHE, D.R_FILTRE), adresse(D.DROITE, D.R_FILTRE)
BASE_S = adresse(D.SORTIE, D.R_SORTIE)
HAUTEURS, HAUTEURS_S = 13, 17                 # positions d'un tiret, de bas en haut


def tiret(p, n):
    """Position p (0 en bas) parmi n -> ce qu'il faut ajouter au début du cadre."""
    y = 2 + 2 * (n - 1 - p)
    return (y >> 3) * 80 + (y & 7) * 0x800


def deux_pages(v):
    return bytes(x & 255 for x in v) + bytes(x >> 8 for x in v)


# --- les tables -------------------------------------------------------------------------
def table_osc():
    v = np.clip(O.V8, -63, 63)
    return deux_pages([tiret(int(round((x + 63) / 126 * (HAUTEURS - 1))), HAUTEURS) for x in v])


def table_div():
    t = [tiret(0, HAUTEURS_S)] * 256
    for n in range(16):
        t[n] = tiret(int(round(float(O.DAC[n]) * (HAUTEURS_S - 1))), HAUTEURS_S)
    for p in range(HAUTEURS):
        t[16 + p] = tiret(p, HAUTEURS)
    for i in range(17):
        t[32 + i] = tiret(HAUTEURS - 1 - int(round(i / 16 * (HAUTEURS - 1))), HAUTEURS)
    return deux_pages(t)


def courbes_filtre():
    """Le gain (3,6 dB par position) selon l'écart à la coupure : 1,5 case par index."""
    r = b""
    for c in range(8):
        a = O.amort(min(14, 2 * c))
        x = 2 ** ((np.arange(128) - 64) / 1.5 * 5.95 / (O.NF - 2))
        db = -10 * np.log10((1 - x * x) ** 2 + (a * x) ** 2)
        r += bytes((16 + np.clip(np.round(7 + db / 3.6), 0, HAUTEURS - 1)).astype(int).tolist())
    return r


def table_pas():
    """128 octets faibles, 128 forts : (points de l'onde) x 256 / 48"""
    v = [int((n + 1) * 256 / D.COL_SORTIE) for n in range(128)]
    return bytes(x & 255 for x in v) + bytes(x >> 8 for x in v)


def anciens():
    """Au départ, chaque liste désigne le bas de son cadre, encore vide."""
    def liste(base, n, h, fois=1):
        return b"".join((base + x + tiret(0, h)).to_bytes(2, "little") * fois for x in range(n))
    return {OLD_A: liste(BASE_A, 24, HAUTEURS), OLD_B: liste(BASE_B, 24, HAUTEURS), OLD_F: liste(BASE_F, 24, HAUTEURS),
            OLD_S: liste(BASE_S, 48, HAUTEURS_S), OLD_M: liste(BASE_M, 24, HAUTEURS, 3), PHOTO: bytes([0xF0]) * 48}


def traductions():
    """Un octet de la liste : encre 0 -> jaune, le reste -> marine ; et le retour, en blanc et en cyan."""
    oui = bytes(~(b | b << 4) & 0xF0 for b in range(256))
    lit = [~b >> 4 & 15 for b in range(256)]
    return {TR_OUI << 8: oui, TR_NOM << 8: bytes(x * 17 for x in lit), TR_NUM << 8: bytes(lit)}


def table_piano():
    """Pour chaque note de 36 à 96 : la première ligne à colorier (deux rangées) et les
    masques des deux octets ; une touche allumée est cyan."""
    r, blanche = b"", -1
    for n in range(61):
        if n % 12 in (1, 3, 6, 8, 10):                # du marine au cyan, à cheval sur deux touches
            a, m = adresse(D.PIANO + 2 * blanche + 1, D.R_PIANO + 1), (0x07, 0x0C)
        else:                                         # du blanc au cyan
            blanche += 1
            a, m = adresse(D.PIANO + 2 * blanche, D.R_PIANO + 3), (0xF0, 0xE0)
        assert (a & 255) != 255
        r += a.to_bytes(2, "little") + bytes(m)
    assert blanche == D.BLANCHES - 1
    return r


# (ligne, bit) de chaque touche ; les noms sont ceux d'un clavier anglais, mais seule la place compte
BASSES = dict(Z=(8, 7), S=(7, 4), X=(7, 7), D=(7, 5), C=(7, 6), V=(6, 7), G=(6, 4), B=(6, 6), H=(5, 4), N=(5, 6), J=(5, 5), M=(4, 6),
              VIRGULE=(4, 7), L=(4, 4), POINT=(3, 7))
HAUTES = dict(Q=(8, 3), DEUX=(8, 1), W=(7, 3), TROIS=(7, 1), E=(7, 2), R=(6, 2), CINQ=(6, 1), T=(6, 3), SIX=(6, 0), Y=(5, 3), SEPT=(5, 1),
              U=(5, 2), I=(4, 3), NEUF=(4, 1), O=(4, 2), ZERO=(4, 0), P=(3, 3))
COMMANDES = dict(HAUT=(0, 0, SON_MOINS), BAS=(0, 2, SON_PLUS), GAUCHE=(1, 0, OCTAVE_MOINS), DROITE=(0, 1, OCTAVE_PLUS),
                 ESPACE=(5, 7, SILENCE), ESC=(8, 2, QUITTER), RETURN=(2, 2, DEMO))
DO_BAS, DO_HAUT = 48, 60


def page_touches():
    m = bytearray(256)
    for i in range(16):
        m[2 * i:2 * i + 2] = adresse(0, D.LISTE + i).to_bytes(2, "little")
    m[0x40:0x49] = b"\xff" * 9
    for do, rangee in ((DO_BAS, BASSES), (DO_HAUT, HAUTES)):
        for i, (l, b) in enumerate(rangee.values()):
            m[0x80 + 8 * l + b] = do + i
    for l, b, action in COMMANDES.values():
        m[0x80 + 8 * l + b] = action
    return bytes(m)


def zones():
    """{adresse : octets}"""
    z = {T_OSC << 8: table_osc(), T_DIV << 8: table_div(), COURBES << 8: courbes_filtre(), PAS << 8: table_pas(), PIANO << 8: table_piano(),
         TOUCHES << 8: page_touches()}
    z.update(anciens())
    z.update(traductions())
    occupe = sorted((a, a + len(d)) for a, d in z.items())
    assert all(b <= c for (_, b), (c, _) in zip(occupe, occupe[1:])) and occupe[-1][1] <= FIN
    return z


# --- le programme (voir tools/tranches.py) ---------------------------------------------------
ATTENTE = """
        ld a,(lien_ok) : rrca : rrca : ld e,a : ld a,#F5 : in a,(#FF) : cpl : and e
        .si nz                          ; BUSY à 0 : une note attend, elle passe d'abord
          .saut m_echange
        .fin
"""

CLAVIER = """
        ld a,(ligne) : ld ixl,a : ld e,a                    ; trois lignes de touches
        .appel m_touches
        ld iyh,a : inc ixl : ld e,ixl
        .appel m_touches
        ld iyl,a : inc ixl : ld e,ixl
        .appel m_touches
        ld d,a
        ld a,(ligne) : ld l,a : ld h,#%02X
        add a,3 : cp #49
        .court nc
          ld a,#40
        .fin
        ld (ligne),a
        ld a,iyh : xor (hl) : ld b,a : inc l : ld a,iyl : xor (hl) : or b : ld b,a : inc l : ld a,d : xor (hl) : or b
        .si nz                          ; une touche a bougé
          dec l : dec l : ld a,iyh : xor (hl)
          .court z
            inc l : ld a,iyl : xor (hl)
          .fin
          .court z
            inc l : ld a,d : xor (hl)
          .fin
          ld b,a : neg : and b : ld b,a                       ; une seule à la fois
          ld a,(hl) : xor b : ld (hl),a : and b : ld c,a      ; C = 0 : enfoncée
          ld e,0 : ld a,b : and #AA
          .court nz
            inc e
          .fin
          ld a,b : and #CC
          .court nz
            set 1,e
          .fin
          ld a,b : and #F0
          .court nz
            set 2,e
          .fin
          ld a,l : add a,a : add a,a : add a,a : add a,e : or #80 : ld l,a : ld a,(hl)
          ld b,a : or a
          .si nz
            ld a,b : rla
            .si nc                      ; une note
              ld a,c : or a : ld hl,touche
              .si z
                ld (hl),b : ld a,(octave) : add a,b : ld (note),a
                ld a,25 : ld (velo),a : ld a,128 : ld (porte),a : ld a,1 : ld (neuve),a
              .sinon
                ld a,b : cp (hl)
                .court z                ; (la dernière enfoncée)
                  xor a : ld (hl),a : ld (porte),a
                .fin
              .fin
            .sinon
              ld a,c : or a
              .si z                     ; une commande
                ld a,b : cp #%02X
                jp z,m_quitter
                cp #%02X
                jp z,m_lancer
                cp #%02X
                .court z
                  xor a : ld (porte),a : ld (touche),a
                .fin
                ld a,b : cp #%02X
                .si c                   ; le son d'avant, le son d'après
                  add a,a : dec a : ld hl,ctl+2 : add a,(hl) : and 15 : ld (hl),a
                .fin
                ld a,b : cp #%02X : ld a,(octave) : ld e,a
                .court z
                  sub 12 : ld e,a
                .fin
                ld a,b : cp #%02X : ld a,e
                .court z
                  add a,12
                .fin
                ld e,a : add a,24 : cp 49       ; de -24 à 24
                .court c
                  ld a,e : ld (octave),a
                .fin
              .fin
            .fin
          .fin
        .fin
""" % (TOUCHES, QUITTER, DEMO, SILENCE, OCTAVE_MOINS, OCTAVE_MOINS, OCTAVE_PLUS)

# Un tiret : son index dans la table est dans A, BC = le début de la colonne.
TROUVE = "ld l,a : ld h,#%02X : ld a,(hl) : inc h : ld h,(hl) : ld l,a : add hl,bc : push hl" % T_DIV
EFFACE = "pop hl : xor a : ld (hl),a : set 3,h : ld (hl),a\n"
TRACE = "ld (hl),#%02X : set 3,h : ld (hl),#%02X"

MODULATIONS = """
        ld a,(mod_x) : ld c,a : inc a : cp %d
        .court nc
          xor a
        .fin
        ld (mod_x),a
        ld a,c : add a,a : add a,c : add a,a : ld l,a : ld h,#%02X : ld sp,hl
        ld b,0 : ld hl,#%04X : add hl,bc : ld b,h : ld c,l
""" % (D.COLONNES, OLD_M >> 8, BASE_M) + EFFACE * 3 + """
        ld hl,lfo : ld a,63 : sub (hl) : srl a : srl a : srl a : add a,32
        %s : %s
        ld hl,e2 : ld a,63 : sub (hl) : srl a : srl a : add a,32
        %s : %s
        ld a,(e1_att) : srl a : srl a : add a,32
        %s : %s
        ld sp,#%04X
""" % (TROUVE, TRACE % (0xFF, 0xFF), TROUVE, TRACE % (0x0F, 0x0F), TROUVE, TRACE % (0xF0, 0xF0), PILE)

# La tâche de cette ligne : la dernière condition remplie l'emporte.
CHOIX = """
        ld de,m_j_suite
        ld a,(lien_ok) : ld hl,aff_lien : cp (hl)
        .court nz
          ld de,m_j_lien
        .fin
        ld a,(son) : ld hl,aff_son : sub (hl) : inc hl : or (hl)
        .court nz
          ld de,m_j_liste
        .fin
        ld a,(porte) : or a : ld a,(v_note)
        .court z
          xor a
        .fin
        ld hl,aff_note : cp (hl)
        .court nz
          ld de,m_j_note
        .fin
        ex de,hl
"""

SUITE = """
        ld hl,(tache) : ld e,(hl) : inc hl : ld d,(hl) : inc hl : ld a,l : cp taches_fin&255
        .court z
          ld hl,taches
        .fin
        ld (tache),hl : ex de,hl
"""

NOTE = """                              ; éteindre l'ancienne touche du piano, ou allumer la nouvelle
        ex de,hl : ld b,a : ld a,(hl) : or a
        .court z
          ld a,b : ld (hl),a
        .sinon
          ld (hl),0
        .fin
""" + """
        cp 36
        .court c
          add a,12
        .fin
""" * 3 + """
        cp 97
        .court nc
          sub 12
        .fin
""" * 3 + """
        sub 36 : add a,a : add a,a : ld l,a : ld h,#%02X
        ld e,(hl) : inc l : ld d,(hl) : inc l : ld b,(hl) : inc l : ld c,(hl) : ex de,hl
        ld ixl,2
        .boucle
""" % PIANO + """
          ld a,(hl) : xor b : ld (hl),a : inc l : ld a,(hl) : xor c : ld (hl),a : dec l : ld a,h : add a,8 : ld h,a
""" * 8 + """
          ld de,#C050 : add hl,de : dec ixl
        .jusqua z
        .saut m_echange
"""

LISTE = """                             ; huit étapes : l'ancien son redevient normal, puis le nouveau s'allume
        ld a,(liste_n) : or a
        .court z
          ld a,(son) : ld (liste_vers),a
        .fin
        ld a,(liste_n) : ld c,a : inc a : and 7 : ld (liste_n),a
        ld a,(aff_son) : ld ix,#%02X%02X
        bit 2,c
        .court nz
          ld a,(liste_vers) : ld ix,#%02X%02X
        .fin
        add a,a : ld l,a : ld h,#%02X : ld e,(hl) : inc l : ld d,(hl)
        ld a,c : and 3 : rlca : rlca : rlca : rlca : add a,d : ld h,a : ld l,e
        ld a,c : cp 7
        .court z
          ld a,(liste_vers) : ld (aff_son),a
        .fin
        ld iyl,2
        .boucle
          ld d,ixh
""" % (TR_NUM, TR_NOM, TR_OUI, TR_OUI, TOUCHES) + """
          ld e,(hl) : ld a,(de) : ld (hl),a : inc hl
""" * D.LISTE_NOM + """
          ld d,ixl
""" + """
          ld e,(hl) : ld a,(de) : ld (hl),a : inc hl
""" * (D.LISTE_FIN - D.LISTE_NOM) + """
          ld bc,#%04X : add hl,bc : dec iyl
        .jusqua z
        .saut m_echange
""" % (0x800 - D.LISTE_FIN)

LIEN = """                              ; le voyant MIDI
        ld a,(lien_ok) : ld (aff_lien),a : or a
        .court nz
          ld a,#F0
        .fin
        ld hl,#%04X : ld (hl),a : inc l : ld (hl),a : set 3,h : ld (hl),a : dec l : ld (hl),a
        ld h,#%02X : ld (hl),a : inc l : ld (hl),a : set 3,h : ld (hl),a : dec l : ld (hl),a
        .saut m_echange
""" % (adresse(D.VOYANT[0], D.VOYANT[1], 2), adresse(D.VOYANT[0], D.VOYANT[1], 4) >> 8)

COPIE = """                             ; une copie de l'onde qui joue, ramenée à 48 points
        ld a,(m_debj) : ld h,a : ld l,0 : ld b,a : ld a,(m_fin) : sub b
        ld e,a : ld d,#%02X : ld a,(de) : ld c,a : set 7,e : ld a,(de) : ld d,a : ld e,c
        ld b,#%02X : ld ix,#%04X
""" % (PAS, ONDE, PHOTO) + "\n".join("ld c,h : ld a,(bc) : ld (ix+%d),a : add hl,de" % k for k in range(D.COL_SORTIE)) + """
        .saut m_echange
"""

# DE = source, IXL = son pas, IXH = la table, BC = la colonne, SP = la liste des tirets affichés
TRACE_12 = """
        ld a,(de) : ld l,a : ld a,e : add a,ixl : ld e,a
        ld a,ixh : ld h,a : ld a,(hl) : inc h : ld h,(hl) : ld l,a : add hl,bc : inc bc
        ex (sp),hl : xor a : ld (hl),a : set 3,h : ld (hl),a
        pop hl : ld (hl),#F0 : set 3,h : ld (hl),#F0
""" * TIRETS + """
        ld sp,#%04X
        .saut m_echange
""" % PILE

PAREIL = """
        .si z                           ; rien n'a changé : à la tâche d'après
          ld hl,tache : inc (hl) : inc (hl)
""" + ATTENTE + """
          .saut m_j_suite
        .fin
"""


def sortie(k):
    return """
        ld de,#%04X : ld bc,#%04X : ld sp,#%04X : ld ix,#%02X01
        .saut m_trace
    """ % (PHOTO + TIRETS * k, BASE_S + TIRETS * k, OLD_S + 2 * TIRETS * k, T_DIV)


def filtre(k):
    pose = "ld bc,#%04X : ld sp,#%04X : ld ix,#%02X02\n.saut m_trace" % (BASE_F + TIRETS * k, OLD_F + 2 * TIRETS * k, T_DIV)
    if k:
        return "ld de,(aff_f) : ld a,e : add a,%d : ld e,a\n" % (2 * TIRETS) + pose
    return """
        ld hl,dcad : ld a,(m_fl2+1) : sub #40 : sub (hl)       ; la coupure en Hz : de 0 à 62
        .court c
          xor a
        .fin
        ld c,a : srl a : srl a : ld b,a : ld a,c : sub b : ld b,a : ld a,64 : sub b : ld e,a
        ld a,(m_flq+1) : and 15 : cp 15
        .court z                        ; grand ouvert : tout droit
          xor a : ld e,a
        .fin
        ld d,a : and 2 : rrca : rrca : or e : ld e,a : ld a,d : rrca : rrca : and 3 : add a,#%02X : ld d,a
        ld hl,(aff_f) : or a : sbc hl,de
    """ % COURBES + PAREIL + "ld (aff_f),de\n" + pose


def oscillateur(o, k):
    base, old = (BASE_A, OLD_A) if o == "a" else (BASE_B, OLD_B)
    pose = "ld b,#7F : ld c,e : out (c),c : ld e,%d : ld bc,#%04X : ld sp,#%04X : ld ix,#%02X0B\n.saut m_trace" % (
        11 * TIRETS * k, base + TIRETS * k, old + 2 * TIRETS * k, T_OSC)
    if k:
        return "ld de,(aff_%s)\n" % o + pose
    return """
        ld a,(m_f%s1+1) : ld d,a : ld a,(m_bk+1) : ld e,a      ; l'image et sa banque
        ld hl,(aff_%s) : or a : sbc hl,de
    """ % (o, o) + PAREIL + "ld (aff_%s),de\n" % o + pose


TACHES = {"m_j_s%d" % k: sortie(k) for k in range(4)}
TACHES.update({"m_j_photo": COPIE, "m_j_f0": filtre(0), "m_j_f1": filtre(1)})
TACHES.update({"m_j_%s%d" % (o, k): oscillateur(o, k) for o in "ab" for k in (0, 1)})
SORTIE_4 = ["m_j_s%d" % k for k in range(4)]
ORDRE = SORTIE_4 + ["m_j_f0", "m_j_f1", "m_j_a0", "m_j_a1", "m_j_photo"] + SORTIE_4 + ["m_j_f0", "m_j_f1", "m_j_b0", "m_j_b1", "m_j_photo"]

VARIABLES = """
; --- l'écran et le clavier (tools/gen_ecran.py) -------------------------------------
rang:     db 0
ligne:    db #40                ; prochaines lignes de touches
touche:   db 0                  ; la note tenue sur le clavier du CPC
octave:   db 0
mod_x:    db 0                  ; colonne des modulations
aff_note: db 0                  ; ce qui est affiché : la touche du piano,
aff_son:  db 0                  ;   le son en vidéo inverse,
liste_n:  db 0                  ;   (étape du changement)
liste_vers: db 0
aff_lien: db 0                  ;   le voyant MIDI,
aff_a:    dw 0                  ;   les images des oscillateurs,
aff_b:    dw 0
aff_f:    dw 0                  ;   la courbe du filtre
tache:    dw taches
taches:   dw %s
taches_fin:
          assert taches>>8 == taches_fin>>8
""" % ",".join(ORDRE)

QUITTE = """
m_quitter:                      ; ESC : silence, puis le CPC redémarre
        ld sp,#%04X
        ld hl,qu_puce
qu_1:   ld a,(hl)
        inc hl
        cp #FF
        jr z,qu_2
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
        jr qu_1
qu_2:   ld bc,#7FC0             ; la mémoire normale, puis la ROM du bas
        out (c),c
        ld bc,#7F89
        out (c),c
        jp 0
qu_puce: db 7,#3F, 8,0, 9,0, 10,0, #FF

m_lancer:                       ; RETURN : la démo de Noël (tools/visuel_noel.py)
        ld bc,#7FC0
        out (c),c
        jp d_lance
""" % PILE


def ecran(c):
    """Pose tout ceci dans le moteur (c : tranches.Tranches), à partir de m_ecran."""
    c.controle("""
        &m_porte ld a,(etape) : or a    ; (pendant la démo : jp m_noel)
        .si nz                          ; une note démarre : l'écran attendra
          .saut m_echange
        .fin
    """ + ATTENTE + """
        ld hl,rang : inc (hl) : ld a,(lien_ok) : and (hl)
        .si z
    """ + CLAVIER + """
        .fin
        ld a,(rang) : cpl : and 1 : ld hl,muet : or (hl)
        .si z
    """ + MODULATIONS + """
        .fin
    """ + ATTENTE + CHOIX)
    c.instr("jp (hl)")
    p = c.phase                               # (chaque saut par adresse mène à une phase connue)
    c.point("m_j_suite")
    c.controle(SUITE)
    c.instr("jp (hl)")
    q, bas = c.phase, c.l
    c.l = c.courbes
    courte, reste = TACHES["m_j_s0"].split(".saut")
    c.controle(courte)                        # (pour savoir où mettre le tracé : juste après elle)
    c.points["m_trace"] = (c.phase + 3, None)
    del c.l[:]
    c.entree("m_trace", c.points["m_trace"][0])
    c.controle(TRACE_12)
    for nom, texte in TACHES.items():
        c.entree(nom, q)
        c.controle(texte)
    c.l = bas
    for nom, texte in ("m_j_note", NOTE), ("m_j_liste", LISTE), ("m_j_lien", LIEN):
        c.entree(nom, p)
        c.controle(texte)
    c.haut += QUITTE.split("\n")


if __name__ == "__main__":
    for a, d in sorted(zones().items()):
        print("#%04X-#%04X  %4d octets" % (a, a + len(d) - 1, len(d)))
