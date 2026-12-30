"""gen_fenetre.py : le clavier du CPC, les textes et les réglages, pendant que le son joue.

Tout ceci tient dans la mémoire normale, derrière la fenêtre des banques
(#4000-#7FFF) : 8 Ko de programme et de textes, puis 128 sons de 64 octets.  Le
moteur (tools/gen_moteur.py) y vient après chaque onde calculée, pour une
trentaine de tranches de 64 µs :

    les touches     cinq lignes du clavier sur neuf
    modulations     le volume, l'enveloppe 2, le LFO (dans leurs pages)
    une tâche       une touche du piano, une commande, un bout de texte,
                    ou un morceau de courbe (tools/gen_ecran.py)

L'écran est coupé en 27 zones (voir sale) ; toute modification se résume à dire
lesquelles sont à refaire.  Une zone, c'est une suite de lettres et d'ordres (voir
tools/textes.py) toute prête, ou fabriquée dans un tampon ; un petit interprète la
dessine, une vingtaine de lettres à chaque passage.

Les noyaux sont appelés par RST : un octet au lieu de dix-huit.
"""
import courbes as K
import dessin as D
import gen_ecran as E
import reglages as R
import textes as X
from sons import CHAMPS, LG

FENETRE, SONS = 0x4000, 0x6000
PERSO = SONS + 7 * 1024                       # la banque de l'utilisateur
PAGE_L, PAGE_2 = 0xB1, 0xB2                   # une page de petites tables, une page de textes
FRAPPE, DIVERS_FIN = E.T_LIGNES + 2 * E.NB_LIGNES, (E.T_LIGNES >> 8) + 2 << 8
TAMPON = 0xAEC0                               # le texte en préparation (64 octets)
P = 32                                        # phase où commencent les morceaux
E_SOUS = 36                                   # et les sous-programmes
DELAI, INTERVALLE = 1560, 280                 # répétition des touches, en pas de 256 µs : 0,4 s puis 14 fois par seconde
REBOND, SILENCE = 40, 8                       # un rebond ; une ligne au silence, sans ce que prend l'écran (même unité)
BUDGET, BUDGET_J, BUDGET_A, BUDGET_C = 54, 40, 20, 30       # paires de tranches pour un passage de texte : au silence, pendant une note, pendant un accord ;
                                              #   au silence encore, quand il n'y a pas de page à écrire
AUTRE, ENCORE = 12, 24                        # pour une touche du piano, une commande ; ce qu'il faut pour commencer une autre zone de texte
LETTRE_P, BLANCS_P = 32, 32                   # le calage le plus rapide de ces deux boucles (essayés tous)

# --- les zones, dans l'ordre où elles sont redessinées ----------------------------------------------------
Z_EFFACE, Z_ONGLETS, Z_SON, Z_MIDI, Z_NOTES, Z_TITRES, Z_PIANO, Z_AIDE, Z_RANGEES, Z_DISQUE = 0, 1, 2, 3, 4, 5, 6, 7, 8, 26
ZONES = ["m_z_efface", "m_z_onglets", "m_z_son", "m_z_midi", "m_z_notes", "m_z_titres", "m_z_piano", "m_z_aide"]
# Effacer : des rangées de 32 octets, de bas en haut.  D'abord les 19 de gauche (octets 16 à 47), puis les 19 de droite (48 à 79) ;
# entre deux pages de réglages, les 11 dernières suffisent (les deux premières courbes)
EF_TOUT, EF_COTE, EF_PEU, EF_HAUT = 38, 19, 11, 3

BCD = bytes((0x00, 0x16, 0x32, 0x48, 0x64, 0x80, 0x96))                  # 16 x n, en décimal
NOMS_NOTES = bytes(X.CODE[n[0]] | 128 * (n[1] == "#") for n in X.NOTES)


def couleurs():
    """Le fond, et ce qui change entre le fond et la lettre."""
    return b"".join(bytes([f, f ^ e]) for f, e in X.COULEURS)


