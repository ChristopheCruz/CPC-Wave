"""gen_ecran.py : les courbes tracées pendant que le moteur joue, et leurs tables.

Après chaque onde calculée, le moteur (tools/gen_moteur.py) donne une trentaine
de tranches de 64 µs à l'écran.  tools/gen_fenetre.py choisit quoi faire ; ici, les
courbes, quand il n'y a rien d'autre.

Une courbe = des colonnes de 4 points, pleines entre la base du cadre et une « limite »
(tools/dessin.py).  Deux listes : les limites affichées, les limites voulues.  Un
« releveur » par sorte de courbe remplit la deuxième d'un coup ; puis, colonne après
colonne, les lignes entre l'ancienne limite et la nouvelle changent d'encre.  Rien
d'autre n'est touché : peu d'octets à écrire, et rien qui clignote.

Chaque vue a sa liste de courbes, qu'on parcourt sans fin ; la sortie revient une fois
sur deux.  Une courbe dont la source n'a pas changé est passée aussitôt.

    python tools/gen_ecran.py        les tables en mémoire
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import courbes as K  # noqa: E402
import dessin as D  # noqa: E402
import gen_accords as A  # noqa: E402
import ondes as O  # noqa: E402
import sons as S  # noqa: E402

PILE, ONDE = 0xC000, 0x3D                     # comme dans gen_moteur.py
ECRAN = 0xC000

# --- la mémoire (pages) ---------------------------------------------------------------
T_LIGNES, NB_LIGNES = 0xA400, 144             # l'adresse des lignes 32 à 175 de l'écran ; ensuite, des tables de gen_fenetre.py
CARTE = 0xA6                                  # deux pages : une valeur -> une limite (cartes)
COURBES = 0xA8                                # réponses du filtre : 2 types x 8 résonances x 64
CARTE_S = 0xAC                                # 8 volumes x 32 : un niveau de la puce -> une limite
ANCIEN, VOULU = 0xAD, 0xAE                    # deux pages : les limites affichées, les limites voulues (186 colonnes au plus)
AMPLI = ANCIEN << 8 | 0xBA                    # une atténuation, de 0 à 64 -> de 63 à 0
TOUCHES = 0xB3                                # état des 10 lignes (#40), dernières lues (#50), actions (#80) ; au début, les listes des courbes
FIN = 0xB400

# actions des touches : 1 à 127, une note ; puis des commandes (tools/gen_fenetre.py), et f1 à f8
HAUT, BAS, GAUCHE, DROITE, EFFACER, RETOUR, ECHAP, ESPACE, TAB, _, COPIER = range(0x80, 0x8B)
F1 = 0x90


def adresse(octet, ligne):
    return ECRAN + D.adresse(octet, ligne)


def table_lignes():
    return b"".join(adresse(0, D.LIGNE_0 + i).to_bytes(2, "little") for i in range(NB_LIGNES))


# --- les cartes : une valeur -> une limite ---------------------------------------------------------------------
# Une image va de -63 à 63, une enveloppe ou le filtre de 0 à 63.  Le numéro d'une carte est ce qu'il faut ajouter à la valeur ; il est
# impair dans la deuxième page (modulo 256 : les cartes ne se touchent pas).
IMAGE_30, IMAGE_BAS, IMAGE_38, PLEIN_30, PLEIN_38 = 64, 192, 65, 129, 193
DESCEND = D.REGLAGE["env2"].ligne - D.JEU["e"].ligne                      # le cadre du bas des réglages, par rapport à celui du jeu
AFFICHAGE = 1.8                               # la sortie : agrandie, pour qu'une note ordinaire remplisse son cadre


def cartes():
    m = bytearray(512)
    for numero, c, v0 in ((IMAGE_30, D.JEU["a"], -63), (IMAGE_BAS, D.REGLAGE["bas"], -63), (IMAGE_38, D.REGLAGE["haut"], -63),
                          (PLEIN_30, D.JEU["f"], 0), (PLEIN_38, D.REGLAGE["filtre"], 0)):
        for v in range(v0, 64):
            i = 256 * (numero & 1) + (numero + v & 255)
            assert m[i] == 0, (numero, v)
            m[i] = D.limite(c, (v - v0) / (63 - v0))
    return bytes(m)


def centre(n):
    """Le zéro d'une onde, en tension, à n pas de 3 dB sous le maximum (ondes.table_sortie)."""
    return .5 * 10 ** (-(n + .375) * 3 / 20)


def carte_sortie():
    """Pour chaque volume (0 à 7 pas de 3 dB) : les cases de l'onde, de -16 à 15 ; au-dessous de 0, la puce se tait."""
    assert D.RANG_SORTIE + 48 <= AMPLI & 255  # (VIDES en remplit 48)
    r = []
    for n in range(8):
        for case in range(-16, 16):
            muette = case < 0 if n == 0 else case <= 0 and n == 7                           # (aucune note encore ; ou presque plus rien)
            v = 0 if muette else float(O.DAC[max(0, case)]) - centre(n)
            r.append(D.limite(D.JEU["s"], .5 + AFFICHAGE * v))
    return bytes(r)


def ampli():
    return bytes(int(round(63 * 10 ** (-a * K.PAS_DB / 20))) if a < 64 else 0 for a in range(65))


# --- le filtre : sa réponse, de 90 Hz à 7 kHz -----------------------------------------------------------------------
F_BAS, F_HAUT, PAR_OCTAVE, DESSOUS = 90, 7000, 5, 5.85     # 5 cases par octave, à partir de 5,85 octaves sous la coupure
DB_BAS, DB_HAUT = -27, 18


