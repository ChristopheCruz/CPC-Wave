"""gen_accords.py : les sons à accords, trois notes à la fois avec les voies de la puce.

Un son dont la banque vaut 0 n'a ni table d'ondes ni filtre : chacune des trois voies
de la puce joue une note, un carré.  Le programme fait vivre ces notes : enveloppe,
vibrato, trémolo, un motif de quatre pas (l'arpège rapide des jeux d'autrefois), un
saut de hauteur au départ, du bruit à l'attaque.

Le noyau du moteur continue de tourner, mais il écrit dans le registre 15, qui n'est
relié à rien.  La liste chaînée devient un anneau de 256 cases : la case où en est le
noyau donne l'heure, à 64 µs près (128 si la dernière note riche était grave).

    événement   une touche enfoncée ou relâchée : elle choisit sa voix.  Tant que le
                Pro Micro en a d'autres, on les prend : les notes d'un accord partent
                ensemble
    réglage     toutes les 4 à 15 ms : enveloppes, hauteurs, puis la puce, où seuls
                les registres qui changent sont écrits
Au silence, rien ne se calcule.  Le reste (liaison, clavier, écran) est celui des
sons riches.

Une voix = 32 octets.  Les réglages du son occupent les places qui ne servent pas
ici : voir ALIAS dans tools/sons.py.

    python tools/gen_accords.py        les tables en mémoire
"""
import numpy as np

import courbes as K
import reglages as R

VOIX = 0x3F00                                 # trois voix de 32 octets
TRAIT = 0x3F80                                # une voix à dessiner : 24 colonnes
CHAMPS = """note et phl phh vit max att force age mol moh sal sah brl brh base piano hal hah pel peh vol veut rang ton souffle""".split()
V = {"v_" + c: i for i, c in enumerate(CHAMPS)}
PERIODES, MOTIFS, DUREES = 0xAF00, 0xB080, 0xB0A0
GRAVE = 24                                    # la note la plus grave de la puce, ici ; huit octaves
SEUIL = 32                                    # entre deux réglages, au moins : 4 ms (en pas de 128 µs)
FILE = 6                                      # touches prises d'affilée, au plus
LIGNE = 256 - 37                              # pour la répétition des touches : une ligne dure 12 ms (gen_fenetre.py, REPETE)

VARIABLES = """
; --- les accords (tools/gen_accords.py) -------------------------------------------------
poly:     db 0                  ; #FF : la puce joue ses trois voies
carte:    db 0                  ; la version du Pro Micro
ev_midi:  dw 0                  ; une touche du clavier MIDI : note, puis 32 + force, ou 64 : relâchée
ev_dit:   dw #FFFF              ; le dernier message reçu
po_lu:    db 0                  ; il vient d'en arriver un,
po_file:  db 0                  ;   et tant d'affilée
po_ev:    db 0                  ; 1 : une voix a changé de note
po_t:     db 0                  ; l'heure du dernier réglage
po_logt:  db 0                  ; le temps passé depuis
po_h:     db 0                  ; vibrato et molette : en seizièmes de demi-ton
po_base:  db 0                  ; volume et trémolo
po_mix:   db 0                  ; registre 7 : voulu,
po_r7:    db 0                  ;   envoyé
po_r6:    db 0
vo_n:     db 0                  ; l'écran : quel morceau de quelle voix,
vo_m:     db 0                  ;   quelle voix s'ajoute au mélange
"""


def periodes():
    """Une octave à partir de GRAVE, par seizièmes de demi-ton : la période de la puce, x 16."""
    return b"".join(int(round(16 * 62500 / K.freq(GRAVE + i / 16))).to_bytes(2, "little") for i in range(192))


def durees():
    """Temps passé (en pas de 256 µs) -> échelle des vitesses, comme logT dans tools/courbes.py."""
    return bytes(max(0, int(round(8 * np.log2((i + .5) * .256 / K.T0)))) for i in range(96))


def zones():
    """{adresse : octets}"""
    return {PERIODES: periodes(), MOTIFS: bytes(x & 255 for m in R.MOTIFS for x in m), DUREES: durees()}


