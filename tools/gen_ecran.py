"""gen_ecran.py : les courbes tracées pendant que le moteur joue, et leurs tables.

Après chaque onde calculée, le moteur (tools/gen_moteur.py) donne une trentaine
de tranches de 64 µs à l'écran.  tools/gen_fenetre.py choisit quoi faire ; ici, les
modulations (une colonne à la fois) et les morceaux de courbe.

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
import gen_accords as A  # noqa: E402
import ondes as O  # noqa: E402
import sons as S  # noqa: E402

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
PIANO = 0xB2                                  # 61 notes : adresse, deux masques
TOUCHES = 0xB3                                # état des 10 lignes (#40), dernières lues (#50), actions (#80)
FIN = 0xB400

# actions des touches : 1 à 127, une note ; puis des commandes (tools/gen_fenetre.py), et f1 à f8
HAUT, BAS, GAUCHE, DROITE, EFFACER, RETOUR, ECHAP, ESPACE, TAB = range(0x80, 0x89)
F1 = 0x90
TIRETS = 12                                   # colonnes tracées d'un coup


def adresse(octet, rangee, ligne=0):
    return ECRAN + 80 * (rangee + ligne // 8) + 0x800 * (ligne % 8) + octet


BASE_A, BASE_B = adresse(D.GAUCHE, D.R_OSC), adresse(D.DROITE, D.R_OSC)
BASE_F, BASE_M = adresse(D.GAUCHE, D.R_FILTRE), adresse(D.DROITE, D.R_FILTRE)
BASE_S = adresse(D.SORTIE, D.R_SORTIE)
HAUTEURS, HAUTEURS_S = 13, 17                 # positions d'un tiret, de bas en haut
MELANGE = 0xE0                                # dans T_DIV : 16 positions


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
    for p in range(16):                       # le mélange des trois voix d'un accord (tools/gen_accords.py)
        t[MELANGE + p] = tiret(int(round(p / 15 * (HAUTEURS_S - 1))), HAUTEURS_S)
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
COMMANDES = dict(HAUT=(0, 0, HAUT), BAS=(0, 2, BAS), GAUCHE=(1, 0, GAUCHE), DROITE=(0, 1, DROITE), DEL=(9, 7, EFFACER), CLR=(2, 0, EFFACER),
                 RETURN=(2, 2, RETOUR), ENTER=(0, 6, RETOUR), ESC=(8, 2, ECHAP), ESPACE=(5, 7, ESPACE), TAB=(8, 4, TAB),
                 F1=(1, 5, F1), F2=(1, 6, F1 + 1), F3=(0, 5, F1 + 2), F4=(2, 4, F1 + 3), F5=(1, 4, F1 + 4), F6=(0, 4, F1 + 5), F7=(1, 2, F1 + 6),
                 F8=(1, 3, F1 + 7))
DO_BAS, DO_HAUT = 48, 60


def page_touches():
    m = bytearray(256)
    m[0x40:0x4A] = b"\xff" * 10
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
    occupe = sorted((a, a + len(d)) for a, d in z.items())
    assert all(b <= c for (_, b), (c, _) in zip(occupe, occupe[1:])) and occupe[-1][1] <= FIN
    return z


# --- le programme (voir tools/tranches.py) ---------------------------------------------------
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

SUITE = """
        ld hl,(tache) : ld e,(hl) : inc hl : ld d,(hl) : inc hl : ld a,(tache_f) : cp l
        .court z
          ld hl,(tache_d)
        .fin
        ld (tache),hl : ex de,hl
"""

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
          ld a,(lien_ok) : rrca : rrca : ld e,a : ld a,#F5 : in a,(#FF) : cpl : and e
          .si nz                        ; (sauf si une note attend)
            .saut m_echange
          .fin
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
; --- l'écran et le clavier (tools/gen_ecran.py, tools/gen_fenetre.py) ------------------
rang:     db 0
touche:   db 0                  ; la note tenue sur le clavier du CPC
octave:   db 0
mod_x:    db 0                  ; colonne des modulations
cible_n:  db 0,0,0              ; les touches du piano à allumer,
aff_n:    db 0,0,0              ;   celles qui le sont
aff_lien: db 0                  ; le voyant MIDI affiché,
aff_a:    dw 0                  ;   les images des oscillateurs,
aff_b:    dw 0
aff_f:    dw 0                  ;   la courbe du filtre
ev_touche: dw 0                 ; accords : une touche du CPC (force, note),
ev_tout:  db 0                  ;   ou tout relâcher
tache:    dw taches
tache_d:  dw taches             ; la liste des courbes : son début, sa fin
tache_f:  db taches_fin&255
taches:   dw %s
taches_fin:
          assert taches>>8 == taches_fin>>8
""" % ",".join(ORDRE)

QUITTE = """
m_quitter:                      ; ESC : silence, puis le CPC redémarre
        ld sp,#%04X
        ld hl,qu_puce
        call puce_met
        ld bc,#7FC0             ; la mémoire normale, puis la ROM du bas
        out (c),c
        ld bc,#7F89
        out (c),c
        jp 0
puce_met:                       ; HL = registre, valeur... #FF
        ld a,(hl)
        inc hl
        cp #FF
        ret z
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
        jr puce_met
qu_puce: db 7,#3F, 8,0, 9,0, 10,0, #FF
""" % PILE


def ecran(c):
    """Pose les courbes dans le moteur (c : gen_moteur.Moteur).  m_j_suite : la courbe suivante, dans l'ordre."""
    import gen_fenetre as F
    c.points["m_fen"] = (F.P, None)
    c.controle("""
        ld bc,#7FC0 : out (c),c
        .saut m_fen
    """)
    bas = c.l
    F.fenetre(c, MODULATIONS)
    c.l = bas
    c.entree("m_j_suite", F.P)
    c.controle(SUITE)
    c.instr("jp (hl)")
    q, bas = c.phase, c.l                     # (chaque saut par adresse mène à une phase connue)
    c.l = c.courbes
    courte, reste = TACHES["m_j_s0"].split(".saut")
    n = len(c.retenues)
    c.controle(courte)                        # (pour savoir où mettre le tracé : juste après elle)
    c.points["m_trace"] = (c.phase + 3, None)
    del c.l[:], c.retenues[n:]
    c.entree("m_trace", c.points["m_trace"][0])
    c.controle(TRACE_12)
    for nom, texte in TACHES.items():
        c.l = c.haut if nom == "m_j_photo" else c.courbes
        c.entree(nom, q)
        c.controle(texte)
    A.dessins(c, sys.modules[__name__], q)
    c.l = bas
    with open(os.path.join(os.path.dirname(HERE), "src", "disque.asm"), encoding="utf-8") as f:
        disque = "DQ_PERSO  equ #%04X\nDQ_LG     equ %d\nDQ_TAMPON equ #%04X\nDQ_GRAINE equ #%02X\nDQ_TITRE  equ %d\n" % (
            F.SONS + 7 * 1024, S.LG + S.LG_NOM, ONDE << 8, S.GRAINE, F.LISTE_SAC) + f.read()
    c.haut += (QUITTE + disque).split("\n")


if __name__ == "__main__":
    for a, d in sorted(zones().items()):
        print("#%04X-#%04X  %4d octets" % (a, a + len(d) - 1, len(d)))