def reponse(q, bande, octave):
    """Le gain en dB, à tant d'octaves de la coupure ; q : l'amortissement."""
    x = 2. ** np.asarray(octave)
    return 20 * np.log10(x) * bande - 10 * np.log10((1 - x * x) ** 2 + (q * x) ** 2)


def hauteur(db):
    return np.clip((np.asarray(db) - DB_BAS) / (DB_HAUT - DB_BAS), 0, 1)


def courbes_filtre():
    """La hauteur (0 à 63) dans chaque case ; celle de la bosse montre son sommet."""
    r = b""
    for bande in 0, 1:
        for q in range(8):
            for i in range(64):
                o = (i + .5) / PAR_OCTAVE - DESSOUS
                x = [o] if abs(o) > .4 else np.linspace(o - .1, o + .1, 9)
                r += bytes([int(round(63 * float(np.max(hauteur(reponse(O.amort(2 * q), bande, x))))))])
    return r


def place_filtre():
    """(la première case x 256 si la coupure est au plus bas, ce que lui enlève un pas de coupure, et le pas d'une colonne quand il y en a 22, 32)"""
    grave = O.COUPE[0] * O.FE
    largeur = np.log2(F_HAUT / F_BAS)
    par_pas = np.log2(O.COUPE[-1] / O.COUPE[0]) / (2 * (len(O.COUPE) - 1))
    return tuple(int(round(256 * PAR_OCTAVE * v)) for v in (np.log2(F_BAS / grave) + DESSOUS, par_pas, largeur / 21, largeur / 31))


# --- les accords : le pas d'une colonne, pour chaque note ---------------------------------------------------------------
def pas_des_notes():
    """256 = un tour.  Le do 3 fait 11 colonnes, le do 4 la moitié ; plus haut et plus bas, on ramène d'une octave."""
    def pli(n):
        while n < 36:
            n += 12
        while n > 78:
            n -= 12
        return n
    return bytes(int(round(256 / 11 * 2 ** ((pli(n) - 60) / 12))) for n in range(128))


# --- les fiches des courbes, et la liste de chaque vue --------------------------------------------------------------------
# Une fiche : le releveur, un nombre pour lui, puis la première colonne (un octet de l'écran), ce qu'il faut lui ajouter pour trouver sa place
# dans les listes, la fin (même unité), l'encre, le nombre de colonnes jaunes ensuite, la base.
RELEVEURS = ["m_g_rien", "m_g_a", "m_g_b", "m_g_lfo", "m_g_sortie", "m_g_filtre", "m_g_env", "m_g_env2", "m_g_voix", "m_g_melange"]


def fiches():
    """(les fiches, les listes : des numéros de fiches, terminées par 255, et où commence celle de chaque vue ; d'abord les ondes, puis les accords)"""
    j, g, r, ou = D.JEU, D.REGLAGE, b"", {}

    def fiche(nom, releveur, nombre, c):
        nonlocal r
        ou[nom] = len(r) // 8
        r += bytes([RELEVEURS.index("m_g_" + releveur), nombre, c.octet, c.rang - c.octet & 255, c.octet + c.n1, D.OCTET[c.encre], c.n - c.n1, D.base(c)])
    fiche("a", "a", IMAGE_30, j["a"])
    fiche("b", "b", IMAGE_30, j["b"])
    fiche("f", "filtre", PLEIN_30, j["f"])
    fiche("e", "env", PLEIN_30, j["e"])
    fiche("s", "sortie", 0, j["s"])
    fiche("A", "a", IMAGE_38, g["haut"])
    fiche("B", "b", IMAGE_BAS, g["bas"])
    fiche("F", "filtre", PLEIN_38, g["filtre"])
    fiche("E", "env", PLEIN_38, g["env"])
    fiche("E2", "env2", PLEIN_30, g["env2"])
    fiche("V", "rien", 0, g["volume"])
    fiche("L", "lfo", IMAGE_38, g["haut"])
    fiche("D", "rien", 0, g["bas"])
    fiche("S", "sortie", 0, g["s"])
    for x, k in ("j", 0), ("g", 1):
        for i in range(3):
            fiche("%s%d" % (x, i), "voix", 32 * i, D.VOIX[k][i])
        fiche(x + "m", "melange", 0, D.MELANGE[k])
    riche = ["a s b s f s e s", "A S B S", "F S E2 S", "E S V", "L S D", "s"]
    accords = ["j0 j1 j2 jm"] + ["g0 g1 g2 gm"] * 4 + ["j0 j1 j2 jm"]        # (au disque, les voix ne sont pas tracées : VOIX)
    listes, debuts = {}, b""
    for l in riche + accords:
        if l not in listes:
            listes[l] = sum(len(x) for _, x in listes.values()), bytes(ou[n] for n in l.split()) + b"\xff"
        debuts += bytes([listes[l][0]])
    listes = b"".join(x for _, x in listes.values())
    assert len(listes) + len(debuts) <= 0x40
    return r, listes, debuts


# (ligne, bit) de chaque touche ; les noms sont ceux d'un clavier anglais, mais seule la place compte
BASSES = dict(Z=(8, 7), S=(7, 4), X=(7, 7), D=(7, 5), C=(7, 6), V=(6, 7), G=(6, 4), B=(6, 6), H=(5, 4), N=(5, 6), J=(5, 5), M=(4, 6),
              VIRGULE=(4, 7), L=(4, 4), POINT=(3, 7))
