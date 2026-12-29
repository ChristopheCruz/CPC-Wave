"""gen_fenetre.py : le clavier du CPC, la liste des sons et l'éditeur, pendant que le son joue.

Tout ceci tient dans la mémoire normale, derrière la fenêtre des banques
(#4000-#7FFF) : 8 Ko de programme et de textes, puis 128 sons de 64 octets.  Le
moteur (tools/gen_moteur.py) y vient après chaque onde calculée, pour une
trentaine de tranches de 64 µs :

    les touches     cinq lignes du clavier sur neuf
    modulations     une colonne : volume, enveloppe 2, LFO (l'autre fois)
    une tâche       une touche du piano, une commande, trois lettres à l'écran,
                    ou un morceau de courbe (tools/gen_ecran.py)

L'écran de texte est fait de 27 « lignes » de 13 lettres au plus.  Une tâche
fabrique la ligne à montrer, les suivantes dessinent les lettres qui ont changé.
Toute modification se résume donc à dire quelle ligne est à refaire (sale).

Les noyaux sont appelés par RST : un octet au lieu de dix-huit.
"""
import dessin as D
import gen_ecran as E
import reglages as R
import textes as X
from sons import CHAMPS, LG

FENETRE, SONS = 0x4000, 0x6000
AFFICHE, TAMPON = 0x5E50, 0x5E40              # les lettres affichées (27 x 16), la ligne en préparation
PAGE_L = 0xB1                                 # une page de tables, et les places libres de deux autres (E.T_DIV)
TEINTES, FRAPPE, DIVERS = E.T_DIV << 8 | 0x40, E.T_DIV << 8 | 0x90, E.T_DIV + 1 << 8 | 0x40
P = 32                                        # phase où commencent les morceaux
E_SOUS = 36                                   # et les sous-programmes
E_LETTRE, DESSIN_P = 35, 95                   # le calage le plus rapide pour dessiner une lettre (essayés tous)
DELAI, INTERVALLE = 1560, 280                 # répétition des touches, en pas de 256 µs : 0,4 s puis 14 fois par seconde

# --- les lignes de texte : octet, rangée, combien de lettres ---------------------------------
SEGMENTS = [(0, D.LISTE + i, 13) for i in range(16)] + [(D.GAUCHE, 0, 13)]
_x = 0
for _l in X.AIDE_LARGE:
    SEGMENTS.append((2 * _x, 24, _l))
    _x += _l if _l == 7 else _l if _l == 12 else _l + 1
SEGMENTS += [(D.GAUCHE, D.R_OSC - 1, 13), (D.DROITE, D.R_OSC - 1, 10), (D.GAUCHE, D.R_FILTRE - 1, 13),
             (D.DROITE, D.R_FILTRE - 1, 4), (D.DROITE + 8, D.R_FILTRE - 1, 4), (D.DROITE + 16, D.R_FILTRE - 1, 4)]
S_TITRE, S_AIDE, S_CADRES = 16, 17, 21
assert len(SEGMENTS) == 27
# les textes tout prêts, 14 octets chacun
T_TITRES, T_AIDES, T_CADRES, T_PAGES, T_MESSAGES = 0, 8, 24, 36, 48
LISTE_SAC = 1 << S_TITRE - 16                 # (dans le troisième octet de sale)
AIDE_SAC, CADRES_SAC = 0x1E, 0xE0             # l'aide ; les cadres (et 7 dans le quatrième octet)


def textes_prets():
    lignes = X.titres() + X.aides() + X.cadres() + X.titres_pages() + [X.Ligne(m, X.JAUNE) for m in X.MESSAGES]
    return b"".join(l.octets() for l in lignes)


def table_segments():
    r = b""
    for octet, rangee, large in SEGMENTS:
        a = E.adresse(octet, rangee)
        assert all((a + 2 * i & 255) != 255 for i in range(large))       # une lettre ne change pas de page
        r += a.to_bytes(2, "little") + bytes([large])
    return r


# Les couples (fond, lettre), et les deux couples de chaque sorte de ligne : avant, puis après la place donnée par le style
M, J, C, B = 0x00, 0xF0, 0x0F, 0xFF                                      # quatre points de chaque encre
COUPLES = [(M, C), (M, B), (J, M), (M, J), (C, M)]
SORTES = [(0, 1), (1, 0), (2, 2), (3, 3), (0, 4)]


def teintes():
    """Pour chaque couple : quatre points d'une lettre -> l'octet de l'écran."""
    return b"".join(bytes((f & ~(n * 17) | e & (n * 17)) & 255 for n in range(16)) for f, e in COUPLES)


def sortes():
    return bytes((TEINTES & 255) + 16 * c for l in SORTES for c in l)


BCD = bytes((0x00, 0x16, 0x32, 0x48, 0x64, 0x80, 0x96))                  # 16 x n, en décimal

# --- les tables : juste avant le tampon (le programme a ce qui reste), et ailleurs ----------------------
def tables():
    """(première adresse dans la fenêtre, {nom : (adresse, octets)})"""
    d = dict(POLICE=X.POLICE, PRETS=textes_prets(), FICHES=R.table_reglages(), MOTS=R.table_mots(), TEMPS=R.table_temps(), HERTZ=R.table_hertz())
    page = dict(PAGES=R.table_pages(), FAMILLES=R.table_familles(), BCD=BCD, SORTES=sortes())
    divers = dict(SEGMENTS=table_segments(), ACTIONS=b"".join(X.coder(x, 12) for x in X.ACTIONS))
    debut = TAMPON - sum(len(x) for x in d.values())
    r = {}
    for a, groupe, fin in (debut, d, TAMPON), (PAGE_L << 8, page, PAGE_L + 1 << 8), (DIVERS, divers, DIVERS & 0xFF00 | E.MELANGE):
        for nom, x in groupe.items():
            r[nom] = a, x
            a += len(x)
        assert a <= fin, (list(groupe), hex(a))
    return debut, r


TEXTES, TABLES = tables()
ADR = {n: a for n, (a, _) in TABLES.items()}

# Les touches qui écrivent un nom : ici un clavier anglais ; le chargeur y met les lettres du vrai clavier.
CHIFFRES = dict(zip("1234567890", ((8, 0), (8, 1), (7, 1), (7, 0), (6, 1), (6, 0), (5, 1), (5, 0), (4, 1), (4, 0))))
PAVE = (("9", (0, 3)), ("0", (1, 7)), (".", (0, 7)))                    # (f1 à f8 sont des commandes)
LETTRES = dict(zip("QWERTYUIOPASDFGHJKLZXCVBNM", (
    (8, 3), (7, 3), (7, 2), (6, 2), (6, 3), (5, 3), (5, 2), (4, 3), (4, 2), (3, 3), (8, 5), (7, 4), (7, 5), (6, 5), (6, 4), (5, 4), (5, 5), (4, 5),
    (4, 4), (8, 7), (7, 7), (7, 6), (6, 7), (6, 6), (5, 6), (4, 6))))
AUTRES = {"-": (3, 1), ".": (3, 7)}


def table_frappe():
    m = bytearray(80)
    for lettre, (l, b) in [*CHIFFRES.items(), *((k.lower(), v) for k, v in LETTRES.items()), *AUTRES.items(), *PAVE]:
        m[8 * l + b] = X.CODE[lettre]
    return bytes(m)