SUIVANTE = """
          ld a,ixl : add a,32 : ld ixl,a : cp 96
        .jusqua z
"""
AVANCE = "ld l,a : ld h,#%(X)02X : ld e,(hl) : inc h : ld d,(hl)"          # A = vitesse + échelle -> DE = l'avance


def moitie(n):
    return " : ".join(["srl h : rr l"] * n)


# --- une touche : E = la note, D = 32 + sa force, 64 : relâchée, 65 : tout relâcher -----------------------
EVENEMENT = """
        ld a,1 : ld (po_ev),a : ld ix,#%(VOIX)04X : bit 5,d
        .si z
          ld a,d : and 1 : dec a : ld l,a
          .boucle 3
            ld a,(ix+%(v_note)d) : xor e : and l : ld b,a : ld a,(ix+%(v_et)d) : dec a : and 254 : or b
            .si z                       ; cette voix tenait cette note
              ld (ix+%(v_et)d),3 : ld (ix+%(v_max)d),64 : ld (ix+%(v_phl)d),0
              ld a,(ix+%(v_att)d) : ld b,63
              .min b
              add a,a : add a,a : ld (ix+%(v_phh)d),a
""" + "%(RELACHE)s" + """
              ld (ix+%(v_vit)d),a
            .fin
""" + SUIVANTE + """
        .sinon
          ld c,0 : ld hl,0
          .boucle 3                     ; la meilleure voix : la même note, puis une libre, une qui s'éteint, la plus ancienne
            ld a,(ix+%(v_age)d) : cp 63
            .court c
              inc a
            .fin
            ld (ix+%(v_age)d),a : ld b,a : ld a,(ix+%(v_et)d) : or h : ld h,a : ld a,(ix+%(v_et)d) : or a
            .court z
              set 7,b
            .fin
            cp 3
            .court z
              set 6,b
            .fin
            ld a,(ix+%(v_note)d) : cp e
            .court z
              ld b,255
            .fin
            ld a,b : cp c
            .court nc
              ld c,a : ld a,ixl : ld l,a
            .fin
""" + SUIVANTE + """
          ld a,l : ld ixl,a : ld a,h : or a
          .court z                      ; plus rien ne sonnait : le fondu du LFO recommence
            ld (f_ph),a : ld (f_ph+1),a
          .fin
          ld a,(s_lforet) : or a
          .court nz
            xor a : ld (l_ph),a : ld (l_ph+1),a
          .fin
          ld (ix+%(v_note)d),e : ld (ix+%(v_et)d),1 : ld (ix+%(v_max)d),64
          ld l,(ix+%(v_att)d) : ld h,#%(DIVERS)02X : ld a,(hl) : ld (ix+%(v_phh)d),a      ; l'attaque reprend où en est le volume
          xor a : ld (ix+%(v_phl)d),a : ld (ix+%(v_age)d),a : ld (ix+%(v_mol)d),a : ld (ix+%(v_moh)d),a
          ld (ix+%(v_sal)d),a : ld (ix+%(v_sah)d),a : ld (ix+%(v_brl)d),a : ld (ix+%(v_brh)d),a
          ld h,#%(REPLI)02X : ld l,e : ld a,(hl) : cp 36
          .court c
            add a,12
          .fin
          ld (ix+%(v_piano)d),a : ld a,(s_transp) : add a,e : ld l,a : ld a,(hl) : ld (ix+%(v_base)d),a
""" + "%(ATTAQUE_)s" + """
          ld (ix+%(v_vit)d),a
          ld a,d : and 31 : ld b,a : ld a,31 : sub b : ld d,a : ld a,(s_vamp) : ld e,a
""" + "%(FOIS)s" + """
          ld hl,s_vol : add a,(hl) : ld (ix+%(v_force)d),a
        .fin
"""