HAUTES = dict(Q=(8, 3), DEUX=(8, 1), W=(7, 3), TROIS=(7, 1), E=(7, 2), R=(6, 2), CINQ=(6, 1), T=(6, 3), SIX=(6, 0), Y=(5, 3), SEPT=(5, 1),
              U=(5, 2), I=(4, 3), NEUF=(4, 1), O=(4, 2), ZERO=(4, 0), P=(3, 3))
COMMANDES = dict(HAUT=(0, 0, HAUT), BAS=(0, 2, BAS), GAUCHE=(1, 0, GAUCHE), DROITE=(0, 1, DROITE), DEL=(9, 7, EFFACER), CLR=(2, 0, EFFACER),
                 RETURN=(2, 2, RETOUR), ENTER=(0, 6, RETOUR), ESC=(8, 2, ECHAP), ESPACE=(5, 7, ESPACE), TAB=(8, 4, TAB), COPY=(1, 1, COPIER),
                 F1=(1, 5, F1), F2=(1, 6, F1 + 1), F3=(0, 5, F1 + 2), F4=(2, 4, F1 + 3), F5=(1, 4, F1 + 4), F6=(0, 4, F1 + 5), F7=(1, 2, F1 + 6),
                 F8=(1, 3, F1 + 7))
DO_BAS, DO_HAUT = 48, 60


def page_touches():
    m = bytearray(256)
    _, listes, debuts = fiches()
    m[:len(listes) + len(debuts)] = listes + debuts
    m[0x40:0x4A] = b"\xff" * 10
    for do, rangee in ((DO_BAS, BASSES), (DO_HAUT, HAUTES)):
        for i, (l, b) in enumerate(rangee.values()):
            m[0x80 + 8 * l + b] = do + i
    for l, b, action in COMMANDES.values():
        m[0x80 + 8 * l + b] = action
    return bytes(m)


def zones():
    """{adresse : octets}"""
    z = {T_LIGNES: table_lignes(), CARTE << 8: cartes(), COURBES << 8: courbes_filtre(), CARTE_S << 8: carte_sortie(),
         ANCIEN << 8: bytes(D.base(c) for c in D.JEU.values() if c.base == "rien"), AMPLI: ampli(), TOUCHES << 8: page_touches()}
    occupe = sorted((a, a + len(d)) for a, d in z.items())
    assert all(b <= c for (_, b), (c, _) in zip(occupe, occupe[1:])) and occupe[-1][1] <= FIN
    return z


# --- le programme (voir tools/tranches.py) ---------------------------------------------------
VARIABLES = """
; --- l'écran et le clavier (tools/gen_ecran.py, tools/gen_fenetre.py) ------------------
rang:     db 0
touche:   db 0                  ; la note tenue sur le clavier du CPC
octave:   db 0
cible_n:  db 0,0,0              ; les touches du piano à allumer,
aff_n:    db 0,0,0              ;   celles qui le sont
aff_lien: db 0                  ; le voyant MIDI affiché
ev_touche: dw 0                 ; accords : une touche du CPC (force, note),
ev_tout:  db 0                  ;   ou tout relâcher
; --- les courbes
gr_x:     db 0                  ; celle qu'on trace : la prochaine colonne (0 : aucune),
gr_d:     db 0                  ;   ce qu'il faut ajouter pour trouver sa place dans les listes,
gr_fin:   db 0                  ;   la fin,
gr_c:     db 0                  ;   l'encre,
gr_2:     db 0                  ;   et combien de jaunes viendront ensuite
gr_debut: dw #B300              ; les courbes de cette vue,
gr_l:     dw #B300              ;   la prochaine,
gr_f:     dw 0                  ;   et la fiche de celle-ci
gr_b:     db 20                 ; les paires de tranches d'un passage,
gr_mod:   db 0                  ; 1 : cette vue montre une modulation, colonne par colonne,
gr_k:     db 0                  ;   arrivée là,
gr_dir:   db 0                  ;   et c'est elle qu'on trace
gr_v:     db 0
gr_m:     db 0                  ; accords : la voix que le mélange ajoute
aff_a:    dw #FFFF              ; ce que montrent les courbes : la page et la banque des images (ou du LFO),
aff_b:    dw #FFFF
aff_f:    dw #FFFF              ;   le filtre,
aff_e:    dw #FFFF,#FFFF        ;   l'enveloppe,
aff_v:    dw #FFFF,#FFFF,#FFFF  ;   le pas et le volume des trois voix,
aff_m:    dw #FFFF              ;   leur mélange, à refaire si ce n'est pas 0,
aff_s:    dw #FFFF              ;   et la sortie : 0 si c'était au silence
"""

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


# --- le tracé ------------------------------------------------------------------------------------------------------------
# BC = la colonne (un octet de l'écran), IYL = les paires de tranches qui restent pour ce passage, à peu près.  SP parcourt les adresses des
# lignes : aucun noyau appelé.  Une paire par colonne, une de plus si elle change d'une à cinq lignes, une par six lignes au-delà.
PASSAGE, NEUVE, SILENCE = 20, 48, 30          # paires par passage : pendant une note, d'ordinaire ou au premier tour d'une vue ; au silence (la note suivante peut arriver)