def zones():
    """{adresse : octets}, à poser après celles de gen_ecran (E.T_DIV ne sert qu'aux bouts)."""
    z = dict(TABLES.values())
    z.update({TEINTES: teintes(), FRAPPE: table_frappe()})
    z[AFFICHE] = b"".join(b"\xff" * n + bytes(15 - n) + b"\xff" for _, _, n in SEGMENTS)       # (255 : jamais dessinée ; voir gen_donnees.py)
    assert AFFICHE + 16 * len(SEGMENTS) <= SONS and TAMPON % 16 == 0 == AFFICHE % 16 and TEINTES % 16 == 0
    occupe = sorted((a, a + len(d)) for a, d in z.items())
    assert all(b <= c for (_, b), (c, _) in zip(occupe, occupe[1:]))
    return z


# --- le programme (voir tools/tranches.py) -----------------------------------------------------------
ATTENTE = """
        ld a,(lien_ok) : rrca : rrca : ld e,a : ld a,#F5 : in a,(#FF) : cpl : and e
        .si nz                          ; BUSY à 0 : une note attend, elle passe d'abord
          .saut m_echange
        .fin
"""

# Les lignes 0, 1, 2 et 8 à chaque passage : les flèches, RETURN, f1 à f8, ESC et TAB ; une frappe brève est vue même
# pendant une note grave.  Des lignes 3 à 7, une à chaque passage ; deux sans le MIDI, ou quand l'onde est longue.
# (6 NOP entre deux lectures : pas plus !)
CLAVIER = """
        ld a,(rebond) : ld b,a : ld a,(muet) : neg : and b : ld (rebond),a
        .si nz                          ; (au silence, dix millisecondes après chaque touche : un rebond ne compte pas)
          dec a : ld (rebond),a
        .sinon
        ld e,#40
        .appel m_touches
        ld (#%(LU)04X),a : ld e,#41
        .appel m_touches
        ld (#%(LU)04X+1),a : ld e,#42
        .appel m_touches
        ld (#%(LU)04X+2),a : ld e,#48
        .appel m_touches
        ld (#%(LU)04X+3),a : &m_tx ld e,#43
        .appel m_touches
        ld (#%(LU)04X+4),a : ld (#%(LU)04X+5),a
        ld a,(m_tx+1) : ld ixl,a : ld ixh,a : ld b,a
        ld a,(m_fe+1) : cp 256-64 : sbc a,a : cpl : ld hl,lien_ok : and (hl)
        .si z
          ld a,b : add a,2 : cp #48
          .court nc
            sub 5
          .fin
          ld ixh,a : ld e,a
          .appel m_touches
          ld (#%(LU)04X+5),a
        .fin
        ld a,(mode) : cp 2 : ld b,#43
        .court z                        ; (la ligne 9 ne sert qu'à écrire un nom)
          ld b,#49
        .fin
        ld a,ixl : inc a : cp #48
        .court z
          ld a,b
        .fin
        cp #4A
        .court z
          ld a,#43
        .fin
        ld (m_tx+1),a
        ld de,#%(LU)04X : ld hl,#%(TOUCHES)02X40 : ld a,(de) : xor (hl)
        .court z
          inc e : inc l : ld a,(de) : xor (hl)
        .fin
        .court z
          inc e : inc l : ld a,(de) : xor (hl)
        .fin
        .court z
          inc e : ld l,#48 : ld a,(de) : xor (hl)
        .fin
        .court z
          inc e : ld a,ixl : ld l,a : ld a,(de) : xor (hl)
        .fin
        .court z
          inc e : ld a,ixh : ld l,a : ld a,(de) : xor (hl)
        .fin
        .si nz                          ; une touche a bougé
          ld c,a
          ld a,5 : ld (rebond),a
          ld a,c : neg : and c : ld b,a                       ; une seule à la fois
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
          ld a,l : add a,a : add a,a : add a,a : add a,e : or #80 : ld l,a : ld b,(hl)
          ld a,(mode) : cp 2 : ld a,b
          .si z                         ; on écrit un nom : toute touche qui n'est pas une commande
            cp #80
            .si c
              ld a,c : or a
              .court z
                ld a,l : sub 127 : ld (frappe),a
              .fin
              ld a,c : or 1 : ld c,a : ld b,0       ; (et c'est tout)
            .fin
          .fin
          ld a,b : cp #80
          .si nc
            ld a,c : or a
            .si z                       ; une commande ; certaines se répètent
              ld a,b : ld (cmd),a : cp #%(REPETES)02X
              .court nc
                xor a
              .fin
              ld (rep_c),a : ld hl,%(DELAI)d : ld (rep_t),hl : xor a : ld (rep_n),a
            .sinon
              ld hl,rep_c : ld a,b : cp (hl)
              .court z
                ld (hl),0
              .fin
            .fin
          .sinon
            or a
            .si nz                      ; une note
              ld a,(octave) : add a,b : ld e,a : ld a,(s_banque) : or a
              .si nz
                ld a,c : or a : ld hl,touche
                .si z
                  ld (hl),b : ld a,e : ld (note),a
                  ld a,25 : ld (velo),a : ld a,128 : ld (porte),a : ld a,1 : ld (neuve),a
                .sinon
                  ld a,b : cp (hl)
                  .court z              ; (la dernière enfoncée)
                    xor a : ld (hl),a : ld (porte),a
                  .fin
                .fin
              .sinon                    ; un son à accords : chaque touche compte
                ld a,c : or a : ld d,32+25
                .court nz
                  ld d,64
                .fin
                ld (ev_touche),de
              .fin
            .fin
          .fin
        .fin
        .fin
"""

# Une touche tenue se répète : le temps passé depuis la dernière fois, d'après la taille de l'onde
REPETE = """
        ld a,(rep_c) : or a
        .si nz
          ld a,(muet) : or a : ld e,10
          .si z
            ld a,(m_fe+1) : neg : ld e,a : srl a : srl a : ld d,a : ld a,e : sub d : add a,19 : ld e,a
          .fin
          ld d,0 : ld hl,(rep_t) : or a : sbc hl,de : ld (rep_t),hl
          .si c
            ld hl,%(INTERVALLE)d : ld (rep_t),hl
            ld a,(rep_c) : ld (cmd),a : ld hl,rep_n : ld a,(hl) : cp 20
            .court c
              inc (hl)
            .fin
          .fin
        .fin
"""

# La touche du piano à montrer, quand une seule note joue (les accords s'en occupent : tools/gen_accords.py)
PIANO_SEUL = """
        ld a,(porte) : rla : sbc a,a : ld hl,v_note : and (hl) : ld e,a : ld a,(s_banque) : or a
        .court nz
          ld a,e : ld (cible_n),a
        .fin
"""