# --- le premier passage après un son riche ------------------------------------------------------------------
ENTRER = """
        ld a,(poly) : or a
        .si z
          ld (e1_et),a : ld (etape),a : ld (porte),a : ld (neuve),a : ld (premiere),a : ld (touche),a : ld (muet),a : ld (po_lu),a : ld (ev_midi+1),a
          dec a : ld (poly),a : ld (po_r6),a : ld (po_r7),a : ld (po_ev),a : ld a,%(LIGNE)d : ld (m_fe+1),a
          ld a,15 : ld (m_ayr+1),a : ld (m_tor+1),a             ; le noyau écrit dans un registre sans effet
          ld a,#E6 : ld (m_fr1+1),a : ld (m_fr2+1),a            ; un coup de plus par échange : « j'écoute chaque touche »
          ld d,0 : ld c,8
          .appel m_ay
          inc c
          .appel m_ay
          inc c
          .appel m_ay
          ld a,128 : ld (#%(LIEN)02X7F),a : xor a : ld (#%(LIEN)02XFF),a      ; l'anneau
          ld ix,#%(VOIX)04X : ld de,#0801 : ld c,0
          .boucle 3
            ld (ix+%(v_rang)d),c : ld (ix+%(v_ton)d),e : ld (ix+%(v_souffle)d),d
            ld a,#FF : ld (ix+%(v_note)d),a : ld (ix+%(v_hah)d),a : ld (ix+%(v_pel)d),a : ld (ix+%(v_peh)d),a : ld (ix+%(v_vol)d),a
            inc a : ld (ix+%(v_et)d),a : ld (ix+%(v_age)d),a : ld (ix+%(v_force)d),a : ld (ix+%(v_att)d),64
            inc c : sla e : sla d
""" + SUIVANTE + """
          .place 3
          exx : ld a,l : exx : ld (po_t),a
          .etiquette m_passage
        .fin
"""

EVENEMENTS = """
        ld a,(ev_tout) : or a
        .si nz
          xor a : ld (ev_tout),a : ld d,65
          .appel m_touche
        .fin
        ld de,(ev_touche) : ld a,d : or a
        .si nz                          ; le clavier du CPC
          xor a : ld (ev_touche+1),a
          .appel m_touche
        .fin
        ld de,(ev_midi) : ld a,d : or a
        .si nz                          ; le clavier MIDI
          xor a : ld (ev_midi+1),a
          .appel m_touche
        .fin
        ld a,(po_lu) : or a
        .si nz                          ; peut-être une autre note du même accord ?
          xor a : ld (po_lu),a : ld hl,po_file : inc (hl) : ld a,(hl) : cp %(FILE)d
          .si c
            .saut m_echange
          .fin
        .fin
"""

HORLOGE = """
        xor a : ld (po_file),a : ld a,(po_ev) : or a
        .si z
          ld a,(muet) : or a
          .saut_si nz m_ecran           ; tout est éteint
        .fin
        .place 3
        exx : ld a,l : exx : ld b,a : ld hl,po_t : sub (hl) : ld c,a : ld a,(m_impair) : cp #7E : ld a,c
        .court nz                       ; (la dernière note riche était grave : l'anneau tourne deux fois moins vite)
          srl a
        .fin
        ld c,a : ld a,(po_ev) : or a : ld a,c
        .court nz                       ; une touche vient de bouger : tout de suite
          or %(SEUIL)d
        .fin
        cp %(SEUIL)d
        .si c                           ; trop tôt : la liaison en attendant
          .saut m_echange
        .fin
        ld a,b : ld (po_t),a : ld a,c : srl a : ld b,95
        .min b
        add a,#%(DUREES_L)02X : ld l,a : ld h,#%(DUREES_H)02X : ld a,(hl) : ld (po_logt),a : ld c,a : xor a : ld (po_ev),a
        ld a,(veille) : cp 11           ; (comme pour les sons riches)
        .court nc
          sub 8
        .fin
        ld (veille),a
        .etiquette m_passe
        .appel m_lfos
"""

COMMUN = "%(VIBRATO)s" + """
        sra a : sra a : sra a : ld b,a : ld a,(ctl) : sub 128 : sra a : sra a : add a,b : ld (po_h),a
""" + "%(TREMOLO)s" + """
        sra a : ld b,a : ld a,e : sub b : ld hl,att_vol : add a,(hl) : ld (po_base),a
        ld a,#38 : ld (po_mix),a : ld ix,#%(VOIX)04X
"""