_LIGNE = "pop hl : add hl,bc : ld a,(hl) : xor e : ld (hl),a\n"
COLONNES = """
        .boucle
          ld a,c : &m_gi add a,0 : ld l,a : ld h,#%(ANCIEN)02X : ld a,(hl) : inc h : ld e,(hl) : sub e : dec h : ld (hl),e
          .court c                      ; de l'ancienne limite à la nouvelle, les lignes changent d'encre : D = combien, L = la première
            neg : ld d,a : ld a,e : sub d : ld l,a
          .sinon
            ld d,a : ld l,e
          .fin
          ld h,#%(LIGNES_2)02X : add hl,hl : ld sp,hl : &m_gc ld e,0 : ld a,d : cp 6
          .si nc
            .boucle
""" + _LIGNE * 6 + """
              dec iyl : ld a,d : sub 6 : ld d,a : cp 6
            .jusqua c
          .fin
          ld a,d : or a
          .si nz
""" + (_LIGNE + """
            dec d
            .court z                    ; (les suivantes ne changeront plus rien)
              ld e,d
            .fin
""") * 5 + """
          .fin
          inc c : ld a,c : &m_gf2 cp 0
          .saut_si z m_g_finie
          dec iyl : dec iyl
        .jusqua m
        ld sp,#%(PILE)04X
        .serre
        ld a,c : ld (gr_x),a
        .saut m_echange
"""
FINIE = """
        ld sp,#%(PILE)04X
        .serre
        ld a,(gr_dir) : or a
        .si nz                          ; c'était une modulation : place aux autres courbes
          xor a : ld (gr_dir),a
          .saut m_g_suite
        .fin
        ld hl,gr_2 : ld a,(hl) : ld (hl),0 : or a
        .si nz                          ; la fin d'une enveloppe est jaune
          ld hl,gr_fin : add a,(hl) : ld (hl),a : inc hl : ld (hl),#FF
        .sinon
          ld c,a
        .fin
        ld a,c : ld (gr_x),a
        .saut m_echange
"""

# Un passage : une colonne des modulations, si la vue en a ; puis la courbe commencée, ou le relevé de la suivante
_REPREND = """
        ld a,(gr_x) : or a
        .saut_si z m_g_suivante
        ld c,a : ld b,0 : ld a,(gr_d) : ld (m_gi+1),a : ld hl,(gr_fin) : ld a,l : ld (m_gf2+1),a : ld a,h : ld (m_gc+1),a
        .saut m_g_colonnes
"""
PASSE = """
        ld a,(muet) : or a : ld a,(gr_b)
        .court nz
          ld a,%(SILENCE)d
        .fin
        ld iyl,a : ld (budget),a : ld a,(gr_mod) : or a
        .saut_si nz m_g_direct
""" + _REPREND
SUITE = _REPREND
# La liste de la vue, sans fin.  Le releveur reçoit C = le nombre de sa fiche
SUIVANTE = """
        ld hl,(gr_l) : ld a,(hl) : inc a
        .court z
          ld a,%(PASSAGE)d : ld (gr_b),a : ld hl,(gr_debut)
        .fin
        ld a,(hl) : inc l : ld (gr_l),hl : ld l,a : ld h,0 : add hl,hl : add hl,hl : add hl,hl : ld de,m_g_fiches : add hl,de : ld (gr_f),hl
        ld a,(hl) : inc hl : ld c,(hl) : add a,a : ld l,a : ld h,0 : ld de,m_g_releveurs : add hl,de : ld a,(hl) : inc hl : ld h,(hl) : ld l,a
        .vers 31
        jp (hl)
"""
PAREILLE = """                          ; rien n'a changé : à la suivante, s'il reste du temps (au silence, une par passage : le clavier est lu plus souvent)
        ld a,(muet) : neg : cpl : and iyl : sub 4 : ld iyl,a
        .saut_si nc m_g_suivante
        .saut m_echange
"""
# Les limites voulues sont prêtes : on tracera au prochain passage
POSE = """
        ld hl,(gr_f) : inc hl : inc hl : ld de,gr_x : ldi : ldi : ldi : ldi : ldi
        .saut m_echange
"""