# La tâche de cette ligne : la dernière condition remplie l'emporte.  Le plus souvent, aucune : un morceau de courbe.
CHOIX = """
        ld hl,(cible_n) : ld bc,(aff_n) : or a : sbc hl,bc : ld a,h : or l : ld hl,(cible_n+1) : ld bc,(aff_n+1) : or a : sbc hl,bc : or h : or l : ld d,a
        ld a,(lien_ok) : ld hl,aff_lien : xor (hl) : or d : ld d,a : ld a,(son) : ld hl,aff_son : xor (hl) : or d
        ld hl,(sale) : or h : or l : ld hl,(sale+2) : or h : or l : ld hl,a_faire : or (hl) : inc hl : or (hl) : inc hl : or (hl) : inc hl : or (hl)
        ld hl,m_j_suite
        .si nz
          ld de,m_j_lien
          ld a,(enreg) : or a
          .court nz
            ld de,m_j_disque
          .fin
          ld hl,(sale) : ld a,h : or l : ld hl,(sale+2) : or h : or l : ld hl,pa_et : or (hl)
          .court nz
            ld de,m_j_texte
          .fin
          ld a,(son) : ld hl,aff_son : cp (hl)
          .court nz
            ld de,m_j_son
          .fin
          ld a,(cmd) : ld hl,frappe : or (hl)
          .court nz
            ld de,m_j_cmd
          .fin
          ld hl,(cible_n) : ld bc,(aff_n) : or a : sbc hl,bc : ld a,h : or l : ld hl,cible_n+2 : ld b,(hl) : ld hl,aff_n+2 : ld c,a : ld a,b : xor (hl) : or c
          .court nz
            ld de,m_j_note
          .fin
          ex de,hl
        .fin
""" + ATTENTE + """
        .vers 31
        jp (hl)
"""

NOTE = """                              ; une touche du piano à éteindre ou à allumer
        ld hl,aff_n : ld de,cible_n
        ld a,(de) : cp (hl)
        .court z
          inc hl : inc de : ld a,(de) : cp (hl)
        .fin
        .court z
          inc hl : inc de
        .fin
        ld a,(hl) : or a
        .court z
          ld a,(de) : ld (hl),a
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
        sub 36 : add a,a : add a,a : ld l,a : ld h,#%(PIANO)02X
        ld e,(hl) : inc l : ld d,(hl) : inc l : ld b,(hl) : inc l : ld c,(hl) : ex de,hl
        ld ixl,2
        .boucle
""" + """
          ld a,(hl) : xor b : ld (hl),a : inc l : ld a,(hl) : xor c : ld (hl),a : dec l : ld a,h : add a,8 : ld h,a
""" * 8 + """
          ld de,#C050 : add hl,de : dec ixl
        .jusqua z
        ld de,#37B0 : add hl,de : ld a,(hl) : xor b : ld (hl),a : inc l : ld a,(hl) : xor c : ld (hl),a      ; (pas la dernière ligne)
        .saut m_echange
"""

LIEN = """                              ; le voyant MIDI
        ld a,(lien_ok) : ld (aff_lien),a : or a
        .court nz
          ld a,#F0
        .fin
        ld hl,#%(VOYANT)04X : ld (hl),a : inc l : ld (hl),a : set 3,h : ld (hl),a : dec l : ld (hl),a
        ld h,#%(VOYANT4)02X : ld (hl),a : inc l : ld (hl),a : set 3,h : ld (hl),a : dec l : ld (hl),a
        .saut m_echange
"""

# --- les textes ---------------------------------------------------------------------------------------
# A = une ligne du panneau (0 à 15) : à refaire.  Perd A, B, C, H, L
MARQUE = """
        ld c,a : and 7 : ld b,a : ld a,1 : bit 0,b
        .court nz
          add a,a
        .fin
        bit 1,b
        .court nz
          add a,a : add a,a
        .fin
        bit 2,b
        .court nz
          rlca : rlca : rlca : rlca
        .fin
        ld hl,sale : bit 3,c
        .court nz
          inc hl
        .fin
        or (hl) : ld (hl),a
"""

# Un autre son : sa ligne, l'ancienne, ou tout le panneau
AUTRE_SON = """
        ld a,(son) : ld hl,aff_son : ld b,(hl) : ld (hl),a : ld c,a
        ld a,(mode) : ld d,a : ld a,b : xor c : and #F0 : or d
        .si nz
          ld hl,#FFFF : ld (sale),hl : ld hl,sale+2 : ld a,(hl) : or #%(LISTE_SAC)02X : ld (hl),a
          ld a,1 : ld (sel),a : dec a : ld (ed_page),a : ld (message),a
          ld a,(mode) : cp 2
          .court z
            ld a,1 : ld (mode),a
          .fin
          ld hl,sale+2 : ld a,(hl) : or #%(AIDE_SAC)02X : ld (hl),a
        .sinon
          push bc : ld a,b
          .appel m_marque
          pop bc : ld a,c
          .appel m_marque
        .fin
        ld a,(s_banque) : or a : ld a,0
        .court z
          inc a
        .fin
        ld hl,aff_poly : cp (hl)
        .si nz                          ; les titres des cadres changent, et ce qu'on y dessine
          ld (hl),a : ld hl,sale+2 : ld a,(hl) : or #%(CADRES_SAC)02X : ld (hl),a : inc hl : ld (hl),7
          ld a,(aff_poly) : or a : ld hl,taches : ld a,taches_fin&255
          .court nz
            ld hl,vo_taches : ld a,vo_fin&255
          .fin
          ld (tache),hl : ld (tache_d),hl : ld (tache_f),a : ld a,#FF : ld (vo_n),a : ld (vo_m),a
          inc a : ld h,a : ld l,a : ld (aff_a),hl : ld (aff_b),hl : ld (aff_f),hl
        .fin
        .saut m_echange
"""

# Une ligne est en cours de dessin, ou bien on fabrique la première qui est à refaire
TEXTE = """
        ld a,(pa_et) : or a
        .saut_si nz m_t_dessin
        ld hl,sale : ld b,a : ld a,(hl) : or a
""" + """
        .court z
          inc hl : ld a,b : add a,8 : ld b,a : ld a,(hl)
        .fin
        or a
""" * 3 + """
        ld c,a : neg : and c : ld d,a : xor (hl) : ld (hl),a : ld a,d : and #AA
        .court nz
          inc b
        .fin
        ld a,d : and #CC
        .court nz
          inc b : inc b
        .fin
        ld a,d : and #F0
        .court nz
          ld a,b : add a,4 : ld b,a
        .fin
        ld a,b : ld (pa_seg),a : ld l,a : ld h,0 : ld d,h : ld e,l : add hl,hl : add hl,de : ld de,SEGMENTS : add hl,de
        ld e,(hl) : inc hl : ld d,(hl) : inc hl : ld a,(hl) : ld (pa_ecran),de : ld (pa_large),a
        ld l,b : ld h,0 : add hl,hl : add hl,hl : add hl,hl : add hl,hl : ld de,#%(AFFICHE)04X : add hl,de : ld (pa_aff),hl
        ld a,b : cp 16
        .si c
          ld a,(mode) : dec a : cp 2
          .saut_si nc m_t_liste
          .saut m_t_reglage
        .fin
        sub %(S_AIDE)d
        .si c                           ; le titre : la banque, ou le nom du son modifié
          ld a,(mode) : dec a : cp 2
          .si c
            ld hl,s_nom : ld de,#%(TAMPON)04X
""" + "ld a,(hl) : inc hl : ld (de),a : inc e\n" * 10 + """
            xor a : ld (de),a : inc e : ld (de),a : ld a,(modif) : or a
            .court nz
              ld a,%(ETOILE)d
            .fin
            ld hl,#%(TAMPON)04X+11 : ld (hl),a : inc l : ld (hl),0 : ld a,#%(JAUNE)02X : ld (style),a
            .saut m_t_pret
          .fin
          ld a,(son) : rrca : rrca : rrca : rrca : and 7
          .saut m_t_record
        .fin
        cp %(N_AIDE)d
        .si c                           ; l'aide du bas
          ld c,a : ld a,(mode) : add a,a : add a,a : add a,c : add a,%(T_AIDES)d
          .saut m_t_record
        .fin
        add a,%(T_CADRES_)d : ld c,a : ld a,(aff_poly) : or a : ld a,c
        .court nz
          add a,6
        .fin
        .saut m_t_record
"""