# --- une voix -----------------------------------------------------------------------------------------------
UNE_VOIX = """
          ld a,(ix+%(v_et)d) : or a
          .si nz
            cp 2
            .court z                    ; (l'éditeur a pu les changer)
              ld a,(s_dec) : ld (ix+%(v_vit)d),a : ld a,(s_sus) : ld (ix+%(v_max)d),a
            .fin
            ld a,(po_logt) : ld c,a : ld a,(ix+%(v_vit)d) : add a,c : """ + AVANCE + """
            ld l,(ix+%(v_phl)d) : ld h,(ix+%(v_phh)d) : add hl,de : sbc a,a : ld b,a : or a
            .court nz
              ld hl,#FFFF
            .fin
            ld a,(ix+%(v_max)d) : cp 63 : ccf : sbc a,a : and b
            .si nz                      ; fin d'un segment qui en a un autre après lui
              ld a,(ix+%(v_et)d) : dec a : ld b,0
              .court z                  ; attaque -> déclin ; sinon, silence
                ld b,2 : ld hl,0
              .fin
              ld (ix+%(v_et)d),b
            .fin
            ld (ix+%(v_phl)d),l : ld (ix+%(v_phh)d),h : ld l,h : ld h,#%(DECLIN)02X : ld a,(ix+%(v_et)d) : dec a
            .court z
              ld h,#%(ATTAQUE)02X
            .fin
            ld b,(hl) : ld a,(ix+%(v_max)d)
            .min b
            ld (ix+%(v_att)d),a
            ld a,(s_abase) : or a : ld a,(ix+%(v_base)d)
            .si nz                      ; le motif : quatre pas par tour
              ld a,(s_amax) : add a,c : """ + AVANCE + """
              ld l,(ix+%(v_mol)d) : ld h,(ix+%(v_moh)d) : add hl,de : ld (ix+%(v_mol)d),l : ld (ix+%(v_moh)d),h
              ld a,h : rlca : rlca : and 3 : ld l,a : ld a,(s_abase) : add a,a : add a,a : add a,l
              add a,#%(MOTIFS_L)02X : ld l,a : ld h,#%(MOTIFS_H)02X : ld a,(hl) : add a,(ix+%(v_base)d)
            .fin
            ld l,a : ld h,0 : add hl,hl : add hl,hl : add hl,hl : add hl,hl
            ld a,(s_bbase) : or a
            .si nz                      ; le saut du départ
              push hl : ld a,(s_bmax) : add a,c : """ + AVANCE + """
              ld l,(ix+%(v_sal)d) : ld h,(ix+%(v_sah)d) : add hl,de
              .court c
                ld hl,#FFFF
              .fin
              ld (ix+%(v_sal)d),l : ld (ix+%(v_sah)d),h : ld l,h : ld h,#%(EXPO)02X : ld d,(hl) : ld a,(s_bbase) : ld e,a
""" + "%(FOIS)s" + """
              ld l,a : add a,a : sbc a,a : ld h,a : add hl,hl : add hl,hl : add hl,hl : pop de : add hl,de
            .fin
            ld a,(s_phase) : bit 0,(ix+%(v_rang)d)                  ; désaccord : plus bas, juste, plus haut
            .court nz
              xor a
            .fin
            bit 1,(ix+%(v_rang)d)
            .court z
              neg
            .fin
            ld e,a : ld a,(po_h) : add a,e : ld e,a : add a,a : sbc a,a : ld d,a : add hl,de
            ld a,l : xor (ix+%(v_hal)d) : ld b,a : ld a,h : xor (ix+%(v_hah)d) : or b
            .si nz                      ; une autre hauteur : la période de la puce
              ld (ix+%(v_hal)d),l : ld (ix+%(v_hah)d),h
              ld de,-16*%(GRAVE)d : add hl,de : bit 7,h                ; HL : seizièmes de demi-ton, sur huit octaves
              .court nz
                ld hl,0
              .fin
              ld a,h : cp 6
              .court nc
                ld hl,1535
              .fin
              ld b,0 : ld a,h : cp 3
              .court nc
                sub 3 : ld h,a : set 2,b
              .fin
              ld de,-384 : add hl,de
              .court c
                set 1,b
              .sinon
                or a : sbc hl,de
              .fin
              ld de,-192 : add hl,de
              .court c
                set 0,b
              .sinon
                or a : sbc hl,de
              .fin
              add hl,hl : ld de,#%(PERIODES)04X : add hl,de : ld e,(hl) : inc hl : ld d,(hl) : ex de,hl
              bit 2,b
              .court nz
                """ + moitie(4) + """
              .fin
              bit 1,b
              .court nz
                """ + moitie(2) + """
              .fin
              bit 0,b
              .court nz
                """ + moitie(1) + """
              .fin
              ld de,8 : add hl,de : """ + moitie(4) + """
              ld a,l : cp (ix+%(v_pel)d)
              .si nz
                ld (ix+%(v_pel)d),a : ld d,a : ld a,(ix+%(v_rang)d) : add a,a : ld c,a
                .appel m_ay
              .fin
              ld a,h : cp (ix+%(v_peh)d)
              .si nz
                ld (ix+%(v_peh)d),a : ld d,a : ld a,(ix+%(v_rang)d) : add a,a : inc a : ld c,a
                .appel m_ay
              .fin
            .fin
            ld a,(s_bruit) : or a
            .si nz                      ; du bruit pendant l'attaque
              ld a,(po_logt) : ld c,a : ld a,(s_brd) : add a,c : """ + AVANCE + """
              ld l,(ix+%(v_brl)d) : ld h,(ix+%(v_brh)d) : add hl,de
              .court c
                ld hl,#FFFF
              .fin
              ld (ix+%(v_brl)d),l : ld (ix+%(v_brh)d),h : ld a,h : and l : inc a
              .si nz
                ld a,(ix+%(v_souffle)d) : cpl : ld hl,po_mix : and (hl) : ld b,a : or (ix+%(v_ton)d) : ld (hl),a
                ld a,(s_bruit) : dec a
                .court z                ; avec la note, ou seul
                  ld (hl),b
                .fin
              .fin
            .fin
          .fin
          ld a,(ix+%(v_et)d) : or a : ld a,(ix+%(v_att)d)
          .court z
            ld a,64
          .fin
          ld (ix+%(v_att)d),a : add a,(ix+%(v_force)d) : ld hl,po_base : add a,(hl) : ld b,63
          .min b
          srl a : srl a : neg : add a,15 : ld (ix+%(v_veut)d),a
"""