# --- les releveurs ------------------------------------------------------------------------------------------------------------
# IX = où écrire les limites voulues, B = combien de colonnes.  Garde C, DE
CADRE = """
        ld a,iyl : sub 12 : ld iyl,a                                       ; (ce que dure un relevé ; mesuré)
        ld hl,(gr_f) : inc hl : inc hl : ld b,(hl) : inc hl : ld a,(hl) : add a,b : ld ixl,a : ld ixh,#%(VOULU)02X
        inc hl : ld a,(hl) : inc hl : inc hl : add a,(hl) : sub b : ld b,a : add a,3 : and #FC : add a,ixl : ld (m_gf+1),a
"""
# Quatre colonnes par tour.  HL = la position x 256, SP = le pas, B = la page lue ; D = la carte, IYH = ce qu'on ajoute avant de la lire
RELEVE = """
        .boucle
""" + "".join("ld c,h : ld a,(bc) : add hl,sp : add a,iyh : ld e,a : ld a,(de) : ld (ix+%d),a\n" % k for k in range(4)) + """
          ld a,ixl : add a,4 : ld ixl,a : &m_gf cp 0
        .jusqua z
        ld sp,#%(PILE)04X
        .serre
        ld bc,#7FC0 : out (c),c
        .saut m_g_pose
"""
# D = la page de l'image, E = sa banque : si ce n'est pas celle qu'on montre, on la relève
IMAGE = """
        ld hl,(aff_%(o)s) : or a : sbc hl,de
        .saut_si z m_g_pareille
        ld (aff_%(o)s),de
        .saut m_g_image
"""
OSCILLATEUR = "ld a,(m_f%(o)s1+1) : ld d,a : ld a,(m_bk+1) : ld e,a\n"
FORME_LFO = "ld a,(s_lfof) : add a,#%(LFO0)02X : ld d,a : ld e,#C7\n"
LIT_IMAGE = """
        .appel m_g_cadre
        ld a,c : ld iyh,a : and 1 : add a,#%(CARTE)02X : ld h,a : ld l,d : ld a,b : ld c,e : ld b,#7F : out (c),c : ld b,l : ld d,h : cp 32 : ld hl,256*256/32
        .court nz
          ld hl,256*256/22
        .fin
        .large
        ld sp,hl : ld hl,0
        .saut m_g_releve
"""
# L'onde qui joue : de m_debj à m_fin.  Le pas : 256 x ses points / 46 (à très peu près), ou / 32
SORTIE = """
        ld a,(muet) : dec a : ld b,a : ld hl,aff_s : or (hl) : ld (hl),b
        .saut_si z m_g_pareille         ; (au silence, une fois suffit)
        .appel m_g_cadre
        ld a,(m_debj) : ld c,a : ld a,(m_fin) : sub c : inc a : ld l,a : ld h,0 : ld d,h : ld e,l : add hl,hl : add hl,hl : ld a,b : cp 32
        .court nz
          add hl,de : ld a,e : srl a : ld e,a : add hl,de : srl a : srl a : srl a : ld e,a : add hl,de
        .sinon
          add hl,hl
        .fin
        ld a,(m_n+1) : ld b,7
        .min b
        rrca : rrca : rrca : add a,16 : ld iyh,a : ld b,#%(ONDE)02X : ld d,#%(CARTE_S)02X
        .large
        ld sp,hl : ld h,c : ld l,0
        .saut m_g_releve
"""
# D = la réponse (sortie x 8 + résonance / 2), E = la coupure, de 0 à 62 ; 127 : le filtre laisse tout passer, une droite
FILTRE = """
        ld a,(s_type) : add a,a : add a,a : add a,a : ld d,a : ld hl,dcad : ld a,(m_fl2+1) : sub #40 : sub (hl)
        .court c
          xor a
        .fin
        ld e,a : ld a,(m_flq+1) : and 15 : ld b,a : srl a : or d : ld d,a : ld a,b : cp 15
        .court z
          ld de,#007F
        .fin
        ld hl,(aff_f) : or a : sbc hl,de
        .saut_si z m_g_pareille
        ld (aff_f),de
        .appel m_g_cadre
        ld a,c : ld iyh,a : ld c,b : ld a,d : ld d,0 : ld h,e : ld l,d : srl h : rr l : sbc hl,de : ld b,a : ex de,hl : ld hl,%(F_DEBUT)d : or a : sbc hl,de
        ld a,b : and 3 : rrca : rrca : add a,h : ld h,a : ld a,b : rrca : rrca : and 3 : add a,#%(COURBES)02X : ld b,a
        ld a,c : cp 32 : ld de,%(F_PAS_32)d
        .court nz
          ld de,%(F_PAS_22)d
        .fin
        ld a,(aff_f) : inc a
        .court m
          ld h,d : ld l,d : ld de,0 : ld h,d : ld l,d
        .fin
        .large
        ex de,hl : ld sp,hl : ex de,hl : ld d,#%(CARTE)02X+1
        .saut m_g_releve
"""