def touches_piano():
    """Pour chaque note de l'octave (et le dernier do) : l'octet de gauche, puis ce qui change dans deux octets sur les lignes du haut."""
    r = b""
    for i in range(13):
        n = D.NOTE_0 + (i if i < 12 else D.NOTE_FIN - D.NOTE_0)
        o, noire = D.touche(n)
        o += noire
        p, y = D.points_touche(n), D.PIANO[1]
        m = [sum(17 * (1 << 3 - k) * ((4 * (o + j) + k, y) in p) for k in range(4)) for j in range(2)]
        r += bytes([o - D.PIANO[0] // 4 - (70 if i == 12 else 0)] + [x & 0xF0 if noire else x for x in m])
    return r


# --- les tables : dans la fenêtre (le programme a ce qui reste), et ailleurs ----------------------------------
# Les adresses que le programme connaît sont les mêmes dans les trois langues : un seul moteur pour trois disquettes
TEXTES, PLACE_NOMS = 0x545C, 400              # où commencent les textes, au plus bas ; les noms des réglages, au plus long
L_SON = X.ligne(1, 0, (X.C_CYAN, X.MOT_SON), (X.C_JAUNE, "00 ")) + bytes(10) + bytes([X.C_ROSE, 0, X.FIN])       # (le programme y écrit le numéro, le nom)


def tables():
    """{nom : (adresse, octets)}"""
    numeros, textes = X.chaines()
    longs = {n: len(d) if isinstance(d, bytes) else len(d[0]) + 3 for n, d in textes.items()}
    police = SONS - 16 * X.NB_LETTRES         # (les lettres 37 à 62 n'existent plus : de la place pour deux tables)
    assert police % 16 == 0 and (police >> 4 & 255) + X.NB_LETTRES <= 256
    trou = police + 16 * 37
    r = dict(TEMPS=(trou, R.table_temps()), MOTS=(trou + len(R.table_temps()), R.table_mots()))
    assert sum(len(d) for _, d in r.values()) <= 16 * 26
    # une page : des tables lues par leur octet faible ; une autre : des textes ; et la fin des adresses des lignes
    a = PAGE_L << 8
    for nom, d in dict(PAGES=R.table_pages(), FAMILLES=R.table_familles(), BCD=BCD, CHIFFRES=R.CHIFFRES, COULEURS=couleurs(), NOMS_NOTES=NOMS_NOTES).items():
        r[nom] = a, d
        a += len(d)
    assert a <= PAGE_L + 1 << 8, hex(a)
    ou, reste, place = {}, [], 256
    for n in sorted(longs, key=lambda n: -longs[n]):
        if longs[n] <= place:
            place -= longs[n]
            ou[n] = (PAGE_2 << 8) + place
        else:
            reste.append(n)
    noms = police - PLACE_NOMS
    assert len(R.table_noms()[0]) <= PLACE_NOMS, len(R.table_noms()[0])
    fiches = noms - 7 * len(R.NOMS)
    numeros_ = fiches - 2 * len(numeros)
    a = numeros_ - len(L_SON)
    r["L_SON"] = a, L_SON
    for n in reste:
        a -= longs[n]
        ou[n] = a
    assert a >= TEXTES, "les textes descendent jusqu'en #%04X" % a
    w = lambda x: x.to_bytes(2, "little")     # noqa: E731
    r.update(NOMS=(noms, R.table_noms()[0]), FICHES=(fiches, R.table_reglages(noms)), CHAINES=(numeros_, b"".join(w(ou[n]) for n in numeros)))
    for n, d in textes.items():
        r["TXT_" + n.upper()] = ou[n], d if isinstance(d, bytes) else d[0] + bytes([X.AILLEURS]) + w(ou[d[1]])
    a = FRAPPE
    for nom, d in dict(LETTRE_DE=table_frappe(), HERTZ=R.table_hertz(), SECTIONS=R.table_sections(noms), DOUZE=touches_piano()).items():
        r[nom] = a, d
        a += len(d)
    assert a <= DIVERS_FIN, hex(a)
    r["POLICE"] = police, None
    return r


# Les touches qui écrivent un nom : ici un clavier anglais ; le chargeur y met les lettres du vrai clavier.
CHIFFRES = dict(zip("1234567890", ((8, 0), (8, 1), (7, 1), (7, 0), (6, 1), (6, 0), (5, 1), (5, 0), (4, 1), (4, 0))))
PAVE = (("9", (0, 3)), ("0", (1, 7)), (".", (0, 7)))                    # (f1 à f8 sont des commandes)
ALPHABET = dict(zip("QWERTYUIOPASDFGHJKLZXCVBNM", (
    (8, 3), (7, 3), (7, 2), (6, 2), (6, 3), (5, 3), (5, 2), (4, 3), (4, 2), (3, 3), (8, 5), (7, 4), (7, 5), (6, 5), (6, 4), (5, 4), (5, 5), (4, 5),
    (4, 4), (8, 7), (7, 7), (7, 6), (6, 7), (6, 6), (5, 6), (4, 6))))
AUTRES = {"-": (3, 1), ".": (3, 7)}


def table_frappe():
    m = bytearray(80)
    for lettre, (l, b) in [*CHIFFRES.items(), *((k.lower(), v) for k, v in ALPHABET.items()), *AUTRES.items(), *PAVE]:
        m[8 * l + b] = X.CODE[lettre.upper()]
    return bytes(m)


TABLES = tables()
ADR = {n: a for n, (a, _) in TABLES.items()}


def police():
    """{adresse : octets} des lettres (au démarrage du vrai programme, elles viennent de la ROM : src/demarrage.asm)."""
    return {ADR["POLICE"] + 16 * i: X.etirer(X.DESSIN[c]) for c, i in X.CODE.items()}


def zones(lettres=False):
    """{adresse : octets}, à poser après celles de gen_ecran."""
    z = {a: d for a, d in TABLES.values() if d is not None}
    z[TAMPON] = bytes([X.AT]) + bytes(63)
    if lettres:
        z.update(police())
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
# pendant une note grave.  Hors du jeu, la 8 et la 9 (DEL) chacune son tour.  Des lignes 3 à 7, une à chaque passage ;
# deux sans le MIDI, ou quand l'onde est longue.
# (6 NOP entre deux lectures : pas plus !)
CLAVIER = """
        ld a,(passe) : srl a : add a,%(SILENCE)d : ld (dure),a : ld e,a : ld a,(muet) : neg : ld hl,rebond : and (hl) : sub e
        .si nc                          ; (au silence, dix millisecondes après chaque touche : un rebond ne compte pas)
          ld (hl),a
        .sinon
        ld (hl),0
        ld e,#40
        .appel m_touches
        ld (#%(LU)04X),a : ld e,#41
        .appel m_touches
        ld (#%(LU)04X+1),a : ld e,#42
        .appel m_touches
        ld (#%(LU)04X+2),a : &m_t8 ld e,#48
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
        ld a,ixl : inc a : cp #48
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
          inc e : ld a,(m_t8+1) : ld l,a : ld a,(de) : xor (hl)
        .fin
        .court z
          inc e : ld a,ixl : ld l,a : ld a,(de) : xor (hl)
        .fin
        .court z
          inc e : ld a,ixh : ld l,a : ld a,(de) : xor (hl)
        .fin
        .si nz                          ; une touche a bougé
          ld c,a
          ld a,%(REBOND)d : ld (rebond),a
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
            .si z                       ; une commande ; SHIFT change les flèches ; certaines se répètent
              ld a,(#%(LU)04X+2) : bit 5,a : ld a,b
              .court z
                add a,12
              .fin
              ld e,a : ld a,b : cp #84
              .court nc
                ld e,b
              .fin
              ld hl,cmd : ld (hl),e : cp #%(REPETES)02X : ld a,e
              .court nc
                xor a
              .fin
              ld (rep_c),a : ld hl,%(DELAI)d : ld (rep_t),hl : xor a : ld (rep_n),a
            .sinon
              xor a : ld (rep_c),a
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
        ld a,(mode) : add a,255 : sbc a,a : ld e,a : ld hl,m_t8+1 : ld a,(hl) : cpl : and e : and 1 : or #48 : ld (hl),a      ; (dans le jeu, toujours la 8)
        .fin
"""

# Une touche tenue se répète : le temps passé depuis la dernière fois, d'après la taille de l'onde ; au silence, une courbe allonge la ligne
REPETE = """
        ld a,(rep_c) : or a
        .si nz
          ld a,(muet) : or a : ld a,(dure)
          .si z
            """ + K.TEMPS_PASSE + """
          .fin
          ld e,a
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

# La tâche de ce passage : la dernière condition remplie l'emporte.  Le plus souvent, aucune : un morceau de courbe.
CHOIX = """
        ld a,(lien_ok) : ld hl,aff_lien : cp (hl) : ld (hl),a : ld hl,sale
        .court nz                       ; le Pro Micro vient d'arriver, ou de partir
          set %(Z_MIDI)d,(hl)
        .fin
        ld hl,(cible_n) : ld bc,(aff_n) : or a : sbc hl,bc : ld a,h : or l : ld hl,(cible_n+1) : ld bc,(aff_n+1) : or a : sbc hl,bc : or h : or l : ld d,a
        ld a,(son) : ld hl,aff_son : xor (hl) : or d
        ld hl,(sale) : or h : or l : ld hl,(sale+2) : or h : or l : ld hl,a_faire : or (hl) : inc hl : or (hl) : inc hl : or (hl) : inc hl : or (hl)
        ld hl,m_j_suite
        .si nz
          ld de,m_j_disque
          ld hl,(sale) : ld a,h : or l : ld hl,(sale+2) : or h : or l : ld hl,tx_et : or (hl)
          .court nz
            ld de,m_j_texte
          .fin
          ld a,(cmd) : ld hl,frappe : or (hl)
          .court nz
            ld de,m_j_cmd
          .fin
          ld a,(son) : ld hl,aff_son : cp (hl)
          .court nz
            ld de,m_j_son
          .fin
          ld hl,(cible_n) : ld bc,(aff_n) : or a : sbc hl,bc : ld a,h : or l : ld hl,cible_n+2 : ld b,(hl) : ld hl,aff_n+2 : ld c,a : ld a,b : xor (hl) : or c
          .court nz
            ld de,m_j_note
          .fin
          ex de,hl
        .fin
""" + ATTENTE + """
        ld a,%(AUTRE)d : ld (budget),a                                     ; (les textes et les courbes ont leur propre budget)
        .vers 31
        jp (hl)
"""

NOTE = """                              ; une touche du piano à éteindre ou à allumer
        ld hl,sale : set %(Z_NOTES)d,(hl)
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
        ld c,a : ld a,(vue) : or a
        .saut_si nz m_c_rien            ; (le piano n'est que dans le jeu)
        ld a,c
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
        sub 36 : ld e,%(PIANO)d
""" + """
        cp 12
        .court nc
          sub 12 : ld c,a : ld a,e : add a,14 : ld e,a : ld a,c
        .fin
""" * 4 + """
        cp 12
        .court nc                       ; (le dernier do)
          ld e,%(PIANO)d+70
        .fin
        ld c,a : add a,a : add a,c : add a,%(DOUZE)d : ld l,a : ld h,#%(DOUZE_H)02X
        ld a,(hl) : inc hl : add a,e : ld e,a : ld b,(hl) : inc hl : ld c,(hl) : ld a,%(PIANO_L)d : add a,e : ld l,a : ld h,#%(PIANO_H)02X
        ld ixl,2
        .boucle
""" + "\n".join("ld a,(hl) : xor b : ld (hl),a : inc l : ld a,(hl) : xor c : ld (hl),a : dec l : ld a,h : add a,8 : ld h,a" for _ in range(6)) + """
          ld a,ixl : dec a
          .si nz                        ; la rangée d'après : une touche blanche y a tous ses points
            ld de,#C050 : add hl,de : ld a,b : cp #30
            .saut_si z m_c_rien
            ld a,(hl) : xor b : ld (hl),a : inc l : ld a,(hl) : xor c : ld (hl),a : dec l : ld a,h : add a,8 : ld h,a : ld bc,#FFEE
          .fin
          dec ixl
        .jusqua z
        .saut m_echange
"""

# --- les textes ---------------------------------------------------------------------------------------
# A = une rangée de la colonne de gauche (0 à 17) : à refaire.  Perd A, B, C, H, L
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
        ld hl,sale+1 : bit 3,c
        .court nz
          inc hl
        .fin
        bit 4,c
        .court nz
          inc hl : inc hl
        .fin
        or (hl) : ld (hl),a
"""

# Un autre son : ce qui change dépend de la vue
AUTRE_SON = """
        ld a,(son) : ld hl,aff_son : ld b,(hl) : ld (hl),a : ld c,a : xor a : ld (message),a
        ld hl,sale : set %(Z_SON)d,(hl)
        ld a,(s_banque) : or a : ld a,0
        .court z
          inc a
        .fin
        ld hl,aff_poly : cp (hl)
        .si nz                          ; ondes ou accords : d'autres courbes, d'autres pages
          ld (hl),a : ld a,1 : ld (sel),a
          .saut m_c_tout
        .fin
        ld a,(vue) : or a
        .si z
          ld a,b : xor c : and #F0
          .saut_si nz m_c_rangees       ; une autre banque
          push bc : ld a,b : and 15 : inc a
          .appel m_marque
          pop bc : ld a,c : and 15 : inc a
          .appel m_marque
          .saut m_echange
        .fin
        cp 5
        .saut_si nz m_c_rangees         ; les valeurs des réglages
        ld hl,sale+3 : set %(Z_DISQUE)d-24,(hl) : ld a,(mode) : cp 2
        .saut_si nz m_c_rien
        .saut m_n_finir
"""

# Un texte est en cours, ou bien on commence la première zone à refaire.  IYL = les paires de tranches qui restent, IYH = BUSY, si le
# Pro Micro est là
TEXTE = """
        ld a,(poly) : and %(BUDGET_A)d-%(BUDGET_J)d&255 : add a,%(BUDGET_J)d : ld e,a : ld a,(muet) : or a
        .si nz                          ; au silence : longtemps pour une page entière, peu pour une note (la suivante peut arriver)
          ld hl,(sale+1) : ld a,h : or l : ld e,%(BUDGET)d
          .court z
            ld e,%(BUDGET_C)d
          .fin
        .fin
        ld a,e
        ld iyl,a : ld (budget),a : ld a,(lien_ok) : rrca : rrca : ld iyh,a : xor a : ld (rebond),a      ; (ce passage-ci dure plus qu'un rebond)
        ld a,(tx_et) : or a
        .saut_si z m_t_zone
        ld ix,(tx_src) : ld hl,(tx_ecran) : ld bc,(tx_c)
        .saut m_t_suite
"""

# Ce qu'une étape prend, en paires de tranches (mesuré : le moteur règle ses enveloppes sur ce compte)
prend = lambda n: "ld a,iyl : sub %d : ld iyl,a" % n                       # noqa: E731
ZONE = prend(4) + """
        ld hl,sale : ld b,0 : ld a,(hl) : or a
""" + """
        .court z
          inc hl : ld a,b : add a,8 : ld b,a : ld a,(hl)
        .fin
        or a
""" * 3 + """
        .saut_si z m_c_rien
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
        ld a,b : cp 8
        .saut_si nc m_z_rangee
        ld de,m_zones
        .saut m_t_va
"""

# Va à l'adresse numéro A de la table DE
VA = """
        add a,a : ld l,a : ld h,0 : add hl,de : ld a,(hl) : inc hl : ld h,(hl) : ld l,a
        .vers 31
        jp (hl)
"""

# HL = l'adresse du texte tout prêt numéro A.  Perd A, DE
CHAINE = "add a,a : ld l,a : ld h,0 : ld de,CHAINES : add hl,de : ld a,(hl) : inc hl : ld h,(hl) : ld l,a"
DIX = "ldi : ldi : ldi : ldi : ldi : ldi : ldi : ldi : ldi : ldi"           # un nom, de HL à DE ; perd BC
# A de 1 à 16 -> D, E : ses deux chiffres
DEUX_CHIFFRES = """
        ld d,%(ZERO)d : cp 10
        .court nc
          sub 10 : inc d
        .fin
        add a,%(ZERO)d : ld e,a
"""

# --- l'interprète --------------------------------------------------------------------------------------------------
# IX = le texte, HL = la place à l'écran, B = le fond, C = ce qui change pour la lettre
_BAS = ["set 3,h", "set 4,h", "res 3,h", "set 5,h", "set 3,h", "res 4,h", "res 3,h", "res 5,h"]          # les lignes 0 1 3 2 6 7 5 4, puis 0


def _huit_lignes(octet):
    return "\n".join("%s : %s : %s : %s" % (octet, "dec l" if k & 1 else "inc l", octet, _BAS[k]) for k in range(8)) + "\ninc l : inc hl\n"


LETTRES = """
        .boucle
          ld a,(ix+0) : inc ix : cp #80
          .saut_si nc m_t_ordre
          or a
          .saut_si z m_t_blanc
          ex de,hl : add a,#%(POLICE_L)02X : ld l,a : ld h,#%(POLICE_H)02X : add hl,hl : add hl,hl : add hl,hl : add hl,hl : ex de,hl
""" + _huit_lignes("ld a,(de) : inc e : and c : xor b : ld (hl),a") + """
          ld a,#F5 : in a,(#FF) : cpl : and iyh : ld e,a : ld a,iyl : sub 3 : ld iyl,a
          .court m                      ; assez pour cette fois, ou une note attend
            ld e,1
          .fin
          ld a,e : or a
        .jusqua nz
        .saut m_t_garde
"""
GARDE = """                             ; la suite, au prochain passage
        ld (tx_src),ix : ld (tx_ecran),hl : ld (tx_c),bc
        .saut m_echange
"""

BLANCS = """                            ; E espaces
        .boucle
""" + _huit_lignes("ld (hl),b") + """
          dec iyl : dec e
        .jusqua z
        .saut m_t_suite
"""
BLANC = """                             ; un espace ; assez pour cette fois ?  (effacer un accord prend du temps aussi)
        ld a,iyl : sub 2 : ld iyl,a
        .si m
          dec ix
          .saut m_t_garde
        .fin
        ld e,1
        .saut m_t_blancs
"""

ORDRE = """
        dec iyl : cp #C0
        .si nc
          cp #FF
          .saut_si z m_t_fin
          dec iyl : and 63 : ld e,a
          .saut m_t_blancs
        .fin
        cp #88
        .si c                           ; une place à l'écran, ou la suite du texte
          rra : ld e,(ix+0) : ld d,(ix+1)
          .si c
            push de : pop ix
            .saut m_t_suite
          .fin
          ex de,hl : inc ix : inc ix
          .saut m_t_suite
        .fin
        cp #90
        .si nc                          ; un onglet : est-ce celui de la vue ?
          ld e,a : and 7 : ld d,a : bit 3,e : ld e,#%(JAUNE)02X
          .court nz
            ld e,#%(CYAN)02X
          .fin
          ld a,(vue) : cp d : ld a,e
          .court z
            ld a,#%(ONGLET)02X
          .fin
        .fin
        add a,a : add a,%(COULEURS)d : ld e,a : ld d,#%(PAGE_L)02X : ld a,(de) : ld b,a : inc e : ld a,(de) : ld c,a
        .saut m_t_suite
"""

# --- les zones ---------------------------------------------------------------------------------------------------------
Z_TEXTES = dict(
    m_z_onglets="ld a,(aff_poly)\n.saut m_t_chaine",
    m_z_midi="ld a,(lien_ok) : add a,%(N_MIDI)d\n.saut m_t_chaine",
    m_z_aide="ld a,(mode) : add a,%(N_AIDES)d\n.saut m_t_chaine",
    m_z_titres="""
        ld a,(aff_poly) : or a : ld a,(vue)
        .court nz
          add a,6
        .fin
        add a,%(N_TITRES)d
        .saut m_t_chaine
    """,
    m_t_chaine=CHAINE + " : push hl : pop ix\n.saut m_t_ecrit",
    m_t_tampon=prend(5) + " : ld ix,#%(TAMPON)04X\n.saut m_t_ecrit",
    m_t_ecrit="ld a,1 : ld (tx_et),a\n.saut m_t_suite",
    m_t_fin="""
        xor a : ld (tx_et),a : ld a,iyl : sub %(ENCORE)d : add a,a
        .saut_si nc m_t_zone
        .saut m_echange
    """,
    m_z_son="""                          ; le numéro du son, son nom, une étoile s'il a changé
        ld hl,s_nom : ld de,l_son+12
""" + DIX + """
        ld a,(modif) : or a
        .court nz
          ld a,%(ETOILE)d
        .fin
        ld (l_son+23),a : ld a,(son) : and 15 : inc a
""" + DEUX_CHIFFRES + """
        ld a,d : ld d,e : ld e,a : ld (l_son+9),de : ld ix,l_son
        .saut m_t_ecrit
    """,
    m_z_rangee="""                       ; A = 8 à 25 : une rangée de gauche
        sub 8 : ld (tx_r),a : cp 18
        .saut_si z m_z_disque
        ld l,a : ld h,0 : add hl,hl : add hl,hl : add hl,hl : add hl,hl : ld d,h : ld e,l : add hl,hl : add hl,hl : add hl,de : ld de,#C0F0 : add hl,de
        ld (#%(TAMPON)04X+1),hl : ld a,(vue) : dec a : cp 4
        .saut_si c m_z_reglage
        ld a,(tx_r) : or a
        .si z                           ; le titre de la banque
          ld a,(vue) : or a : ld a,(son)
          .court nz
            ld a,#70
          .fin
          rrca : rrca : rrca : rrca : and 7 : ld b,a : add a,%(ZERO)d+1 : ld h,a : ld l,#%(ROSE)02X : ld (#%(TAMPON)04X+3),hl
          ld hl,#%(AILLEURS)02X00 : ld (#%(TAMPON)04X+5),hl : ld a,b : add a,%(N_BANQUES)d
          """ + CHAINE + """
          ld (#%(TAMPON)04X+7),hl
          .saut m_t_tampon
        .fin
        cp 17
        .si z                           ; la dernière : rien, ou le piano
          ld a,(vue) : or a
          .saut_si z m_t_zone
          ld hl,#%(BLANCS)02X%(CYAN)02X+8*256 : ld (#%(TAMPON)04X+3),hl : ld a,255 : ld (#%(TAMPON)04X+5),a
          .saut m_t_tampon
        .fin
        dec a : ld b,a : ld a,(vue) : or a : ld a,(son)          ; un son : son numéro, son nom
        .court nz
          ld a,(place) : or #70
        .fin
        ld c,a : and #70 : or b : ld h,a : ld l,0 : srl h : rr l : srl h : rr l : ld de,#%(SONS)04X+%(LG)d : add hl,de
        ld a,c : xor b : and 15 : ld de,#%(CYAN)02X%(JAUNE)02X
        .court z
          ld de,#%(CHOISI)02X%(CHOISI)02X
        .fin
        ld a,d : ld (#%(TAMPON)04X+3),a : ld a,e : ld (#%(TAMPON)04X+6),a : ld a,b : inc a
""" + DEUX_CHIFFRES + """
        ld a,d : ld d,e : ld e,a : ld (#%(TAMPON)04X+4),de : xor a : ld (#%(TAMPON)04X+7),a : ld de,#%(TAMPON)04X+8
""" + DIX + """
        xor a : ld (de),a : inc e : dec a : ld (de),a
        .saut m_t_tampon
    """,
    m_z_disque="""                       ; le nom, le curseur, la place et le message
        ld a,(vue) : cp 5
        .saut_si nz m_t_zone
        ld hl,s_nom : ld de,l_disque+4
""" + DIX + """
        ld a,(curseur) : ld e,a : ld d,0 : ld hl,s_nom : add hl,de : ld b,(hl) : add a,a : add a,#%(AT_NOM)02X : ld (l_disque+15),a
        ld a,b : ld (l_disque+18),a : ld a,(mode) : cp 2 : ld a,#%(JAUNE)02X
        .court z
          ld a,#%(CURSEUR)02X
        .fin
        ld (l_disque+17),a : ld a,(place) : ld h,a : ld l,0 : srl h : rr l : srl h : rr l : ld de,#%(PERSO)04X+%(LG)d : add hl,de : ld de,l_disque+26
""" + DIX + """
        ld a,(place) : inc a
""" + DEUX_CHIFFRES + """
        ld a,d : ld d,e : ld e,a : ld (l_disque+23),de : ld a,(message) : add a,%(N_MESSAGES)d
        """ + CHAINE + """
        ld (l_disque+40),hl : ld ix,l_disque
        .saut m_t_ecrit
    """,
    m_z_notes="""                        ; les notes jouées, en haut à droite ; pour un accord, aussi à côté de ses voix
        """ + prend(12) + """
        ld hl,#%(AT_NOTES)04X : ld (#%(TAMPON)04X+1),hl : ld hl,#%(TAMPON)04X+3 : ld (hl),#%(ROSE)02X
""" + "inc l : ld (hl),0\n" * 12 + """
        ex de,hl : ld hl,cible_n+2 : ld ixl,3
        .boucle                         ; de droite à gauche
          ld a,(hl) : dec hl : or a
          .si nz
            push hl
            .appel m_nomme
            ex de,hl : ld (hl),c : dec l : ld c,a : rla
            .court c
              ld (hl),%(DIESE)d : dec l
            .fin
            ld a,c : and #80 : ld b,a : ld a,(aff_poly) : or b
            .court z                    ; (seule, une note a toujours trois lettres)
              dec l
            .fin
            ld a,c : and 127 : ld (hl),a : dec l : dec l : ex de,hl : pop hl
          .fin
          dec ixl
        .jusqua z
        ld a,e : cp #%(TAMPON)04X+15&255
        .court nz
          inc e : ld a,%(FLECHE)d : ld (de),a
        .fin
        ld ix,#%(TAMPON)04X+17 : ld a,(vue) : cp 5 : ld a,(aff_poly)
        .court z
          xor a
        .fin
        or a
        .si nz
          """ + prend(12) + """
          ld (ix-1),#%(JAUNE)02X : ld de,#%(AT_VOIX)04X : ld a,(vue) : or a
          .court nz
            ld e,#%(AT_VOIX_R)02X
          .fin
          ld hl,cible_n : ld b,3
          .boucle
            ld (ix+0),#80 : ld (ix+1),e : ld (ix+2),d : ld a,(hl) : inc hl : or a
            .si nz
              push hl
              .appel m_nomme
              ld (ix+5),c : ld c,a : and 127 : ld (ix+3),a : ld a,c : rla : sbc a,a : and %(DIESE)d : ld (ix+4),a : pop hl
            .sinon
              ld (ix+3),a : ld (ix+4),a : ld (ix+5),a
            .fin
            push hl : ld hl,320 : add hl,de : ex de,hl : pop hl : ld a,ixl : add a,6 : ld ixl,a : dec b
          .jusqua z
          inc ixl
        .fin
        ld (ix-1),255
        .saut m_t_tampon
    """,
)

# Effacer ef_n rangées de 32 octets.  (La pile sert à écrire : là, aucun noyau appelé)
EFFACE = """
        .boucle
          ld a,(ef_n) : ld de,#C0F0 : cp %(EF_COTE)d+1
          .court nc
            sub %(EF_COTE)d : ld e,#D0
          .fin
          ld l,a : ld h,0 : add hl,hl : add hl,hl : add hl,hl : add hl,hl : ld b,h : ld c,l : add hl,hl : add hl,hl : add hl,bc : add hl,de
          ld de,0 : ld c,8
          .large
          .boucle
            ld sp,hl
""" + "push de : " * 15 + "push de" + """
            ld a,h : add a,8 : ld h,a : dec c
          .jusqua z
          ld sp,#%(PILE)04X
          .serre
          ld hl,ef_n : dec (hl) : ld c,(hl) : ld a,iyl : sub 10 : ld iyl,a : add a,a : sbc a,a : ld b,a
          ld a,#F5 : in a,(#FF) : cpl : and iyh : or b : ld b,a : ld a,c : or a
          .court z
            ld b,1
          .fin
          ld a,b : or a
        .jusqua nz
        ld a,(ef_n) : or a
        .saut_si z m_z_listes
        ld hl,sale : set %(Z_EFFACE)d,(hl)
        .saut m_echange
"""

# Les 36 touches blanches, entaillées en haut par les noires.  Une ligne = 36 couples d'octets, de droite à gauche : le dernier do, et cinq
# octaves.  Si une note attend, elle passe d'abord : on recommencera tout
PIANO = """
        ld a,(vue) : or a
        .saut_si nz m_t_zone
        ld h,a : ld l,a : ld (aff_n),hl : ld (aff_n+2),a : ld hl,sale : set %(Z_NOTES)d,(hl)      ; (les touches qui jouent seront rallumées)
        ld ix,#%(LIGNE_PIANO)04X : ld iy,#0E0F : ld hl,#0E03 : ld (tx_u),hl : ld bc,#080F : ld de,#0803 : ld a,#%(LIGNE_PIANO)04X+2*%(H_NOIRE)d&255 : ld (tmp_n),a
        .boucle
          .boucle
            ld l,(ix+0) : ld h,(ix+1) : inc ixl : inc ixl : ld a,l : add a,%(PIANO)d+72 : ld l,a : ld a,5
            .large
            ld sp,hl : ld hl,(tx_u) : push iy
            .boucle
              push hl : push de : push de : push bc : push hl : push de : push bc                  ; si, la, sol, fa, mi, ré, do
              dec a
            .jusqua z
            ld sp,#%(PILE)04X
            .serre
            ld a,(lien_ok) : rrca : rrca : ld h,a : ld a,#F5 : in a,(#FF) : cpl : and h
            .si nz
              ld hl,sale : set %(Z_PIANO)d,(hl)
              .saut m_echange
            .fin
            ld a,(tmp_n) : cp ixl
          .jusqua z
          ld bc,#0E0F : ld d,b : ld e,c : ld (tx_u),bc : cp #%(LIGNE_PIANO_FIN)02X : ld a,#%(LIGNE_PIANO_FIN)02X : ld (tmp_n),a
        .jusqua z
        ld a,(budget) : sub 80 : ld iyl,a
        .saut m_echange
"""

# A = une note -> A = sa lettre (+ 128 : un dièse), C = le chiffre de l'octave.  Garde B, DE, IX
NOMME = """
""" + """
        cp 24
        .court c
          add a,12
        .fin
""" * 2 + """
        sub 24 : ld c,%(ZERO)d : cp 96
        .court nc
          sub 96 : ld c,%(ZERO)d+8
        .fin
        cp 48
        .court nc
          sub 48 : inc c : inc c : inc c : inc c
        .fin
        cp 24
        .court nc
          sub 24 : inc c : inc c
        .fin
        cp 12
        .court nc
          sub 12 : inc c
        .fin
        add a,%(NOMS_NOTES)d : ld l,a : ld h,#%(PAGE_L)02X : ld a,(hl)
"""

# --- les commandes ------------------------------------------------------------------------------------------
# Codes : HAUT, BAS, GAUCHE, DROITE, EFFACE, RETURN, ESC, ESPACE, TAB, une page (f1 à f8 : 16 à 23), COPY, rien, et les flèches avec SHIFT
COMMANDE = """
        ld hl,frappe : ld a,(hl) : or a
        .si nz                          ; une lettre du nom
          ld (hl),0 : dec a : ld l,a : ld h,0 : ld de,#%(FRAPPE)04X : add hl,de : ld a,(hl) : or a
          .saut_si nz m_n_ecrire
          .saut m_echange
        .fin
        ld hl,cmd : ld a,(hl) : ld (hl),0 : and 31 : ld c,a : and 1 : add a,a : dec a : ld b,a     ; B = -1 ou 1
        ld a,c : cp 16
        .court nc
          ld a,9
        .fin
        ld e,a : ld a,(mode) : rlca : rlca : rlca : rlca : or e : ld de,m_actions
        .saut m_t_va
"""

VERS_ECHANGE = "\n        .saut m_echange\n"
AIDE = "ld hl,sale : set %(Z_AIDE)d,(hl)\n"
SON = "ld hl,sale : set %(Z_SON)d,(hl)\n"
DISQUE = "ld hl,sale+3 : set %(Z_DISQUE)d-24,(hl)\n"

ACTIONS = dict(
    # --- partout
    m_c_rien=VERS_ECHANGE,
    m_c_octave="""
        ld a,b : neg : ld b,a : add a,a : add a,b : add a,a : add a,a : ld hl,octave : add a,(hl) : ld e,a : add a,24 : cp 49       ; de -24 à 24
        .court c
          ld (hl),e
        .fin
        ld a,1 : ld (ev_tout),a
    """ + VERS_ECHANGE,
    m_c_silence="xor a : ld (porte),a : ld (touche),a : inc a : ld (ev_tout),a" + VERS_ECHANGE,
    m_c_page="""
        ld a,c : sub 16 : cp 6
        .saut_si nc m_c_rien
        ld hl,vue : cp (hl)
        .saut_si z m_c_rien
        .saut m_c_vue
    """,
    m_c_suivante="""
        ld a,(vue) : inc a : cp 6
        .court nc
          xor a
        .fin
        .saut m_c_vue
    """,
    m_c_fermer="xor a\n.saut m_c_vue",
    m_c_regler="ld a,1\n.saut m_c_vue",
    m_c_vue="""                          ; A = la vue : 0 le jeu, 1 à 4 les réglages, 5 le disque
        ld hl,vue : ld b,(hl) : ld (hl),a : ld c,a : ld e,0 : or a
        .court nz
          inc e
        .fin
        cp 5
        .court z
          ld e,4
        .fin
        ld a,e : ld (mode),a : xor a : ld (message),a : ld (curseur),a : dec e
        .si z
          ld a,c : dec a : ld (ed_page),a : ld a,1 : ld (sel),a
        .fin
        ld a,(son) : cp 112
        .si nc                          ; (un son de l'utilisateur sera remis à sa place)
          and 15 : ld (place),a
        .fin
        ld a,b : dec a : cp 4 : sbc a,a : ld d,a : ld a,c : dec a : cp 4 : sbc a,a : and d
        .saut_si z m_c_tout
        ld a,(aff_poly) : or a : ld a,%(EF_PEU)d         ; d'une page de réglages à l'autre : les deux premières courbes
        .court nz
          xor a
        .fin
        ld hl,ef_n : ld b,(hl)
        .max b
        ld (hl),a : or a : ld a,1<<%(Z_ONGLETS)d|1<<%(Z_TITRES)d
        .court nz
          inc a
        .fin
        ld hl,sale : or (hl) : ld (hl),a
        .saut m_c_rangees
    """,
    m_c_rangees="""                      ; les 18 rangées, et les courbes de la vue
        ld hl,sale+1 : ld a,#FF : ld (hl),a : inc hl : ld (hl),a : inc hl : ld a,3 : or (hl) : ld (hl),a
        .saut m_c_courbes
    """,
    m_c_tout="""
        ld a,%(EF_TOUT)d : ld (ef_n),a : ld (ef_tout),a : ld hl,#FFFF : ld (sale),hl : ld hl,#7FF : ld (sale+2),hl
        .saut m_c_courbes
    """,
    # --- jouer
    m_c_son="ld hl,ctl+2 : ld a,(hl) : ld c,a : add a,b : xor c : and 15 : xor c : ld (hl),a" + VERS_ECHANGE,
    m_c_banque="ld a,b : add a,a : add a,a : add a,a : add a,a : ld hl,ctl+2 : add a,(hl) : and 127 : ld (hl),a" + VERS_ECHANGE,
    m_c_finir="ld a,3 : ld (mode),a\n" + AIDE + VERS_ECHANGE,
    m_c_rester="xor a : ld (mode),a\n" + AIDE + VERS_ECHANGE,
    # --- le disque
    m_d_place="""
        ld a,(place) : ld e,a : add a,b : and 15 : ld (place),a : inc a
        .appel m_marque
        ld a,e : inc a
        .appel m_marque
    """ + DISQUE + VERS_ECHANGE,
    m_d_nom="ld a,2 : ld (mode),a : ld (vierge),a : xor a : ld (curseur),a\n" + AIDE + DISQUE + VERS_ECHANGE,
    m_d_garder="ld a,1 : ld (enreg),a : ld (message),a\n" + DISQUE + VERS_ECHANGE,      # d'abord un message, puis le disque
    # --- régler
    m_e_origine="""
        ld a,(rep_n) : or a
        .saut_si nz m_c_rien
        ld (message),a : dec a : ld (son),a            ; le son sera relu
    """ + SON + DISQUE + """
        ld a,(vue) : cp 5
        .saut_si z m_c_rien
        .saut m_c_rangees
    """,
    m_e_ligne="""                        ; le réglage d'avant ou d'après, sans s'arrêter aux titres
        ld d,b : ld a,(sel) : ld e,a
        .appel m_marque
        .boucle
          ld a,e : add a,d
          .court m
            ld a,17
          .fin
          cp 18
          .court nc
            xor a
          .fin
          ld e,a
          .appel m_code
          dec a : cp 127
        .jusqua c
        ld a,e : ld (sel),a
        .appel m_marque
    """ + VERS_ECHANGE,
    m_e_valeur="""
        ld a,b : ld (sens),a : ld d,a : ld a,(rep_n) : cp 12 : ld a,b
        .court nc                       ; touche tenue : quatre fois plus vite
          add a,a : add a,a : ld d,a
        .fin
        ld a,c : cp 12 : ld a,b
        .court nc                       ; avec SHIFT : dix fois
          add a,a : add a,a : add a,b : add a,a : ld d,a
        .fin
        ld a,d : ld (pas),a : ld a,(sel)
        .appel m_code
        .appel m_fiche
        ld a,(ix+5) : add a,a : ld l,a : ld h,0 : ld de,m_formats : add hl,de : ld a,(hl) : inc hl : ld h,(hl) : ld l,a
        ld a,(ix+2) : add a,s_banque&255 : ld e,a : ld d,s_banque>>8 : ld a,(de) : ld (avant),a
        .vers 31
        jp (hl)
    """,
    # --- modifier une valeur : DE = où elle est
    m_v_mot="ld a,(sens) : ld (pas),a\n.saut m_v_nombre",
    m_v_baisse="ld a,(pas) : neg : ld (pas),a\n.saut m_v_nombre",
    m_v_nombre="""
        ld a,(avant) : add a,128 : ld hl,pas : add a,(hl) : ld b,(ix+3)
        .max b
        ld b,(ix+4)
        .min b
        sub 128 : ld (de),a
        ld a,(ix+5) : cp %(F_SIGNE)d : ld a,(ix+6)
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
        ld a,(avant) : ld c,a : ld a,(ix+5) : cp %(F_TEMPS)d
        .court z                        ; un rang qui grandit vers la droite
          ld a,(ix+4) : sub c
        .sinon
          ld a,c : sub (ix+3)
        .fin
        ld b,a : ld a,c : or a
        .court z
          ld b,#FE                      ; « rien » est juste avant le premier
        .fin
        ld a,(pas) : add a,a : add a,b : cp #C0        ; (de -22 à 132)
        .si nc
          xor a : ld b,(ix+6) : bit 7,b
          .si nz
            ld (de),a
            .saut m_v_fait
          .fin
        .fin
        ld c,a : ld a,(ix+4) : sub (ix+3) : ld b,a : ld a,c
        .min b
        ld c,a : ld a,(ix+5) : cp %(F_TEMPS)d
        .court z
          ld a,(ix+4) : sub c
        .sinon
          ld a,(ix+3) : add a,c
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
        ld a,(ix+6) : or a
        .si z                           ; oscillateur A : la note reste à la même octave
          ld a,b : sub (hl) : ld hl,s_transp : add a,(hl) : add a,128 : ld b,128-24
          .max b
          ld b,128+24
          .min b
          sub 128 : ld (hl),a
        .fin
        ld hl,sale+1 : ld a,(hl) : or #3E : ld (hl),a       ; (les deux familles, les deux images)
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
    m_v_fait="ld a,1 : ld (maj),a : ld (edite),a : ld (modif),a\n" + SON + "ld a,(sel)\n.appel m_marque" + VERS_ECHANGE,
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
    m_n_ecrire="""
        ld c,a : ld a,(vierge) : or a
        .si nz                          ; la première frappe efface l'ancien nom (une flèche d'abord : on le corrige)
          ld hl,s_nom : xor a
""" + "          ld (hl),a : inc hl\n" * 10 + """
        .fin
        ld a,(curseur) : ld e,a : ld d,0 : ld hl,s_nom : add hl,de : ld (hl),c : cp 9
        .court c
          inc a
        .fin
        ld (curseur),a : ld a,1 : ld (modif),a
        .saut m_n_montre
    """,
    m_n_montre="xor a : ld (vierge),a\n" + SON + DISQUE + VERS_ECHANGE,
    m_n_finir="ld a,4 : ld (mode),a\n" + AIDE + DISQUE + VERS_ECHANGE,
)

# Par mode : jouer, régler, écrire un nom, quitter ?, disque.  Dans chacun : HAUT, BAS, GAUCHE, DROITE, EFFACE, RETURN, ESC, ESPACE, TAB, une page,
# COPY, rien, puis les flèches avec SHIFT
_r, _o = "m_c_rien", "m_c_octave"
TABLE_ACTIONS = [
    ["m_c_son", "m_c_son", "m_c_banque", "m_c_banque", _r, "m_c_regler", "m_c_finir", "m_c_silence", "m_c_suivante", "m_c_page", _r, _r, _o, _o, _r, _r],
    ["m_e_ligne", "m_e_ligne", "m_e_valeur", "m_e_valeur", "m_e_origine", _r, "m_c_fermer", "m_c_silence", "m_c_suivante", "m_c_page", _r, _r, _o, _o,
     "m_e_valeur", "m_e_valeur"],
    ["m_n_finir", "m_n_finir", "m_n_curseur", "m_n_curseur", "m_n_effacer", "m_n_finir", "m_n_finir", "m_n_espace", "m_n_finir", "m_n_chiffre", "m_n_finir"] + [_r] * 5,
    ["m_c_rester"] * 6 + ["m_c_quitter"] + ["m_c_rester"] * 9,
    ["m_d_place", "m_d_place", _r, _r, "m_e_origine", "m_d_garder", "m_c_fermer", "m_c_silence", "m_c_suivante", "m_c_page", "m_d_nom", _r, _o, _o, _r, _r]]
assert all(len(l) == 16 for l in TABLE_ACTIONS)
# Par format (tools/reglages.py) : comment changer la valeur, comment l'écrire
CHANGER = dict(N="nombre", S="nombre", B="baisse", P="phase", T="temps", H="temps", E="mot", F="famille", I="image")
ECRIRE = dict(N="nombre", S="signe", B="baisse", P="phase", T="temps", H="hertz", E="mot", F="famille", I="image")

# A = une rangée de la page -> A = ce qui s'y trouve : 0 rien, 1 à 127 un réglage, 128 et plus un titre.  Garde DE, IX
CODE = """
        ld c,a : ld a,(aff_poly) : add a,a : add a,a : ld hl,ed_page : add a,(hl) : add a,a : ld b,a : add a,a : add a,a : add a,a : add a,b : add a,c
        ld l,a : ld h,#%(PAGE_L)02X : ld a,(hl)
"""
# IX = la fiche du réglage A
FICHE = """
        dec a : ld l,a : ld h,0 : ld d,h : ld e,l : add hl,hl : add hl,hl : add hl,hl : or a : sbc hl,de : ld de,FICHES : add hl,de : push hl : pop ix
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

# --- une rangée de réglage --------------------------------------------------------------------------------------
REGLAGE = prend(8) + """
        ld a,(tx_r)
        .appel m_code
        or a
        .si z                           ; du vide
          ld hl,#%(BLANCS)02X%(CYAN)02X+22*256 : ld (#%(TAMPON)04X+3),hl : ld a,255 : ld (#%(TAMPON)04X+5),a
          .saut m_t_tampon
        .fin
        .si m                           ; un titre
          add a,a : add a,%(SECTIONS)d : ld l,a : ld h,#%(SECTIONS_H)02X : ld a,(hl) : inc hl : ld h,(hl) : ld l,a : ld bc,#%(ROSE)02X16
        .sinon
          .appel m_fiche
          ld l,(ix+0) : ld h,(ix+1) : ld bc,#%(CYAN)02X0F
        .fin
        ld a,(hl) : inc hl : push bc : push af : ld a,b : ld de,#%(TAMPON)04X+3 : ld (de),a : inc e
""" + "ldi\n" * (X.LARGE_NOM - 1) + """
        pop af : pop bc : ld b,a : add a,#%(TAMPON)04X+4&255 : ld e,a : ld a,c : sub b : or #%(BLANCS)02X : ld (de),a : inc e
        ld a,c : cp 15
        .si nz
          ld a,255 : ld (de),a
          .saut m_t_tampon
        .fin
        ld a,(sel) : ld hl,tx_r : cp (hl) : ld a,#%(JAUNE)02X
        .court z
          ld a,#%(CHOISI)02X
        .fin
        ld (de),a : inc e
        ld a,(ix+5) : add a,a : ld l,a : ld h,0 : ld bc,m_ecritures : add hl,bc : ld a,(hl) : inc hl : ld h,(hl) : ld l,a
        ld a,(ix+2) : add a,s_banque&255 : ld c,a : ld b,s_banque>>8 : ld a,(bc)
        .vers 31
        jp (hl)
"""

ECRITURES = dict(
    # A = la valeur, BC = où elle est, IX = la fiche ; DE = où écrire les 7 lettres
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
          .saut m_f_sept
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
        ld b,a : rrca : rrca : rrca : rrca : and 7 : add a,%(BCD)d : ld l,a : ld h,#%(PAGE_L)02X
        ld a,b : and 15 : or a : daa : add a,(hl) : daa : ld b,a
        ld a,(ix+5) : cp %(F_BAISSE)d : ld hl,#%(BLANCS)02X00+6*256
        .court z                        ; (« DB »)
          ld hl,#%(BLANCS)02X01+3*256
        .fin
        ld a,b : cp 16
        .court nc
          dec h
        .fin
        ld a,c : or a
        .court nz
          dec h
        .fin
        ld a,h : ld (de),a : inc e : ld a,c : or a
        .court nz
          ld (de),a : inc e
        .fin
        ld a,b : rrca : rrca : rrca : rrca : and 15
        .court nz
          add a,%(ZERO)d : ld (de),a : inc e
        .fin
        ld a,b : and 15 : add a,%(ZERO)d : ld (de),a : inc e : dec l
        .court z
          xor a : ld (de),a : inc e : ld a,%(D)d : ld (de),a : inc e : ld a,%(B)d : ld (de),a : inc e
        .fin
        ld a,255 : ld (de),a
        .saut m_t_tampon
    """,
    m_f_temps="""
        or a
        .saut_si z m_f_rien
        ld c,a : ld a,(ix+6) : and 127 : add a,c : ld c,a : ld a,%(T_MAX)d : sub c : and #FE : ld c,a : ld hl,#%(S)02X%(M)02X
        cp %(SECONDES)d
        .court nc                       ; des secondes : une lettre de moins
          xor a : ld (de),a : inc e : ld hl,#FF%(S)02X
        .fin
        ld (tx_u),hl : ld b,0 : ld hl,TEMPS : add hl,bc
        .saut m_f_quatre
    """,
    m_f_hertz="""
        or a
        .saut_si z m_f_rien
        sub %(T_MIN)d : and #FE : ld c,a : ld b,0 : ld hl,#%(Z)02X%(H)02X : ld (tx_u),hl : ld hl,HERTZ : add hl,bc
        .saut m_f_quatre
    """,
    m_f_quatre="""                       ; quatre chiffres (ou virgule, ou espace), puis l'unité
        ld b,#%(PAGE_L)02X
""" + """
        ld a,(hl) : rrca : rrca : rrca : rrca : and 15 : add a,%(CHIFFRES)d : ld c,a : ld a,(bc) : ld (de),a : inc e
        ld a,(hl) : inc hl : and 15 : add a,%(CHIFFRES)d : ld c,a : ld a,(bc) : ld (de),a : inc e
""" * 2 + """
        xor a : ld (de),a : inc e : ld hl,(tx_u) : ld a,l : ld (de),a : inc e : ld a,h : ld (de),a : inc e : ld a,255 : ld (de),a
        .saut m_t_tampon
    """,
    m_f_rien="ld a,#%(BLANCS)02X+6 : ld (de),a : inc e : ld a,%(MOINS)d : ld (de),a : inc e : ld a,255 : ld (de),a\n.saut m_t_tampon",
    m_f_mot="add a,(ix+6)\n.saut m_f_sept",
    m_f_sept="""                         ; le mot numéro A
        ld l,a : ld h,0 : ld b,h : ld c,l : add hl,hl : add hl,hl : add hl,hl : or a : sbc hl,bc : ld bc,MOTS : add hl,bc
""" + "ldi\n" * 7 + """
        ld a,255 : ld (de),a
        .saut m_t_tampon
    """,
    m_f_famille="""
        push de : ld d,b : ld e,c
        .appel m_famille
        pop de : ld a,b : add a,%(MOT_FAMILLE)d
        .saut m_f_sept
    """,
    m_f_image="""
        push de : ld d,b : ld e,c : dec e
        .appel m_famille
        ld a,b : add a,a : add a,a : add a,%(FAM_B)d+1 : ld l,a : ld h,#%(PAGE_L)02X
        ld a,(de) : sub (hl) : ld c,a : inc e : ld a,(de) : srl a : add a,c : pop de
        .saut m_f_nombre
    """,
)

VARIABLES = """
; --- les variables de cette partie ------------------------------------------------------
vue:      db 0                  ; 0 : le jeu ; 1 à 4 : les réglages ; 5 : le disque
mode:     db 0                  ; 0 : jouer ; 1 : régler ; 2 : écrire un nom ; 3 : quitter ? ; 4 : le disque
ed_page:  db 0                  ; la page de réglages (0 à 3),
sel:      db 1                  ;   et la rangée choisie
curseur:  db 0                  ; dans le nom
vierge:   db 0                  ; pas encore touché
place:    db 0                  ; dans la banque de l'utilisateur
message:  db 0
modif:    db 0                  ; 1 : le son a changé depuis qu'il a été lu
a_faire:
enreg:    db 0                  ; 1 : à enregistrer
cmd:      db 0                  ; la commande à faire
frappe:   db 0                  ; la touche (+ 1) d'une lettre
tx_et:    db 0                  ; 1 : un texte est en cours,
tx_src:   dw 0                  ;   ce qu'il en reste,
tx_ecran: dw 0                  ;   où,
tx_c:     dw 0                  ;   et ses couleurs
tx_r:     db 0                  ; la rangée en préparation
tx_u:     dw 0                  ;   et l'unité de sa valeur
rebond:   db 0
dure:     db 0                  ; au silence : la durée de la ligne d'avant, en pas de 256 µs
rep_c:    db 0                  ; la commande qui se répète, combien de fois, et quand
rep_n:    db 0
rep_t:    dw 0
sens:     db 0
pas:      db 0
avant:    db 0
tmp_n:    db 0
sale:     db #FF,#FF,#FF,#07    ; les zones à refaire
ef_n:     db %d                 ; les rangées qui restent à effacer
ef_tout:  db 1                  ; 1 : la courbe du bas aussi
aff_poly: db 0
aff_son:  db #FF
l_disque: db %s
""" % (EF_TOUT, ",".join("#%02X" % x for x in X.place(5, 26) + bytes([X.C_JAUNE]) + bytes(10) + X.place(5, 26) + bytes([X.C_JAUNE, 0])
                + X.place(6, 26) + bytes([X.C_JAUNE, 1, 1, 0]) + bytes(10) + X.place(9, 17) + bytes([X.AILLEURS, 0, 0])))


def valeurs():
    f, code = R.FORMATS.index, X.CODE
    bas, haut = (lambda n: ADR[n] & 255), (lambda n: ADR[n] >> 8)
    ligne = E.T_LIGNES + 2 * (D.PIANO[1] - D.LIGNE_0)
    v = {n: g for n, g in globals().items() if n.startswith(("Z_", "EF_")) and isinstance(g, int)}
    v.update({n[2:]: getattr(X, n) for n in ("C_CYAN", "C_JAUNE", "C_ROSE", "C_CHOISI", "C_ONGLET", "C_CURSEUR")})
    v.update({n: getattr(X, n) for n in ("AILLEURS", "BLANCS", "N_TITRES", "N_AIDES", "N_MIDI", "N_MESSAGES", "N_BANQUES")})
    v.update({c: code[c] for c in "DBSMZH"})
    v.update(
        TOUCHES=E.TOUCHES, LU=E.TOUCHES << 8 | 0x50, REPETES=E.EFFACER + 1, DELAI=DELAI, INTERVALLE=INTERVALLE, REBOND=REBOND, SILENCE=SILENCE, BUDGET_J=BUDGET_J, BUDGET_A=BUDGET_A, AUTRE=AUTRE, PILE=E.PILE, BUDGET=BUDGET, BUDGET_C=BUDGET_C, ENCORE=ENCORE,
        PIANO=D.PIANO[0] // 4, PIANO_L=E.adresse(0, D.PIANO[1]) & 255, PIANO_H=E.adresse(0, D.PIANO[1]) >> 8, LIGNE_PIANO=ligne, H_NOIRE=D.H_NOIRE,
        LIGNE_PIANO_FIN=ligne + 2 * D.PIANO[2] & 255, DOUZE=bas("DOUZE"), DOUZE_H=haut("DOUZE"), POLICE_L=ADR["POLICE"] >> 4 & 255, POLICE_H=ADR["POLICE"] >> 12,
        COULEURS=bas("COULEURS") - 2 * X.C_CYAN & 255, PAGE_L=PAGE_L, TAMPON=TAMPON, SONS=SONS, PERSO=PERSO, LG=LG, FRAPPE=FRAPPE,
        AT_NOM=0xC000 + 80 * 5 + 52 & 255, AT_NOTES=0xC000 + 80 + 56, AT_VOIX=0xC000 + 240 + 50, AT_VOIX_R=0xC000 + 240 + 64 & 255,
        ZERO=code["0"], ETOILE=code["*"], DIESE=code["#"], FLECHE=code["►"], PLUS=code["+"], MOINS=code["-"], NOMS_NOTES=bas("NOMS_NOTES"),
        FAM_B=bas("FAMILLES"), FAM_H=PAGE_L, N_FAMILLES=len(R.FAMILLES), F_SIGNE=f("S"), F_TEMPS=f("T"), F_BAISSE=f("B"), SECTIONS=bas("SECTIONS"),
        SECTIONS_H=haut("SECTIONS"), BCD=bas("BCD"), CHIFFRES=bas("CHIFFRES"), T_MAX=R.T_MAX, T_MIN=R.T_MIN, SECONDES=2 * R.SECONDES,
        MOT_NON=R.RANG_MOTS["non_oui"], MOT_FAMILLE=R.RANG_MOTS["famille"])
    assert ligne & 255 < v["LIGNE_PIANO_FIN"] and v["AT_NOM"] + 18 < 256 and haut("SECTIONS") == ADR["SECTIONS"] + len(TABLES["SECTIONS"][1]) - 1 >> 8
    assert haut("DOUZE") == ADR["DOUZE"] + 38 >> 8 and R.PAGES[0] and ADR["PAGES"] & 255 == 0
    return v


# La fenêtre est trop petite : le reste va où il y a de la place
SECTIONS = {"m_e_": "haut", "m_v_": "haut", "m_c_": "bas", "m_n_": "bas", "m_d_": "bas", "m_z_efface": "courbes", "m_z_piano": "courbes", "m_z_son": "courbes",
            "m_z_onglets": "courbes", "m_z_midi": "courbes", "m_z_reglage": "bas", "m_z_titres": "courbes", "m_z_aide": "courbes"}
EN_LIGNE = ("m_t_suite", "m_t_blancs")                                                         # (le temps y compte)


def fenetre(c):
    """Pose tout ceci dans la fenêtre (c : gen_moteur.Moteur)."""
    v = valeurs()
    pose = lambda texte: c.controle(texte % v)                             # noqa: E731
    morceaux = [("m_j_note", NOTE), ("m_j_son", AUTRE_SON), ("m_j_texte", TEXTE), ("m_t_zone", ZONE), ("m_t_va", VA), ("m_t_suite", LETTRES), ("m_t_garde", GARDE), ("m_t_blancs", BLANCS),
                ("m_t_blanc", BLANC), ("m_t_ordre", ORDRE), ("m_z_efface", EFFACE), ("m_z_piano", PIANO)] + list(Z_TEXTES.items()) \
        + [("m_z_reglage", REGLAGE), ("m_j_cmd", COMMANDE)] + list(ECRITURES.items()) + list(ACTIONS.items())
    for nom, _ in morceaux:
        if nom not in ("m_t_ordre", "m_t_blanc", "m_t_fin"):               # (ceux-là : là où le premier saut les met)
            c.points[nom] = (P, None)
    for nom in "m_j_disque", "m_c_quitter", "m_c_rentre":
        c.points[nom] = (P, None)
    c.points["m_t_suite"], c.points["m_t_blancs"], c.points["m_z_efface"] = (LETTRE_P, None), (BLANCS_P, None), (P, None)
    c.l = c.fen
    c.serrer(True)
    for nom, texte in ("m_marque", MARQUE), ("m_code", CODE), ("m_fiche", FICHE), ("m_famille", FAMILLE), ("m_nomme", NOMME):
        c.sous(nom, E_SOUS, texte % v)
    c.entree("m_fen", P)
    pose("ld iyl,0 : xor a : ld (budget),a" + ATTENTE + """
        .etiquette m_fen1
        ld hl,rang : inc (hl)
    """ + CLAVIER + """
        .etiquette m_fen2
    """ + REPETE + "\n.etiquette m_fen3")
    pose("""
        ld a,(etape) : or a
        .si nz                          ; une note démarre : l'écran attendra
          .saut m_c_rentre
        .fin
        .etiquette m_fen4
    """ + PIANO_SEUL + ".etiquette m_fen5\n" + CHOIX)
    for nom, texte in morceaux:
        c.l = getattr(c, SECTIONS.get(nom, SECTIONS.get(nom[:4], "fen")))
        c.entree(nom, c.points[nom][0])
        c.serrer(nom not in EN_LIGNE)
        pose(texte)
    c.serrer(True)
    c.l = c.bas
    c.entree("m_c_rentre", P)                 # l'onde suivante se prépare tout de suite, sans passer par m_ctl (la fenêtre disparaît)
    pose("ld bc,#7FC7 : out (c),c" + VERS_ECHANGE)
    c.l = c.haut
    c.entree("m_c_quitter", P)
    c.controle("jp m_quitter")
    c.entree("m_j_disque", P)
    c.controle("jp m_disque")
    dw = lambda nom, l: "%s dw %s" % (nom, ",".join(l))                   # noqa: E731
    c.fen += [dw("m_zones:", ZONES), "m_actions:"] + [dw("       ", l) for l in TABLE_ACTIONS]
    c.fen += [dw("m_formats:", ["m_v_" + CHANGER[f] for f in R.FORMATS]), dw("m_ecritures:", ["m_f_" + ECRIRE[f] for f in R.FORMATS])]
    c.fen += VARIABLES.split("\n")
    c.serrer(False)


def equ():
    return "".join("%-12s equ #%04X\n" % (n, a) for n, a in sorted(ADR.items(), key=lambda x: x[1]) if n[:4] != "TXT_")


def accorder(sym):
    """Le programme assemblé cherche bien les tables là où elles sont, dans cette langue."""
    faux = {n: (hex(sym[n]), hex(a)) for n, a in ADR.items() if n[:4] != "TXT_" and sym[n] != a}
    assert not faux, "src/moteur.asm n'est pas à jour (tools/gen_moteur.py) : %s" % faux


if __name__ == "__main__":
    for n, (a, d) in sorted(TABLES.items(), key=lambda x: x[1][0]):
        n_ = 16 * X.NB_LETTRES if d is None else len(d)
        print("#%04X-#%04X  %4d octets  %s" % (a, a + n_ - 1, n_, n))