PUCE = """
        ld a,(s_brp) : ld hl,po_r6 : cp (hl)
        .si nz
          ld (hl),a : ld d,a : ld c,6
          .appel m_ay
        .fin
        ld a,(po_mix) : ld hl,po_r7 : cp (hl)
        .si nz
          ld (hl),a : ld d,a : ld c,7
          .appel m_ay
        .fin
        ld ix,#%(VOIX)04X
        .boucle 3
          ld a,(ix+%(v_veut)d) : cp (ix+%(v_vol)d)
          .si nz
            ld (ix+%(v_vol)d),a : ld d,a : ld a,(ix+%(v_rang)d) : add a,8 : ld c,a
            .appel m_ay
          .fin
""" + SUIVANTE

# Pour l'écran : les trois niveaux (à la place du volume, de l'enveloppe 2 et du LFO), les touches du piano
MONTRER = """
        .etiquette m_montre
        ld a,(%(V1)d+%(v_att)d) : ld (e1_att),a : ld b,63
        ld a,(%(V2)d+%(v_att)d)
        .min b
        ld c,a : ld a,b : sub c : ld (e2),a
        ld a,(%(V3)d+%(v_att)d)
        .min b
        add a,a : ld c,a : ld a,b : sub c : ld (lfo),a
        ld a,(%(V1)d+%(v_et)d) : dec a : cp 2 : sbc a,a : ld hl,%(V1)d+%(v_piano)d : and (hl) : ld (cible_n),a : ld b,a
        ld a,(%(V2)d+%(v_et)d) : dec a : cp 2 : sbc a,a : ld hl,%(V2)d+%(v_piano)d : and (hl) : cp b
        .court z                        ; (deux touches ramenées à la même place : une seule fois)
          xor a
        .fin
        ld (cible_n+1),a : ld c,a
        ld a,(%(V3)d+%(v_et)d) : dec a : cp 2 : sbc a,a : ld hl,%(V3)d+%(v_piano)d : and (hl) : cp b
        .court z
          xor a
        .fin
        cp c
        .court z
          xor a
        .fin
        ld (cible_n+2),a
        ld a,(%(V1)d+%(v_et)d) : ld hl,%(V2)d+%(v_et)d : or (hl) : ld hl,%(V3)d+%(v_et)d : or (hl) : cp 1 : sbc a,a : and 1 : ld (muet),a
        .saut m_ecran
"""