# Les enveloppes, à 64 ms par colonne, avec les tables et les vitesses du moteur.  HL = la phase, DE = son avance
_VITESSE = "add a,32 : ld l,a : ld h,#%(X)02X : ld e,(hl) : inc h : ld d,(hl)\n"
REGLEE = """                            ; HL = quatre réglages : ont-ils changé ?  Si oui (A = 1), tout est prêt
        ld de,aff_e : ld bc,#400
        .boucle 4
          ld a,(de) : xor (hl) : or c : ld c,a : ld a,(hl) : ld (de),a : inc hl : inc de : dec b
        .jusqua z
        ld a,c : or a
        .si nz
          ld hl,(gr_f) : inc hl : ld a,(hl) : ld iyh,a
          .appel m_g_cadre
          ld hl,(gr_f) : inc hl : inc hl : inc hl : ld a,(hl) : inc hl : add a,(hl) : ld (gr_v),a : ld bc,#7FC7 : out (c),c : ld a,1
        .fin
"""
_NEUVE = """
        ld hl,%(att)s
        .appel m_g_reglee
        or a
        .saut_si z m_g_pareille
        ld a,(gr_v) : ld (%(fin)s+1),a
"""
_FINIE = ".saut m_g_pose"
ENV = _NEUVE + """
        ld a,(s_att)
        """ + _VITESSE + """
        ld hl,1 : ld a,#%(ATTAQUE)02X : ld (m_ge1+1),a : ld a,64 : ld (m_ge2+1),a         ; (1 : la plus courte finit dès la première colonne)
        .appel m_g_volume
        ld a,(s_rel)
        """ + _VITESSE + """
        ld a,(gr_v) : add a,a : add a,a : ld h,a : ld l,0 : ld a,64 : ld (m_ge2+1),a : ld a,#%(DECLIN)02X : ld (m_ge1+1),a : ld a,(m_gf+1) : ld (m_ge3+1),a
        .appel m_g_volume
""" + _FINIE
VOLUME = """
        .boucle
          add hl,de
          .si c                         ; la fin de l'attaque : le déclin ; la fin du déclin : on y reste
            ld a,(m_ge1+1) : cp #%(DECLIN)02X : ld hl,#FFFF
            .si nz
              ld a,#%(DECLIN)02X : ld (m_ge1+1),a : ld a,(s_sus) : ld (m_ge2+1),a : ld a,(s_dec)
              """ + _VITESSE + """
              ld hl,0
            .fin
          .fin
          ld c,h : &m_ge1 ld b,#%(ATTAQUE)02X : ld a,(bc) : &m_ge2 ld b,64
          .min b
          ld (gr_v),a : add a,#%(AMPLI_L)02X : ld c,a : ld b,#%(AMPLI_H)02X : ld a,(bc) : add a,iyh : ld c,a : ld b,#%(CARTE)02X+1 : ld a,(bc) : ld (ix+0),a
          inc ixl : ld a,ixl : &m_ge3 cp 0
        .jusqua z
"""
# L'enveloppe 2 : cible + écart x EXPO, comme le moteur.  De 0 à 63, puis vers le maintien, puis vers 0
ENV2 = _NEUVE + """
        ld a,(s_att2)
        """ + _VITESSE + """
        ld hl,1 : ld a,-63 : ld (m_gd1+1),a : ld a,126 : ld (m_gd2+1),a
        .appel m_g_deux
        ld a,(s_rel2)
        """ + _VITESSE + """
        ld a,(gr_v) : ld (m_gd1+1),a : xor a : ld (m_gd2+1),a : ld h,a : ld l,a : ld a,(m_gf+1) : ld (m_gd3+1),a
        .appel m_g_deux
""" + _FINIE
DEUX = """
        .boucle
          add hl,de
          .si c
            ld a,(m_gd1+1) : ld hl,#FFFF : or a
            .si m                       ; la fin de l'attaque
              ld a,(s_sus2) : ld b,a : add a,a : ld (m_gd2+1),a : ld a,63 : sub b : ld (m_gd1+1),a : ld a,(s_dec2)
              """ + _VITESSE + """
              ld hl,0
            .fin
          .fin
          push hl : push de : ld l,h : ld h,#%(EXPO)02X : ld d,(hl) : &m_gd1 ld e,0
          ld a,d : add a,e : ld l,a : ld h,#%(SQ)02X : ld b,(hl) : ld a,d : sub e : ld l,a : ld a,b : sub (hl) : pop de : pop hl
          &m_gd2 add a,0 : srl a : ld (gr_v),a : add a,iyh : ld c,a : ld b,#%(CARTE)02X+1 : ld a,(bc) : add a,%(DESCEND)d : ld (ix+0),a
          inc ixl : ld a,ixl : &m_gd3 cp 0
        .jusqua z
"""

# Le volume, le LFO : une colonne à chaque passage, et la suivante s'efface
DIRECT = """
        ld hl,gr_k : ld a,(hl) : ld c,a : inc a : and 31 : ld (hl),a : ld a,c : add a,%(DIR_RANG)d : ld l,a : ld a,(vue) : cp 3
        .si z
          ld a,(e1_att) : add a,#%(AMPLI_L)02X : ld e,a : ld d,#%(AMPLI_H)02X : ld a,(de) : add a,%(PLEIN_30)d : ld e,a : ld d,#%(CARTE)02X+1 : ld a,(de) : add a,%(DESCEND)d
          ld e,a : ld d,%(BASE_VOLUME)d
        .sinon
          ld a,(lfo) : add a,%(IMAGE_BAS)d : ld e,a : ld d,#%(CARTE)02X : ld a,(de) : ld e,a : ld d,%(BASE_LFO)d
        .fin
        ld h,#%(VOULU)02X : ld (hl),e : inc l : ld (hl),d : ld a,c : add a,%(DIR_OCTET)d : ld c,a : ld b,0 : add a,2 : cp %(DIR_OCTET)d+33
        .court z
          dec a
        .fin
        ld (m_gf2+1),a : ld a,%(DIR_RANG)d-%(DIR_OCTET)d&255 : ld (m_gi+1),a : ld a,#0F : ld (m_gc+1),a : ld a,1 : ld (gr_dir),a
        .saut m_g_colonnes
"""