# A = numéro d'un texte tout prêt (14 octets)
RECORD = """
        ld l,a : ld h,0 : add hl,hl : ld d,h : ld e,l : add hl,hl : add hl,hl : add hl,hl : or a : sbc hl,de : ld de,PRETS : add hl,de
        ld de,#%(TAMPON)04X
""" + "ldi\n" * 13 + """
        ld a,(hl) : ld (style),a
        .saut m_t_pret
"""

# Une ligne de la liste des sons : numéro, nom
LISTE = """
        ld a,(pa_seg) : inc a : ld hl,#%(TAMPON)04X : ld (hl),0 : cp 10
        .court nc
          ld (hl),%(ZERO)d+1 : sub 10
        .fin
        inc l : add a,%(ZERO)d : ld (hl),a : inc l : ld (hl),0 : inc l : ex de,hl
        ld a,(son) : and #70 : ld c,a : ld a,(pa_seg) : or c : ld h,a : ld l,0 : srl h : rr l : srl h : rr l
        ld bc,#%(SONS)04X+%(LG)d : add hl,bc
""" + "ldi\n" * 10 + """
        ld a,(son) : and 15 : ld hl,pa_seg : cp (hl) : ld a,3
        .court z
          ld a,#%(INVERSE)02X
        .fin
        ld (style),a
        .saut m_t_pret
"""

# La ligne est prête : ses couleurs ; si le style a changé, toutes ses lettres sont à refaire
PRET = """
        ld a,(pa_large) : ld l,a : ld h,#%(TAMPON_H)02X : ld a,l : or #%(TAMPON_L)02X : ld l,a : ld (hl),255
        ld a,(style) : ld c,a : and 15 : ld (pa_place),a
        ld a,c : ld b,16 : and #70 : cp #%(CURSEUR)02X
        .court z
          ld b,1
        .fin
        rrca : rrca : rrca : ld l,a : ld h,0 : ld de,SORTES : add hl,de : ld a,b : ld (pa_combien),a
        ld e,(hl) : inc hl : ld d,(hl) : ld (pa_c1),de
        ld hl,(pa_aff) : ld a,l : or 15 : ld l,a : ld a,(hl) : cp c
        .si nz
          ld (hl),c : ld a,l : and #F0 : ld l,a : ld a,(pa_large) : ld b,a : ld c,5
          .boucle
""" + """
            ld (hl),255 : inc l : dec b
            .court z
              dec l : inc b
            .fin
""" * 3 + """
            dec c
          .jusqua z
        .fin
        ld a,1 : ld (pa_et),a
        ld a,(lien_ok) : rrca : rrca : ld e,a : ld a,#F5 : in a,(#FF) : cpl : and e
        .saut_si z m_t_dessin
        .saut m_echange                 ; (une note attend : la suite plus tard)
"""

DESSIN = """
        ld a,(muet) : or a : ld a,8     ; combien de lettres : 14 tranches chacune
        .court nz
          ld a,13
        .fin
        ld (tmp_n),a : xor a : ld (rebond),a      ; (ce passage-ci dure plus qu'un rebond)
        .vers %(DESSIN_P)d
        .boucle
          ld hl,(pa_aff) : ld de,#%(TAMPON)04X
          .boucle
""" + """
            ld a,(de) : cp (hl)
            .court z
              inc e : inc l
            .fin
""" * 5 + """
            ld a,(de) : cp (hl)
          .jusqua nz
          ld a,e : and 15 : ld c,a : ld a,(pa_large) : cp c
          .si z                         ; plus rien à changer
            xor a : ld (pa_et),a
            .saut m_echange
          .fin
          .appel m_lettre
          ld hl,tmp_n : dec (hl) : ld b,(hl)
          ld a,(lien_ok) : rrca : rrca : ld e,a : ld a,#F5 : in a,(#FF) : cpl : and e
          .court nz                     ; une note attend : la suite plus tard
            ld b,0
          .fin
          ld a,b : or a
        .jusqua z
        .saut m_echange
"""

# Dessine la lettre (DE) à la place C, et la note dans (HL)
LETTRE = """
        ld a,(de) : ld (hl),a : ld l,a : ld h,0 : add hl,hl : add hl,hl : add hl,hl : ld de,POLICE : add hl,de : ex de,hl
        ld a,(pa_c1) : ld ixl,a : ld a,(pa_place) : ld b,a : ld a,(pa_combien) : ld l,a : ld a,c : sub b : cp l : ld a,(pa_c2)
        .court c
          ld ixl,a
        .fin
        ld hl,(pa_ecran) : ld b,0 : add hl,bc : add hl,bc : ld b,#%(TEINTES_H)02X : ld ixh,4
        .boucle
""" + """
          ld a,(de) : rrca : rrca : rrca : rrca : and 15 : or ixl : ld c,a : ld a,(bc) : ld (hl),a : inc l
          ld a,(de) : inc de : and 15 : or ixl : ld c,a : ld a,(bc) : ld (hl),a : dec l : ld a,h : add a,8 : ld h,a
""" * 2 + """
          dec ixh
        .jusqua z
"""

# --- les commandes ------------------------------------------------------------------------------------------
# Codes : HAUT, BAS, GAUCHE, DROITE, EFFACE, RETURN, ESC, ESPACE, TAB, puis f1 à f8 (16 à 23)
COMMANDE = """
        ld hl,frappe : ld a,(hl) : or a
        .si nz                          ; une lettre du nom
          ld (hl),0 : dec a : ld l,a : ld h,0 : ld de,#%(FRAPPE)04X : add hl,de : ld a,(hl) : or a
          .saut_si nz m_n_lettre
          .saut m_echange
        .fin
        ld hl,cmd : ld a,(hl) : ld (hl),0 : and 31 : ld c,a : and 1 : add a,a : dec a : ld b,a     ; B = -1 ou 1
        ld a,c : cp 16
        .court nc
          ld a,9
        .fin
        ld e,a : ld a,(mode) : rlca : rlca : rlca : rlca : or e : add a,a : ld l,a : ld h,0 : ld de,m_actions : add hl,de
        ld a,(hl) : inc hl : ld h,(hl) : ld l,a
        .vers 31
        jp (hl)
"""