# --- retour à un son riche : la puce comme avant, et une onde muette qui tourne --------------------------------
SORTIR = """
        ld a,(poly) : or a
        .si nz
          xor a : ld (poly),a : ld (porte),a : ld (neuve),a : ld (cible_n),a : ld (cible_n+1),a : ld (cible_n+2),a
          inc a : ld (muet),a : ld a,#FF : ld (coup),a : ld d,0 : ld c,8      ; (la prochaine note sera neuve)
          .appel m_ay
          inc c
          .appel m_ay
          inc c
          .appel m_ay
          ld hl,#%(ONDE)02X00 : ld a,#F0
          .boucle 16
""" + "            ld (hl),a : inc l\n" * 16 + """
            inc l : dec l
          .jusqua z
          ld a,128 : ld (#%(LIEN)02XFF),a : xor a : ld (#%(LIEN)02X7F),a
          .place 3
          exx : ld a,l : exx : or 127 : ld (m_fin),a : and 128 : ld (m_debj),a : ld (m_deb),a
          ld hl,#FFFF : ld (e_ay),hl : ld (e_ay+2),hl
          ld a,#F6 : ld (m_fr1+1),a : ld (m_fr2+1),a
          ld a,9 : ld (m_ayr+1),a : ld (m_tor+1),a : ld c,7 : ld d,#1E
          .appel m_ay
        .fin
"""


# --- l'écran : chaque voix dans un cadre, un carré dont la hauteur suit le volume ; leur mélange dans « Sortie » --------
CARRE = "ld a,d : add a,e : ld d,a : rla : sbc a,a : and c : add a,%s : ld (hl),a : inc l\n"

# A = deux fois le numéro d'une voix -> E = l'avance de l'onde par colonne (de 1 à 9 cycles par cadre), C = sa demi-hauteur, de 0 à 6
ONDE_V = """
        add a,a : add a,a : add a,a : add a,a : add a,%(v_hal)d : ld l,a : ld h,#%(VOIX_H)02X : ld e,(hl) : inc l : ld d,(hl)
        ld a,l : add a,%(v_veut)d-%(v_hah)d : ld l,a : ld c,(hl)
        ld h,d : ld l,e : add hl,hl : add hl,hl : add hl,de : add hl,hl : add hl,hl : ld a,h : sub 34
        .court c
          xor a
        .fin
        ld b,5
        .max b
        ld e,a : ld a,c : inc a : ld b,a : add a,a : add a,b : srl a : srl a : srl a : ld c,a : ld d,0
"""

UNE_ONDE = """
        ld hl,vo_n : ld a,(hl) : inc a : cp 6
        .court nc
          xor a
        .fin
        ld (hl),a : bit 0,a
        .si z                           ; première moitié : on calcule les 24 colonnes
          and 6
          .appel m_onde_v
          ld a,22 : sub c : ld b,a : sla c : ld hl,#%(TRAIT)04X
          .boucle 6
""" + CARRE % "b" * 4 + """
            ld a,l : cp #%(TRAIT_F)02X
          .jusqua z
        .fin
        ld a,(vo_n) : ld b,a : and 6 : add a,a : add a,vo_cadres&255 : ld l,a : ld h,vo_cadres>>8
        ld e,(hl) : inc l : ld d,(hl) : inc l : ld a,(hl) : inc l : ld h,(hl) : ld l,a
        ld a,b : rrca : sbc a,a : and 12 : ld c,a : ld b,0 : add hl,bc : add hl,bc : ex de,hl : add hl,bc
        add a,#%(TRAIT_D)02X : ld b,h : ld c,l : ex de,hl : ld e,a : ld d,#%(VOIX_H)02X : ld ix,#%(T_DIV)02X01
"""