# --- les accords : trois carrés, et leur somme ---------------------------------------------------------------------------------
QUARANTE = """                          ; 48 fois C, à partir de HL
        ld a,iyl : sub 6 : ld iyl,a : ld b,3
        .boucle 3
""" + "          ld (hl),c : inc l\n" * 16 + """
          dec b
        .jusqua z
"""
CARRE = """                             ; ajoute 0 ou C à 50 limites ; E = l'avance par colonne ; on commence en haut
        ld d,0 : ld b,10
        .boucle 10
""" + "          ld a,d : add a,e : ld d,a : rla : sbc a,a : and c : add a,(hl) : ld (hl),a : inc l\n" * 5 + """
          dec b
        .jusqua z
"""
VOIX = """
        ld b,0 : ld hl,#%(VOIX)04X+%(v_hal)d : add hl,bc : ld e,(hl) : inc hl : ld d,(hl) : ld hl,#%(VOIX)04X+%(v_veut)d : add hl,bc : ld b,(hl)
        ex de,hl : add hl,hl : add hl,hl : add hl,hl : add hl,hl : ld l,h : ld h,0 : ld de,m_g_notes : add hl,de : ld e,(hl) : ld d,b      ; E = le pas, D = le volume
        ld a,c : rrca : rrca : rrca : rrca : ld c,a : ld b,0 : ld hl,aff_v : add hl,bc : ld a,(hl) : cp e : ld (hl),e : inc hl : ld a,(hl) : ld (hl),d
        .court z
          cp d
        .fin
        .saut_si z m_g_pareille
        ld a,1 : ld (aff_m),a : ld a,(vue) : cp 5
        .saut_si z m_g_fin
        ld a,d : inc a : ld c,a : add a,a : add a,a : add a,c : srl a : srl a : srl a : ld d,a              ; de 0 à 10 lignes, en haut et en bas
        ld hl,(gr_f) : inc hl : inc hl : ld a,(hl) : inc hl : add a,(hl) : ld bc,4 : add hl,bc : ld c,(hl) : ld l,a : ld h,#%(VOULU)02X : ld a,c : sub d : ld c,a : ld a,d : or a
        .court z
          inc c
        .fin
        push hl : push de
        .appel m_g_quarante
        pop de : pop hl : ld c,d : sla c
        .appel m_g_carre
        .saut m_g_pose
"""
# Une voix à chaque passage.  On part de la somme des trois en haut ; la base n'est jamais atteinte, pour que rien ne disparaisse
_QUART = "ld a,(aff_v+%d) : inc a : srl a : srl a"
MELANGE = """
        ld a,(aff_m) : or a
        .saut_si z m_g_pareille
        ld hl,(gr_l) : dec l : ld (gr_l),hl : ld a,(gr_m) : or a
        .si z
          """ + _QUART % 1 + " : ld b,a : " + _QUART % 3 + " : add a,b : ld b,a : " + _QUART % 5 + """ : add a,b : ld b,a : cpl : and 1 : sub b : ld b,a
          ld hl,(gr_f) : ld de,7 : add hl,de : ld a,(hl) : add a,b : ld c,a : ld hl,#%(VOULU)02X00+%(RANG_SORTIE)d
          .appel m_g_quarante
        .fin
        ld a,(gr_m) : add a,a : ld c,a : ld b,0 : ld hl,aff_v : add hl,bc : ld e,(hl) : inc hl : ld a,(hl) : inc a : srl a : srl a : add a,a : ld c,a
        ld hl,#%(VOULU)02X00+%(RANG_SORTIE)d
        .appel m_g_carre
        ld hl,gr_m : ld a,(hl) : inc a : ld (hl),a : cp 3
        .saut_si nz m_g_fin
        xor a : ld (hl),a : ld (aff_m),a : ld hl,(gr_l) : inc l : ld (gr_l),hl
        .saut m_g_pose
"""

# --- quand la vue change ----------------------------------------------------------------------------------------------------------
NOUVELLE = """                          ; la liste des courbes de cette vue ; tout sera relevé
        xor a : ld (gr_x),a : ld (gr_m),a : ld (gr_k),a : dec a : ld l,a : ld h,a
""" + "        ld (%s),hl\n" * 10 % ("aff_a", "aff_b", "aff_f", "aff_e", "aff_e+2", "aff_v", "aff_v+2", "aff_v+4", "aff_m", "aff_s") + """
        ld a,(aff_poly) : ld b,a : add a,a : add a,b : add a,a : ld hl,vue : add a,(hl) : add a,%(DEBUTS)d : ld l,a : ld h,#%(TOUCHES)02X : ld l,(hl)
        ld (gr_debut),hl : ld (gr_l),hl : ld a,(aff_poly) : add a,a : add a,a : add a,a : ld hl,vue : add a,(hl) : sub 3 : cp 2 : sbc a,a : ld (gr_mod),a : ld a,%(NEUVE)d : ld (gr_b),a
        .saut m_echange
"""
# L'écran vient d'être effacé : les colonnes sont vides (celles de la sortie ont pu rester : ef_tout)
VIDES = """
        ld hl,(gr_debut)
        .boucle
          push hl : ld l,(hl) : ld h,0 : add hl,hl : add hl,hl : add hl,hl : ld de,m_g_fiches+2 : add hl,de : ld a,(hl) : inc hl : add a,(hl) : ld de,4 : add hl,de : ld c,(hl)
          ld l,a : ld h,#%(ANCIEN)02X : cp %(RANG_SORTIE)d : sbc a,a : ld b,a : ld a,(ef_tout) : or b
          .si nz                        ; (48 à la fois : la courbe d'après remet les siennes)
            .appel m_g_quarante
          .fin
          pop hl : inc l : ld a,(hl) : inc a
        .jusqua z
        xor a : ld (ef_tout),a
        .saut m_t_zone
"""