VERS_ECHANGE = "\n        .saut m_echange\n"
AIDE = "ld hl,sale+2 : ld a,(hl) : or #%(AIDE_SAC)02X : ld (hl),a\n"
TOUT = "ld hl,#FFFF : ld (sale),hl : ld hl,sale+2 : ld a,(hl) : or #%(AIDE_SAC)02X+#%(LISTE_SAC)02X : ld (hl),a\n"
NOMBRE_PAGES = """
        ld a,(s_banque) : or a : ld d,7
        .court z
          ld d,5
        .fin
"""

ACTIONS = dict(
    # --- jouer
    m_c_son="ld hl,ctl+2 : ld a,(hl) : ld c,a : add a,b : xor c : and 15 : xor c : ld (hl),a" + VERS_ECHANGE,
    m_c_octave="""
        ld a,b : add a,a : add a,b : add a,a : add a,a : ld hl,octave : add a,(hl) : ld e,a : add a,24 : cp 49       ; de -24 à 24
        .court c
          ld (hl),e
        .fin
        ld a,1 : ld (ev_tout),a
    """ + VERS_ECHANGE,
    m_c_silence="xor a : ld (porte),a : ld (touche),a : inc a : ld (ev_tout),a" + VERS_ECHANGE,
    m_c_banque="ld a,c : add a,a : add a,a : add a,a : add a,a : and #70 : ld hl,ctl+2 : xor (hl) : and #70 : xor (hl) : ld (hl),a" + VERS_ECHANGE,
    m_c_suivante="ld hl,ctl+2 : ld a,(hl) : add a,16 : and 127 : ld (hl),a" + VERS_ECHANGE,
    m_c_regler="ld a,1 : ld (mode),a : ld (sel),a : dec a : ld (ed_page),a : ld (message),a\n" + TOUT + VERS_ECHANGE,
    m_c_finir="ld a,3 : ld (mode),a\n" + AIDE + VERS_ECHANGE,
    m_c_rester="xor a : ld (mode),a\n" + AIDE + VERS_ECHANGE,
    m_c_rien=VERS_ECHANGE,
    # --- régler
    m_e_ligne="""
        ld a,(sel) : ld e,a : add a,b : ld d,a : push de
        ld a,e
        .appel m_marque
        ld a,(ed_page) : ld c,a : ld a,(s_banque) : or a : ld a,c
        .court z
          add a,7
        .fin
        add a,a : add a,a : add a,a : add a,a : ld l,a : ld h,0 : ld de,PAGES : add hl,de : ld b,(hl) : pop de
        ld a,d : or a
        .court z
          ld a,b
        .fin
        ld c,a : ld a,b : cp c
        .court c
          ld c,1
        .fin
        ld a,c : ld (sel),a
        .appel m_marque
    """ + VERS_ECHANGE,
    m_e_page=NOMBRE_PAGES + """
        ld a,c : sub 16 : cp d
        .si nc
          .saut m_echange
        .fin
        ld (ed_page),a : ld a,1 : ld (sel),a : ld hl,#FFFF : ld (sale),hl
    """ + VERS_ECHANGE,
    m_e_suivante=NOMBRE_PAGES + """
        ld a,(ed_page) : inc a : cp d
        .court nc
          xor a
        .fin
        ld (ed_page),a : ld a,1 : ld (sel),a : ld hl,#FFFF : ld (sale),hl
    """ + VERS_ECHANGE,
    m_e_fermer="xor a : ld (mode),a\n" + TOUT + VERS_ECHANGE,
    m_e_action="""
        ld a,(sel)
        .appel m_fiche
        ld a,(ix+10) : cp %(F_NOM)d
        .si z
          ld a,2 : ld (mode),a : ld (vierge),a : xor a : ld (curseur),a : ld a,(sel)
          .appel m_marque
    """ + AIDE + """
          .saut m_echange
        .fin
        cp %(F_ACTION)d
        .si nz
          .saut m_echange
        .fin
        ld a,(ix+11) : or a
        .si z                           ; enregistrer : d'abord un message, puis le disque
          inc a : ld (enreg),a : ld (message),a : ld a,15
          .appel m_marque
          .saut m_echange
        .fin
        ld a,255 : ld (son),a : xor a : ld (message),a    ; rétablir : le son sera relu
    """ + TOUT + VERS_ECHANGE,
    m_e_valeur="""
        ld a,b : ld (sens),a : ld a,(rep_n) : cp 12 : ld a,b
        .court nc                       ; touche tenue : quatre fois plus vite
          add a,a : add a,a
        .fin
        ld (pas),a : ld a,(sel)
        .appel m_fiche
        ld a,(ix+10) : add a,a : ld l,a : ld h,0 : ld de,m_formats : add hl,de : ld a,(hl) : inc hl : ld h,(hl) : ld l,a
        ld a,(ix+7) : add a,s_banque&255 : ld e,a : ld d,s_banque>>8 : ld a,(de) : ld (avant),a
        .vers 31
        jp (hl)
    """,
    # --- modifier une valeur : DE = où elle est
    m_v_mot="ld a,(sens) : ld (pas),a\n.saut m_v_nombre",
    m_v_baisse="ld a,(pas) : neg : ld (pas),a\n.saut m_v_nombre",
    m_v_nombre="""
        ld a,(avant) : add a,128 : ld hl,pas : add a,(hl) : ld b,(ix+8)
        .max b
        ld b,(ix+9)
        .min b
        sub 128 : ld (de),a
        ld a,(ix+10) : cp %(F_SIGNE)d : ld a,(ix+11)
        .court nz
          xor a
        .fin
        or a
        .si nz                          ; la somme de trois modulations reste sous 64
          dec a : ld hl,s_plfo
          .court nz
            ld hl,s_cenv
          .fin
          ld b,0
""" + """
          ld a,(hl) : inc hl : or a
          .court m
            neg
          .fin
          add a,b : ld b,a
""" * 3 + """
          cp 64
          .court nc
            ld a,(avant) : ld (de),a
          .fin
        .fin
        .saut m_v_fait
    """,
    m_v_phase="ld a,(pas) : add a,a : add a,a : ld hl,avant : add a,(hl) : ld (de),a\n.saut m_v_fait",
    m_v_temps="""
        ld a,(avant) : ld c,a : ld a,(ix+10) : cp %(F_TEMPS)d
        .court z                        ; un rang qui grandit vers la droite
          ld a,(ix+9) : sub c
        .sinon
          ld a,c : sub (ix+8)
        .fin
        ld b,a : ld a,c : or a
        .court z
          ld b,#FE                      ; « rien » est juste avant le premier
        .fin
        ld a,(pas) : add a,a : add a,b
        .si m
          xor a : ld b,(ix+11) : bit 7,b
          .si nz
            ld (de),a
            .saut m_v_fait
          .fin
        .fin
        ld c,a : ld a,(ix+9) : sub (ix+8) : ld b,a : ld a,c
        .min b
        ld c,a : ld a,(ix+10) : cp %(F_TEMPS)d
        .court z
          ld a,(ix+9) : sub c
        .sinon
          ld a,(ix+8) : add a,c
        .fin
        ld (de),a
        .saut m_v_fait
    """,
    m_v_famille="""
        .appel m_famille
        ld a,(sens) : add a,b
        .court m
          ld a,%(N_FAMILLES)d-1
        .fin
        cp %(N_FAMILLES)d
        .court nc
          xor a
        .fin
        ld c,a : ld a,b : add a,a : add a,a : add a,%(FAM_B)d+3 : ld l,a : ld h,%(FAM_H)d : ld b,(hl)     ; ses demi-tons
        ld a,c : add a,a : add a,a : add a,%(FAM_B)d : ld l,a
        ld a,(hl) : inc l : ld c,a : ld a,(s_banque) : cp c : ld a,c : ld (s_banque),a
        .si nz                          ; l'autre oscillateur lit la même banque : il suit
          ld a,(hl) : inc l : ld (s_apage),a : ld (s_bpage),a : ld a,(hl) : dec l : ld (s_amax),a : ld (s_bmax),a
          xor a : ld (s_abase),a : ld (s_bbase),a
        .fin
        ld a,(hl) : inc l : ld (de),a : inc e : xor a : ld (de),a : inc e : ld a,(hl) : inc l : ld (de),a
        ld a,(ix+11) : or a
        .si z                           ; oscillateur A : la note reste à la même octave
          ld a,b : sub (hl) : ld hl,s_transp : add a,(hl) : add a,128 : ld b,128-24
          .max b
          ld b,128+24
          .min b
          sub 128 : ld (hl),a
        .fin
        ld hl,(sale) : ld a,l : or #1E : ld l,a : ld (sale),hl
        .saut m_v_fait
    """,
    m_v_image="""
        dec e
        .appel m_famille
        ld a,b : add a,a : add a,a : add a,%(FAM_B)d+1 : ld l,a : ld h,%(FAM_H)d       ; sa première image, ses positions
        ld a,(de) : sub (hl) : ld c,a : inc e : ld a,(de) : srl a : add a,c : ld b,a : ld a,(pas) : add a,b
        .court m
          xor a
        .fin
        add a,a : ld c,a : ld a,(hl) : inc l : ld b,(hl) : dec e : ld (de),a : inc e : ld a,c
        .min b
        ld (de),a : inc e : ld a,b : ld (de),a
        .saut m_v_fait
    """,
    m_v_place="""                       ; (depuis cette ligne, ou depuis la suivante, qui montre ce qui s'y trouve)
        ld a,(sens) : ld hl,place : add a,(hl) : and 15 : ld (hl),a : ld a,%d
        .appel m_marque
        ld a,%d
        .appel m_marque
    """ % (R.SON.index("contenu") + 1, R.SON.index("place") + 1) + VERS_ECHANGE,
    m_v_fait="""
        ld a,1 : ld (maj),a : ld (edite),a : ld hl,modif : cp (hl)
        .si nz                          ; (une étoile après le nom)
          ld (hl),a : ld hl,sale+2 : ld a,(hl) : or #%(LISTE_SAC)02X : ld (hl),a
        .fin
        ld a,(sel)
        .appel m_marque
    """ + VERS_ECHANGE,
    # --- écrire un nom
    m_n_curseur="""
        ld a,(curseur) : add a,b : cp 10
        .court c
          ld (curseur),a
        .fin
        .saut m_n_montre
    """,
    m_n_effacer="""
        ld a,(curseur) : or a
        .court nz
          dec a
        .fin
        ld (curseur),a : ld e,a : ld d,0 : ld hl,s_nom : add hl,de : ld (hl),d : ld a,1 : ld (modif),a
        .saut m_n_montre
    """,
    m_n_espace="xor a\n.saut m_n_ecrire",
    m_n_chiffre="ld a,c : sub 15-%(ZERO)d\n.saut m_n_ecrire",      # f1 = 16 -> « 1 »
    m_n_lettre="""
        ld c,a : ld a,(curseur) : or a
        .si z                           ; la première lettre est une majuscule
          ld a,c : cp %(PETIT_A)d
          .court nc
            sub 26
          .fin
          ld c,a
        .fin
        ld a,c
        .saut m_n_ecrire
    """,
    m_n_ecrire="""
        ld c,a : ld a,(vierge) : or a
        .si nz                          ; la première frappe efface l'ancien nom (une flèche d'abord : on le corrige)
          ld hl,s_nom : xor a
          ld (hl),a : inc hl
          ld (hl),a : inc hl
          ld (hl),a : inc hl
          ld (hl),a : inc hl
          ld (hl),a : inc hl
          ld (hl),a : inc hl
          ld (hl),a : inc hl
          ld (hl),a : inc hl
          ld (hl),a : inc hl
          ld (hl),a : inc hl
        .fin
        ld a,(curseur) : ld e,a : ld d,0 : ld hl,s_nom : add hl,de : ld (hl),c : cp 9
        .court c
          inc a
        .fin
        ld (curseur),a : ld a,1 : ld (modif),a
        .saut m_n_montre
    """,
    m_n_montre="xor a : ld (vierge),a : ld hl,sale+2 : ld a,(hl) : or #%(LISTE_SAC)02X : ld (hl),a : ld a,(sel)\n.appel m_marque" + VERS_ECHANGE,
    m_n_finir="ld a,1 : ld (mode),a\n" + AIDE + "ld a,(sel)\n.appel m_marque" + VERS_ECHANGE,
)