MELANGE = """
        ld hl,vo_m : ld a,(hl) : inc a : cp 3
        .court nc
          xor a
        .fin
        ld (hl),a : or a
        .si z                           ; la première voix : on repart de zéro
          ld hl,#%(PHOTO)04X : ld a,#E0
          .boucle 6
""" + "            ld (hl),a : inc l\n" * 8 + """
            bit 6,l
          .jusqua nz
        .fin
        ld a,(vo_m) : add a,a
        .appel m_onde_v
        ld a,c : ld b,5
        .min b
        ld c,a : ld hl,#%(PHOTO)04X
        .boucle 12
""" + CARRE % "(hl)" * 4 + """
          ld a,l : cp #%(PHOTO_F)02X
        .jusqua z
        .saut m_echange
"""
ORDRE = ["m_j_voix"] * 6 + ["m_j_melange"] * 3 + ["m_j_s%d" % k for k in range(4)]


def dessins(c, E, q):
    """Pose les deux tâches ci-dessus dans la partie des courbes (c : gen_moteur.Moteur, E : gen_ecran) ; q : leur phase d'entrée."""
    photo = E.PHOTO & 255
    v = dict(V, VOIX_H=VOIX >> 8, TRAIT=TRAIT, TRAIT_D=TRAIT & 255, TRAIT_F=(TRAIT & 255) + 24, T_DIV=E.T_DIV, PHOTO=E.PHOTO, PHOTO_F=photo + 48)
    assert photo & 0x7F == 0x10 and photo + 48 & 64 and not photo + 47 & 64
    c.l = c.courbes
    c.serrer(True)
    c.sous("m_onde_v", 36, ONDE_V % v)
    c.entree("m_j_voix", q)
    c.controle(UNE_ONDE % v)
    c.serrer(False)                           # (la pile va servir à parcourir les tirets)
    c.controle("ld sp,hl\n.saut m_trace")
    c.serrer(True)
    c.entree("m_j_melange", q)
    c.controle(MELANGE % v)
    c.serrer(False)
    cadres = [x for b, o in ((E.BASE_A, E.OLD_A), (E.BASE_B, E.OLD_B), (E.BASE_F, E.OLD_F)) for x in (b, o)]
    c.l += ["        if ($ & #FF) > 216", "        ds 256-($ & #FF)", "        endif",
            "vo_cadres: dw " + ",".join("#%04X" % x for x in cadres), "vo_taches: dw " + ",".join(ORDRE), "vo_fin:"]


def valeurs(G):
    """Les nombres des textes ci-dessus (G : gen_moteur)."""
    v = dict(V, VOIX=VOIX, V1=VOIX, V2=VOIX + 32, V3=VOIX + 64, LIEN=G.LIEN, ONDE=G.ONDE, X=G.X, DIVERS=G.DIVERS, REPLI=G.REPLI, DECLIN=G.DECLIN,
             ATTAQUE=G.ATTAQUE, EXPO=G.EXPO, SEUIL=SEUIL, FILE=FILE, LIGNE=LIGNE, GRAVE=GRAVE, PERIODES=PERIODES, MOTIFS_L=MOTIFS & 255, MOTIFS_H=MOTIFS >> 8,
             DUREES_L=DUREES & 255, DUREES_H=DUREES >> 8, FOIS=G.FOIS, RELACHE=G.duree_reglee("s_rel", 7), ATTAQUE_=G.duree_reglee("s_att", 6),
             VIBRATO=G.fois("lfo", "vibp"), TREMOLO=G.fois("lfo", "s_trem"))
    return v


def accords(c, G):
    """Pose les accords dans la partie basse (c : gen_moteur.Moteur).  On y vient par m_poly, on en sort par m_ecran."""
    v = valeurs(G)
    c.l = c.bas
    c.serrer(True)
    c.sous("m_touche", 40, EVENEMENT % v)
    c.entree("m_poly", c.points["m_poly"][0])
    for texte in ENTRER, EVENEMENTS, HORLOGE, COMMUN + ".boucle 3\n" + UNE_VOIX + SUIVANTE, PUCE, MONTRER:
        c.controle(texte % v)
    c.serrer(False)


if __name__ == "__main__":
    for a, d in sorted(zones().items()):
        print("#%04X-#%04X  %4d octets" % (a, a + len(d) - 1, len(d)))