def valeurs(G):
    """Les nombres des textes ci-dessus (G : gen_moteur)."""
    debut, _, pas_22, pas_32 = place_filtre()
    assert place_filtre()[1] == 127           # (128 - 1 : FILTRE)
    return dict(A.V, VOIX=A.VOIX, ANCIEN=ANCIEN, VOULU=VOULU, LIGNES_2=T_LIGNES >> 9, PILE=PILE, PASSAGE=PASSAGE, NEUVE=NEUVE, SILENCE=SILENCE, CARTE=CARTE,
                CARTE_S=CARTE_S, COURBES=COURBES, ONDE=ONDE, LFO0=G.LFO0, X=G.X, ATTAQUE=G.ATTAQUE, DECLIN=G.DECLIN, EXPO=G.EXPO, SQ=G.SQ,
                AMPLI_L=AMPLI & 255, AMPLI_H=AMPLI >> 8, PLEIN_30=PLEIN_30, IMAGE_BAS=IMAGE_BAS, DESCEND=DESCEND, F_DEBUT=debut, F_PAS_22=pas_22, F_PAS_32=pas_32,
                DIR_RANG=D.REGLAGE["volume"].rang, DIR_OCTET=D.REGLAGE["volume"].octet, BASE_VOLUME=D.base(D.REGLAGE["volume"]), BASE_LFO=D.base(D.REGLAGE["bas"]),
                RANG_SORTIE=D.RANG_SORTIE, TOUCHES=TOUCHES, DEBUTS=len(fiches()[1]))


def tracer(c, G):
    """Pose les courbes, dans les deux parties qui restent visibles quand une banque est dans la fenêtre."""
    v, P, bas = valeurs(G), 32, c.l
    noms = ["m_j_suite", "m_g_suite", "m_g_suivante", "m_g_pareille", "m_g_pose", "m_g_direct", "m_g_image", "m_g_releve", "m_g_colonnes",
            "m_g_fin", "m_c_courbes", "m_z_listes"] + RELEVEURS
    c.points.update({n: (P, None) for n in noms})
    c.points["m_g_colonnes"], c.points["m_g_releve"] = (COLONNES_P, None), (RELEVE_P, None)

    def pose(ou, nom, texte, serre=True, **w):
        c.l = ou
        c.entree(nom, c.points[nom][0])
        c.serrer(serre)
        c.controle(texte % dict(v, **w))
        c.serrer(False)

    def sous(ou, nom, texte, serre=True):
        c.l = ou
        c.serrer(serre)
        c.sous(nom, 36, texte % v)
        c.serrer(False)
    un, deux = c.courbes, c.haut
    sous(un, "m_g_cadre", CADRE)
    sous(un, "m_g_quarante", QUARANTE)
    sous(un, "m_g_carre", CARRE)
    sous(deux, "m_g_reglee", REGLEE)
    sous(deux, "m_g_volume", VOLUME)
    sous(deux, "m_g_deux", DEUX)
    pose(un, "m_g_colonnes", COLONNES, False)
    pose(un, "m_g_finie", FINIE, False)
    pose(un, "m_g_releve", RELEVE, False)
    for nom, texte in ("m_j_suite", PASSE), ("m_g_suite", SUITE), ("m_g_suivante", SUIVANTE), ("m_g_pareille", PAREILLE), ("m_g_pose", POSE):
        pose(un, nom, texte)
    pose(un, "m_g_rien", ".saut m_g_suivante")
    pose(un, "m_g_fin", ".saut m_echange")
    pose(deux, "m_g_a", OSCILLATEUR + IMAGE, o="a")
    pose(deux, "m_g_b", OSCILLATEUR + IMAGE, o="b")
    pose(un, "m_g_lfo", FORME_LFO + IMAGE, o="a")
    pose(un, "m_g_filtre", FILTRE)
    for nom, texte in ("m_g_image", LIT_IMAGE), ("m_g_sortie", SORTIE), ("m_g_direct", DIRECT):
        pose(deux, nom, texte)
    pose(un, "m_g_env", ENV, att="s_att", fin="m_ge3")
    pose(un, "m_g_env2", ENV2, att="s_att2", fin="m_gd3")
    pose(un, "m_g_voix", VOIX)
    pose(un, "m_g_melange", MELANGE)
    pose(un, "m_c_courbes", NOUVELLE)
    pose(un, "m_z_listes", VIDES)
    r = fiches()[0]
    octets = lambda nom, x: ["%s:" % nom] + ["        db " + ",".join("#%02X" % b for b in x[i:i + 32]) for i in range(0, len(x), 32)]      # noqa: E731
    deux += octets("m_g_fiches", r)
    bas += octets("m_g_notes", pas_des_notes())
    deux += ["m_g_releveurs:"] + ["        dw " + ",".join(RELEVEURS)]


COLONNES_P, RELEVE_P = 32, 32                 # les calages les plus rapides (essayés tous)


def ecran(c):
    """Pose les courbes et la fenêtre dans le moteur (c : gen_moteur.Moteur).  m_j_suite : un passage de courbes."""
    import gen_fenetre as F
    import gen_moteur as G
    c.points["m_fen"] = (F.P, None)
    c.controle("""
        ld bc,#7FC0 : out (c),c
        .saut m_fen
    """)
    bas = c.l
    c.points["m_t_zone"] = (F.P, None)
    tracer(c, G)
    F.fenetre(c)
    c.l = bas
    with open(os.path.join(os.path.dirname(HERE), "src", "disque.asm"), encoding="utf-8") as f:
        disque = "DQ_PERSO  equ #%04X\nDQ_LG     equ %d\nDQ_TAMPON equ #%04X\nDQ_GRAINE equ #%02X\n" % (
            F.PERSO, S.LG + S.LG_NOM, ONDE << 8, S.GRAINE) + f.read()
    c.haut += (QUITTE + disque).split("\n")


if __name__ == "__main__":
    for a, d in sorted(zones().items()):
        print("#%04X-#%04X  %4d octets" % (a, a + len(d) - 1, len(d)))