# Par mode : jouer, régler, écrire un nom, quitter ?  Dans chacun : HAUT, BAS, GAUCHE, DROITE, EFFACE, RETURN, ESC, ESPACE, TAB, f1 à f8
TABLE_ACTIONS = [
    ["m_c_son", "m_c_son", "m_c_octave", "m_c_octave", "m_c_rien", "m_c_regler", "m_c_finir", "m_c_silence", "m_c_suivante", "m_c_banque"],
    ["m_e_ligne", "m_e_ligne", "m_e_valeur", "m_e_valeur", "m_c_rien", "m_e_action", "m_e_fermer", "m_c_silence", "m_e_suivante", "m_e_page"],
    ["m_n_finir", "m_n_finir", "m_n_curseur", "m_n_curseur", "m_n_effacer", "m_n_finir", "m_n_finir", "m_n_espace", "m_n_finir", "m_n_chiffre"],
    ["m_c_rester"] * 6 + ["m_c_quitter"] + ["m_c_rester"] * 3]
# Par format (tools/reglages.py) : comment changer la valeur, comment l'écrire
CHANGER = dict(N="nombre", S="nombre", B="baisse", P="phase", T="temps", H="temps", E="mot", F="famille", I="image", L="place", O="place")

# IX = la fiche du réglage de la ligne A
FICHE = """
        ld c,a : ld a,(ed_page) : ld b,a : ld a,(s_banque) : or a : ld a,b
        .court z
          add a,7
        .fin
        add a,a : add a,a : add a,a : add a,a : add a,c : ld l,a : ld h,0 : ld de,PAGES : add hl,de : ld l,(hl) : ld h,0
        add hl,hl : add hl,hl : ld d,h : ld e,l : add hl,hl : add hl,de : ld de,FICHES : add hl,de : push hl : pop ix
"""

# B = la famille des images de l'oscillateur dont la page est en (DE) ; garde DE, IX
FAMILLE = """
        ld a,(de) : ld c,a : push de : ld hl,FAMILLES : ld de,0 : ld b,%d
        .boucle
          ld a,(s_banque) : xor (hl) : ld (tmp_n),a : inc hl : ld a,c : cp (hl) : sbc a,a : push hl : ld hl,tmp_n : or (hl) : pop hl
          .court z
            ld d,e
          .fin
          inc hl : inc hl : inc hl : inc e : dec b
        .jusqua z
        ld b,d : pop de
""" % len(R.FAMILLES)

# --- une ligne de réglage --------------------------------------------------------------------------------------
REGLAGE = """
        ld a,(ed_page) : ld c,a : ld a,(s_banque) : or a : ld a,c
        .court z
          add a,7
        .fin
        ld c,a : ld a,(pa_seg) : or a
        .si z                           ; le titre de la page
          ld a,c : add a,%(T_PAGES)d
          .saut m_t_record
        .fin
        cp 15
        .si z                           ; un message
          ld a,(message) : add a,%(T_MESSAGES)d
          .saut m_t_record
        .fin
        ld b,a : ld a,c : add a,a : add a,a : add a,a : add a,a : ld l,a : ld h,0 : ld de,PAGES : add hl,de : ld a,(hl) : cp b
        .si c                           ; après le dernier : du vide
          ld a,%(T_MESSAGES)d
          .saut m_t_record
        .fin
        ld a,b
        .appel m_fiche
        push ix : pop hl : ld de,#%(TAMPON)04X
""" + "ldi\n" * 7 + """
        xor a
""" + "ld (de),a : inc e\n" * 6 + """
        ld a,(sel) : ld hl,pa_seg : cp (hl) : ld a,#%(BLANC_CYAN)02X+8
        .court z
          ld a,#%(INVERSE)02X
        .fin
        ld (style),a
        ld a,(ix+10) : add a,a : ld l,a : ld h,0 : ld de,m_ecritures : add hl,de : ld a,(hl) : inc hl : ld h,(hl) : ld l,a
        ld a,(ix+7) : add a,s_banque&255 : ld e,a : ld d,s_banque>>8 : ld a,(de)
        .vers 31
        jp (hl)
"""

ECRITURES = dict(
    # A = la valeur, DE = où elle est, IX = la fiche
    m_f_signe="""
        ld c,0 : or a
        .si nz
          ld c,%(PLUS)d
          .court m
            neg : ld c,%(MOINS)d
          .fin
        .fin
        .saut m_f_deux
    """,
    m_f_baisse="""
        cp 63
        .si z
          ld a,%(MOT_NON)d
          .saut m_f_cinq
        .fin
        ld c,a : add a,a : add a,c : add a,2 : srl a : srl a : ld c,0 : or a
        .court nz
          ld c,%(MOINS)d
        .fin
        .saut m_f_deux
    """,
    m_f_phase="srl a : srl a\n.saut m_f_nombre",
    m_f_nombre="ld c,0\n.saut m_f_deux",
    m_f_deux="""                         ; A de 0 à 99, C = le signe
        ld b,a : rrca : rrca : rrca : rrca : and 7 : ld l,a : ld h,0 : ld de,BCD : add hl,de : ld d,(hl)
        ld a,b : and 15 : or a : daa : add a,d : daa : ld b,a
        and 15 : add a,%(ZERO)d : ld hl,#%(TAMPON)04X+12 : ld (hl),a : dec l
        ld a,b : rrca : rrca : rrca : rrca : and 15
        .court nz
          add a,%(ZERO)d : ld (hl),a : dec l
        .fin
        ld (hl),c
        .saut m_t_pret
    """,
    m_f_temps="""
        or a
        .saut_si z m_f_rien
        ld c,a : ld a,(ix+11) : and 127 : add a,c : ld c,a : ld a,%(T_MAX)d : sub c : srl a : ld hl,TEMPS
        .saut m_f_table
    """,
    m_f_hertz="""
        or a
        .saut_si z m_f_rien
        sub %(T_MIN)d : srl a : ld hl,HERTZ
        .saut m_f_table
    """,
    m_f_rien="ld a,%(MOINS)d : ld (#%(TAMPON)04X+12),a\n.saut m_t_pret",
    m_f_mot="add a,(ix+11)\n.saut m_f_cinq",
    m_f_cinq="ld hl,MOTS\n.saut m_f_table",
    m_f_table="""                        ; le mot numéro A de la table HL
        ld e,a : ld d,0 : add hl,de : ex de,hl : add hl,hl : add hl,hl : add hl,de : ld de,#%(TAMPON)04X+8
""" + "ldi\n" * 5 + """
        .saut m_t_pret
    """,
    m_f_famille="""
        .appel m_famille
        ld a,b : add a,%(MOT_FAMILLE)d
        .saut m_f_cinq
    """,
    m_f_image="""
        dec e
        .appel m_famille
        ld a,b : add a,a : add a,a : add a,%(FAM_B)d+1 : ld l,a : ld h,%(FAM_H)d
        ld a,(de) : sub (hl) : ld c,a : inc e : ld a,(de) : srl a : add a,c
        .saut m_f_nombre
    """,
    m_f_place="ld a,(place) : inc a\n.saut m_f_nombre",
    m_f_nom="""
        ld hl,s_nom : ld de,#%(TAMPON)04X
""" + "ldi\n" * 10 + """
        ld a,(mode) : cp 2
        .si z
          ld a,(curseur) : or #%(CURSEUR)02X : ld (style),a
          .saut m_t_pret
        .fin
        .saut m_f_blanc
    """,
    m_f_blanc="""                      ; une seule couleur : blanc, ou la ligne choisie
        ld a,(style) : cp #%(INVERSE)02X
        .court nz
          ld a,#%(BLANC_CYAN)02X+13 : ld (style),a
        .fin
        .saut m_t_pret
    """,
    m_f_contenu="""
        ld a,(place) : ld h,a : ld l,0 : srl h : rr l : srl h : rr l : ld de,#%(PERSO)04X+%(LG)d : add hl,de
        ld de,#%(TAMPON)04X : ld a,%(FLECHE)d : ld (de),a : inc e : xor a : ld (de),a : inc e
""" + "ldi\n" * 10 + """
        ld a,(sel) : ld hl,pa_seg : cp (hl)
        .court nz
          ld a,2 : ld (style),a
        .fin
        .saut m_t_pret
    """,
    m_f_action="""
        ld a,(ix+11) : add a,a : add a,a : ld c,a : add a,a : add a,c : ld l,a : ld h,0 : ld de,ACTIONS : add hl,de : ld de,#%(TAMPON)04X
""" + "ldi\n" * 12 + """
        .saut m_f_blanc
    """,
)
ECRIRE = dict(N="nombre", S="signe", B="baisse", P="phase", T="temps", H="hertz", E="mot", F="famille", I="image", M="nom", L="place", O="contenu", K="action")

VARIABLES = """
; --- les variables de cette partie ------------------------------------------------------
mode:     db 0                  ; 0 : jouer ; 1 : régler ; 2 : écrire un nom ; 3 : quitter ?
ed_page:  db 0                  ; la page de réglages,
sel:      db 1                  ;   et la ligne choisie
curseur:  db 0                  ; dans le nom
vierge:   db 0                  ; pas encore touché
place:    db 0                  ; dans la banque de l'utilisateur
message:  db 0
modif:    db 0                  ; 1 : le son a changé depuis qu'il a été lu
a_faire:
enreg:    db 0                  ; 1 : à enregistrer
cmd:      db 0                  ; la commande à faire
frappe:   db 0                  ; la touche (+ 1) d'une lettre
pa_et:    db 0                  ; 1 : une ligne est en cours de dessin
rebond:   db 0
rep_c:    db 0                  ; la commande qui se répète, combien de fois, et quand
rep_n:    db 0
rep_t:    dw 0
sens:     db 0
pas:      db 0
avant:    db 0
tmp_n:    db 0
sale:     db 0,0,#FE,#07        ; les 27 lignes à refaire (la liste, quand le son sera connu)
pa_seg:   db 0
pa_large: db 0
pa_aff:   dw 0
pa_ecran: dw 0
pa_place: db 0                  ; la seconde couleur : à partir d'ici, sur tant de lettres
pa_combien: db 0
pa_c1:    db 0
pa_c2:    db 0
style:    db 0
aff_poly: db 0
aff_son:  db #FF
"""


def valeurs():
    f = R.FORMATS.index
    return dict(TOUCHES=E.TOUCHES, REPETES=E.EFFACER + 1, DELAI=DELAI, INTERVALLE=INTERVALLE, PIANO=E.PIANO, VOYANT=E.adresse(D.VOYANT[0], D.VOYANT[1], 2),
                VOYANT4=E.adresse(D.VOYANT[0], D.VOYANT[1], 4) >> 8, LISTE_SAC=LISTE_SAC, AIDE_SAC=AIDE_SAC, CADRES_SAC=CADRES_SAC, AFFICHE=AFFICHE,
                TAMPON=TAMPON, TAMPON_H=TAMPON >> 8, TAMPON_L=TAMPON & 255, S_AIDE=S_AIDE, N_AIDE=len(X.AIDE_LARGE), T_AIDES=T_AIDES,
                T_CADRES_=T_CADRES - len(X.AIDE_LARGE), T_PAGES=T_PAGES, T_MESSAGES=T_MESSAGES, JAUNE=X.JAUNE, INVERSE=X.INVERSE, CURSEUR=X.CURSEUR,
                BLANC_CYAN=X.BLANC_CYAN, SONS=SONS, PERSO=SONS + 7 * 1024, LG=LG, TEINTES_H=TEINTES >> 8, LU=E.TOUCHES << 8 | 0x50, FRAPPE=FRAPPE, DESSIN_P=DESSIN_P, ZERO=X.CODE["0"], F_NOM=f("M"), F_ACTION=f("K"),
                F_SIGNE=f("S"), F_TEMPS=f("T"), N_FAMILLES=len(R.FAMILLES), PETIT_A=X.CODE["a"], PLUS=X.CODE["+"], MOINS=X.CODE["-"],
                FAM_B=ADR["FAMILLES"] & 255, FAM_H=ADR["FAMILLES"] >> 8, ETOILE=X.CODE["*"], FLECHE=X.CODE["→"], MOT_NON=R.RANG_MOTS["non_oui"], MOT_FAMILLE=R.RANG_MOTS["famille"], T_MAX=R.T_MAX, T_MIN=R.T_MIN)


def fenetre(c, modulations):
    """Pose tout ceci dans la fenêtre (c : gen_moteur.Moteur)."""
    v = valeurs()
    pose = lambda texte: c.controle(texte % v)                             # noqa: E731
    points = ["m_j_suite", "m_j_lien", "m_j_disque", "m_j_texte", "m_j_son", "m_j_cmd", "m_j_note", "m_t_dessin", "m_t_liste", "m_t_reglage", "m_t_record",
              "m_t_pret", "m_c_quitter", "m_c_rentre"] + list(ACTIONS) + list(ECRITURES)
    for nom in points:
        c.points[nom] = (P, None)
    c.l = c.fen
    c.serrer(True)
    for nom, texte in ("m_marque", MARQUE), ("m_fiche", FICHE), ("m_famille", FAMILLE):
        c.sous(nom, E_SOUS, texte % v)
    c.serrer(False)                           # (il sert le plus : des noyaux plus rapides)
    c.sous("m_lettre", E_LETTRE, LETTRE % v)
    c.serrer(True)
    c.entree("m_fen", P)
    pose(ATTENTE + """
        .etiquette m_fen1
        ld hl,rang : inc (hl)
    """ + CLAVIER + """
        .etiquette m_fen2
    """ + REPETE + "\n.etiquette m_fen3")
    c.serrer(False)                           # (la pile y sert à autre chose : aucun noyau appelé)
    c.controle("""
        ld a,(etape) : or a
        .si nz                          ; une note démarre : l'écran attendra
          .saut m_c_rentre
        .fin
        ld a,(rang) : cpl : and 1 : ld hl,muet : or (hl)
        .si z
    """ + modulations + """
        .fin
    """)
    c.serrer(True)
    pose(".etiquette m_fen4\n" + PIANO_SEUL + ".etiquette m_fen5\n" + CHOIX)
    for nom, texte in [("m_j_note", NOTE), ("m_j_lien", LIEN), ("m_j_son", AUTRE_SON), ("m_j_texte", TEXTE), ("m_t_record", RECORD), ("m_t_liste", LISTE),
                       ("m_t_pret", PRET), ("m_t_dessin", DESSIN), ("m_t_reglage", REGLAGE), ("m_j_cmd", COMMANDE)] + list(ACTIONS.items()) \
            + list(ECRITURES.items()):
        c.l = {"m_e_": c.haut, "m_v_": c.haut, "m_c_": c.bas, "m_n_": c.bas}.get(nom[:4], c.fen)      # (la fenêtre est trop petite)
        c.entree(nom, P)
        c.serrer(nom != "m_t_dessin")
        pose(texte)
    c.l = c.bas
    c.entree("m_c_rentre", P)                 # l'onde suivante se prépare tout de suite, sans passer par m_ctl (la fenêtre disparaît)
    pose("ld bc,#7FC7 : out (c),c" + VERS_ECHANGE)
    c.l = c.haut
    c.entree("m_c_quitter", P)
    c.controle("jp m_quitter")
    c.entree("m_j_disque", P)
    c.controle("jp m_disque")
    c.fen += ["m_actions:"] + ["        dw " + ",".join((l + ["m_c_rien"] * 6)[i] for i in range(16)) for l in TABLE_ACTIONS]
    c.fen += ["m_formats: dw " + ",".join("m_v_" + CHANGER[f] if f in CHANGER else "m_c_rien" for f in R.FORMATS),
              "m_ecritures: dw " + ",".join("m_f_" + ECRIRE[f] for f in R.FORMATS)]
    c.fen += VARIABLES.split("\n")
    c.serrer(False)


def equ():
    return "".join("%-9s equ #%04X\n" % (n, a) for n, a in sorted(ADR.items(), key=lambda x: x[1]))


if __name__ == "__main__":
    for n, (a, d) in TABLES.items():
        print("#%04X-#%04X  %4d octets  %s" % (a, a + len(d) - 1, len(d), n))
