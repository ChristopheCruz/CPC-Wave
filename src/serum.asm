; ============================================================================
; CPC-SERUM - la disquette d'essai : six sons à écouter sur un vrai CPC 6128
;
; Le son « Aujourd'hui » sort des oscillateurs de la puce, comme dans MIDITEST.
; Les cinq autres sortent du moteur à tables d'ondes (src/moteur.asm), le but du
; projet : 15 625 points par seconde calculés par le Z80.
; Rien à brancher : les notes, les enveloppes et le LFO sont dans la partition.
;
; Lancement sur le CPC :  RUN"SERUM
;
; Mémoire :
;   #0100-#0FFF  le moteur (src/bas.asm), recopié ici au démarrage
;   #1000-#35FF  la partition du son en cours : 256 lignes de 38 octets
;   #3600-#7FFF  ce programme et ses données ; pendant que le moteur joue, la
;                fenêtre #4000-#7FFF montre les ondes ou les tables du filtre
;   #8000-#96FF  les tables du moteur (voir tools/gen_moteur.py)
;   #9700-#97FF  tampon de décompression
;   #A400-#ADFF  la police, prête à afficher
;   #C000-#FFFF  l'écran ; la pile descend de #C000
;   banques 4 et 6 : les ondes (lues par le chargeur) ; 5 : tables du filtre
; ============================================================================

PROG     equ #3600
BAS      equ #0100
TAMPON   equ #9700
POLICE_X equ #A400
PILE     equ #C000

; les actions des touches (après les six sons, 0 à 5)
A_STOP   equ 6
A_STROBE equ 7
A_QUITTE equ 8

        org PROG
debut:
start:  di
        ld sp,PILE
        ld bc,#FA7E             ; moteur du lecteur de disquette arrêté
        xor a                   ; (le firmware ne le fera plus)
        out (c),a
        ld bc,#7FC0             ; mémoire normale
        out (c),c
        ld bc,#7F8C             ; ROM coupées ; mode 0, l'image reste affichée
        out (c),c
        ld hl,bas_image
        ld de,BAS
        ld bc,bas_fin-BAS
        ldir
        ld hl,m_puce            ; la puce muette
        call puce_liste
        call police_init
        call calcule_tables
        call prepare
        call page_ecran
        call dessin_repos

; --- attendre une touche ------------------------------------------------------------
attend: call lit_clavier
        call cherche_touche
        jr nc,attend
agir:   cp A_STOP               ; A = action
        jr c,joue_son
        jr z,arret
        cp A_STROBE
        jr z,strobe
        rst 0                   ; ESC : redémarrage du CPC

arret:  ld a,#FF
        ld (son),a
        call montre_son
        call barre_vide
        call dessin_repos
        call attend_lache
        jr attend

strobe:                         ; les impulsions sur le port imprimante : le noyau
        ld a,(m_strobe+1)       ;   écrit à l'adresse #E6xx au lieu de #F6xx
        xor #10
        ld (m_strobe+1),a
        call montre_strobe
        ld a,(son)
        inc a
        jr nz,rejoue
        call attend_lache
        jr attend

joue_son:
        ld (son),a
        call montre_son
        call deplie
rejoue: call attend_lache       ; (le moteur s'arrête sur une touche enfoncée)
        call barre_vide
        ld hl,m_niveaux
        call dessin_table
        ld a,(son)
        or a
        jr nz,rj_moteur
        ld ix,PARTITION
        call joue_puce
        jr rj_touche
rj_moteur:
        call prepare
        ld hl,PARTITION
        call moteur
rj_touche:                      ; la touche qui a arrêté le son ; si elle n'a pas
        ld d,200                ;   de rôle ici, le même son repart
rj_1:   push de
        call lit_clavier
        call cherche_touche
        pop de
        jr c,agir
        dec d
        jr nz,rj_1
        jr rejoue

; --- le clavier -----------------------------------------------------------------------
lit_clavier:                    ; lignes 5 à 8 ; A = #FF si rien n'est enfoncé
        ld bc,#F40E             ; registre 14 de la puce
        out (c),c
        ld bc,#F6C0
        out (c),c
        out (c),0
        ld bc,#F792             ; port A en entrée
        out (c),c
        ld hl,touches
        ld de,#45FF
lc_1:   ld b,#F6
        out (c),d
        ld b,#F4
        in a,(c)
        ld (hl),a
        inc hl
        and e
        ld e,a
        inc d
        ld a,d
        cp #49
        jr nz,lc_1
        ld bc,#F782             ; port A en sortie
        out (c),c
        ld bc,#F600
        out (c),c
        ld a,e
        ret

cherche_touche:                 ; retenue : A = action d'une touche enfoncée
        ld hl,roles
        ld bc,9*256
ch_1:   ld e,(hl)               ; adresse dans touches
        inc hl
        ld d,touches/256
        ld a,(de)
        and (hl)
        inc hl
        jr z,ch_oui
        inc c
        djnz ch_1
        or a
        ret
ch_oui: ld a,c
        scf
        ret
roles:                          ; (ligne - 5), bit ; dans l'ordre des actions
        db touches+3&255,1 : db touches+3&255,2 : db touches+2&255,2    ; 1 2 3
        db touches+2&255,1 : db touches+1&255,2 : db touches+1&255,1    ; 4 5 6
        db touches+0&255,#80 : db touches+2&255,#10 : db touches+3&255,4 ; ESPACE S ESC

attend_lache:                   ; plus aucune touche pendant 10 ms
        ld e,10
al_1:   push de
        call lit_clavier
        pop de
        inc a
        jr nz,attend_lache
        ld b,0
al_2:   djnz al_2
        dec e
        jr nz,al_1
        ret

; --- les tables ---------------------------------------------------------------------------
calcule_tables:
        ld hl,filtre_t
        ld a,#40                ; 32 tables f : #4000 à #7FFF de la banque 5
ct_1:   call ct_lit
        push hl
        push af
        ld h,a
        call serie_banque
        pop af
        pop hl
        add a,2
        cp #80
        jr nz,ct_1
ct_2:   call ct_lit             ; 16 tables q, à partir de M_Q (#80)
        push hl
        push af
        ld h,TAMPON/256-2       ; en deux pages, puis bornées à -128..127
        call serie
        pop af
        push af
        ld d,a
        ld e,0
        ld h,TAMPON/256-1
        ld l,e
ct_3:   ld a,(hl)               ; poids fort : 0 ou #FF si la valeur tient
        dec h
        ld b,(hl)               ; poids faible
        inc h
        ld c,a
        rla
        ld a,#7F
        adc a,0                 ; A = #7F si positif, #80 si négatif
        bit 7,b
        jr nz,ct_n
        inc c                   ; bit 7 = 0 : bon si le poids fort est 0
        dec c
        jr z,ct_bon
        jr ct_met
ct_n:   inc c                   ; bit 7 = 1 : bon si c'est #FF
        jr nz,ct_met
ct_bon: ld a,b
ct_met: ld (de),a
        inc e
        inc l
        jr nz,ct_3
        pop af
        pop hl
        inc a
        cp M_Q+16
        ret z
        jr ct_2
ct_lit: push af                 ; HL = départ, pas (32 bits chacun)
        ld de,se_depart
        ld bc,8
        ldir
        ld a,(se_pas+2)
        ld (se_lo+1),a
        ld a,(se_pas+3)
        ld (se_hi+1),a
        pop af
        ret

prepare:                        ; avant de jouer : la liste chaînée, l'onde muette
        ld hl,M_LIEN*256
pp_1:   ld a,l
        inc a
        ld (hl),a
        inc h
        ld (hl),0
        dec h
        inc l
        jr nz,pp_1
        ret

; --- la partition du son ----------------------------------------------------------------------
deplie: ld a,(son)
        ld e,a
        add a,a
        add a,e
        ld e,a
        ld d,0
        ld hl,sons
        add hl,de
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,(hl)
        ld (m_bk+1),a           ; la banque des ondes
        ex de,hl                ; HL = données compressées
        ld de,M_FORME*256
        call delz
        ld de,M_SORTIE*256
        call delz
        ld de,M_SORTIE*256+256
        call delz
        xor a
dp_1:   push af                 ; les colonnes : A = 0 à 32
        ld de,TAMPON
        call delz
        pop af
        push af
        push hl
        ld l,a
        ld h,PARTITION/256
        ld de,TAMPON
        ld bc,LIGNE_T
dp_2:   ld a,(de)
        ld (hl),a
        add hl,bc
        inc e
        jr nz,dp_2
        pop hl
        pop af
        inc a
        cp COLONNES
        jr nz,dp_1
        ld hl,PARTITION+COLONNES
        ld c,0                  ; C = la ligne, 0 à 255
dp_3:   ld a,c                  ; la barre : 4 lignes font avancer d'un octet,
        srl a                   ;   une ligne de points après l'autre
        srl a
        ld de,BARRE
        add a,e
        ld e,a
        adc a,d
        sub e
        ld d,a
        ld a,c
        and 3
        add a,a
        add a,a
        add a,a
        add a,d
        ld (hl),e
        inc hl
        ld (hl),a
        inc hl
        ld (hl),#FF             ; cyan -> jaune, puis l'inverse au tour suivant
        inc hl
        ld d,h
        ld e,l
        inc de
        inc de
        ld (hl),e               ; la ligne suivante est juste après
        inc hl
        ld (hl),d
        inc hl
        ld de,COLONNES
        add hl,de
        inc c
        jr nz,dp_3
        ld hl,PARTITION         ; la dernière ramène à la première
        ld (PARTITION+LIGNES*LIGNE_T-2),hl
        ret

delz:                           ; HL -> DE, jusqu'à la fin de la page (tools/lz.py)
        ld a,(hl)
        inc hl
        bit 7,a
        jr nz,dz_copie
        inc a                   ; octets bruts
        ld c,a
        ld b,0
        ldir
        jr dz_suite
dz_copie:
        sub 125                 ; A = longueur (3 à 130)
        ld c,a
        ld b,0
        ld a,(hl)
        inc hl
        push hl
        ld h,(hl)
        ld l,a
        ld a,e                  ; HL = DE - distance
        sub l
        ld l,a
        ld a,d
        sbc a,h
        ld h,a
        ldir
        pop hl
        inc hl
dz_suite:
        ld a,e
        or a
        jr nz,delz
        ret

; --- la puce seule ------------------------------------------------------------------------------
; IX = partition : 10 écritures par ligne, à la même cadence que le moteur.
; Le carré à l'écran suit le volume.
joue_puce:
        ld hl,m_puce
        call puce_liste
jp_1:   push ix
        pop hl
        inc hl
        inc hl
        ld a,10
jp_2:   ld d,(hl)
        inc hl
        ld e,(hl)
        inc hl
        call puce_ecrit
        dec a
        jr nz,jp_2
        ld a,(ix+7)             ; le volume de la voie : hauteur du carré
        ld hl,carre_n
        ld b,20
jp_3:   ld (hl),a
        inc hl
        djnz jp_3
        ld b,20
jp_4:   ld (hl),0
        inc hl
        djnz jp_4
        ld hl,carre_n
        call trace_onde
        ld l,(ix+33)            ; la barre
        ld h,(ix+34)
        ld a,(hl)
        xor (ix+35)
        ld (hl),a
        ld l,(ix+36)            ; la ligne suivante
        ld h,(ix+37)
        push hl
        pop ix
        ld bc,JP_ATTENTE        ; compléter à DUREE NOP
jp_5:   dec bc
        ld a,b
        or c
        jr nz,jp_5
        call lit_clavier
        inc a
        jr z,jp_1
        ld hl,m_muet
        jp puce_liste
JP_ATTENTE equ 3749

; --- le dessin de l'onde, hors du moteur ------------------------------------------------------------
dessin_repos:
        ld hl,m_reguliers
        call dessin_table
        ld hl,sinus_n
        jr trace_onde
dessin_table:                   ; HL = adresses des 16 niveaux ; zone effacée
        ld de,M_OSC*256
        ld bc,32
        ldir
        ld h,d
        ld l,e
        ld b,256-32
dt_1:   ld (hl),0               ; anciens tirets : niveau 0
        inc l
        djnz dt_1
        ld hl,ECRAN+14*80
        call efface_2
        ld hl,ECRAN+16*80
        jp efface_2
trace_onde:                     ; HL = 40 niveaux, 0 à 15
        ld bc,M_OSC*256+M_COL0
to_1:   ld a,(bc)               ; effacer l'ancien tiret
        ld e,0
        call to_tiret
        ld a,(hl)
        inc hl
        add a,a
        ld (bc),a
        ld e,#F0
        call to_tiret
        inc c
        jr nz,to_1
        ret
to_tiret:                       ; colonne C, A = niveau x 2, E = points
        push hl
        ld l,a
        ld h,b
        ld a,(hl)
        inc l
        ld h,(hl)
        add a,c
        ld l,a
        ld (hl),e
        set 3,h
        ld (hl),e
        ld a,l
        add a,40                ; la même, 40 octets à droite
        ld l,a
        ld (hl),e
        res 3,h
        ld (hl),e
        pop hl
        ret

; --- l'écran du programme ------------------------------------------------------------------------------
BARRE   equ ECRAN+19*80+8+#1000 ; rangée 19, de la 9e colonne d'octets, 3e ligne

page_ecran:
        call ecran_neuf
        ld hl,txt_page
        call prtxt
        ld hl,ECRAN+80+#1000    ; le filet jaune sous le nom
        ld a,#F0
        call trait
        ld hl,ECRAN+80+#1800
        ld a,#F0
        call trait
        ld l,5                  ; les tirets cyan : sous le titre...
        call tirets
        ld l,14                 ; ... et autour de l'onde
        call tirets
        ld l,19
        call tirets
        call montre_strobe
        call montre_son
        call barre_vide
        jp montre
tirets: ld h,1
        call placer
        ld a,CYAN
        call stylo
        ld b,40
        ld a,TIRET
        jp repete

barre_vide:                     ; la piste de la barre : 64 octets, 4 lignes
        ld hl,BARRE
        ld c,4
bv_1:   push hl
        ld b,64
bv_2:   ld (hl),#0F
        inc hl
        djnz bv_2
        pop hl
        ld de,#0800
        add hl,de
        dec c
        jr nz,bv_1
        ret

montre_strobe:
        ld hl,txt_oui
        ld a,(m_strobe+1)
        cp #E6
        jr z,ms_1
        ld hl,txt_non
ms_1:   jp prtxt

montre_son:                     ; la liste, le gros titre et les explications
        xor a
mn_1:   push af                 ; une ligne de la liste
        ld l,a
        add a,7
        ld h,2
        ld c,l
        ld l,a
        call placer
        ld a,(son)
        cp c
        ld a,PAVE_J             ; le son en cours : marine sur jaune
        ld e,a
        jr z,mn_2
        ld a,CYAN
        ld e,JAUNE
mn_2:   call stylo
        ld a,' '
        call putc
        ld a,c
        add a,'1'
        call putc
        ld a,' '
        call putc
        ld a,e
        call stylo
        ld a,c
        call texte_son
        ld b,13                 ; le nom, complété à 13 caractères
        call pr_large
        push hl
        ld a,BLANC
        call stylo
        pop hl
        ld a,' '
        call putc
        call prtxt              ; ce que c'est
        pop af
        inc a
        cp SONS_N
        jr nz,mn_1
        ld hl,ECRAN+2*80        ; effacer le titre et les explications
        call efface_2
        ld hl,ECRAN+21*80
        call efface_2
        ld a,(son)
        inc a
        ld hl,txt_choix
        jr z,mn_3
        dec a
        call texte_son
mn_3:   push hl
        ld hl,#0103
        call placer
        ld a,JAUNE
        call stylo
        pop hl
        push hl
        call gros
        pop hl
        ld b,2                  ; passer le nom et la courte description
mn_4:   ld a,(hl)
        inc hl
        or a
        jr nz,mn_4
        djnz mn_4
        jp prtxt                ; l'explication, avec ses positions

pr_large:                       ; HL = texte, sur B caractères ; HL après le 0
        ld a,(hl)
        inc hl
        or a
        jr z,pr_l2
        cp #C3
        jr z,pr_large
        call putc
        djnz pr_large
        inc hl                  ; (exactement B caractères : sauter le 0)
        ret
pr_l2:  ld a,' '
        jp repete

texte_son:                      ; A = son -> HL = son nom (garde BC, DE)
        push bc
        ld hl,txt_sons
        or a
        jr z,ts_fin
        ld b,a
        ld a,b                  ; trois textes par son
        add a,a
        add a,b
        ld b,a
ts_1:   ld a,(hl)
        inc hl
        or a
        jr nz,ts_1
        djnz ts_1
ts_fin: pop bc
        ret

efface_2:                       ; HL = début d'une rangée : deux rangées à 0
        ld c,16
ef_1:   push bc
        push hl
        xor a
        call trait
        pop hl
        call ligne_suiv
        pop bc
        dec c
        jr nz,ef_1
        ret

txt_page:
        db AT,1,1,JAUNE,"CPC-SERUM",AT,24,1,CYAN,"disquette d'essai"
        db AT,1,25,CYAN,"ESPACE",BLANC," stop",AT,15,25,CYAN,"S",BLANC," STROBE",AT,30,25,CYAN,"ESC",BLANC," quitter",0
txt_oui: db AT,24,25,JAUNE,"oui",0
txt_non: db AT,24,25,BLANC,"non",0

; nom (gros titre), courte description, explication sur deux lignes
txt_choix:
        db "Choisis un son",0
        db 0
        db AT,1,22,BLANC,"Touches 1 à 6.  Commence par 1 puis 2 :"
        db AT,1,23,BLANC,"c'est la même mélodie.",0
txt_sons:
        db "Aujourd'hui",0,"la puce seule",0
        db AT,1,22,BLANC,"Un carré de la puce, comme dans MIDITEST"
        db AT,1,23,BLANC,"Le timbre ne bouge pas.",0
        db "Acide",0,"basse et filtre",0
        db AT,1,22,BLANC,"La mélodie du son 1.  Le filtre s'ouvre"
        db AT,1,23,BLANC,"à chaque note, de plus en plus.",0
        db "Wobble",0,"filtre en rythme",0
        db AT,1,22,BLANC,"Un LFO ouvre et ferme le filtre et fait"
        db AT,1,23,BLANC,"défiler la table d'ondes.",0
        db "Voix",0,"table de voyelles",0
        db AT,1,22,BLANC,"La table passe de a à é, i, o, ou, puis"
        db AT,1,23,BLANC,"revient.  Le filtre reste ouvert.",0
        db "Unisson",0,"deux scies",0
        db AT,1,22,BLANC,"Deux scies un peu décalées, en arpège."
        db AT,1,23,BLANC,"Le filtre s'ouvre peu à peu.",0
        db "Accords",0,"trois notes, 1 doigt",0
        db AT,1,22,BLANC,"L'accord majeur est dans la table"
        db AT,1,23,BLANC,"d'ondes : une seule touche suffirait.",0

son:     db #FF                 ; 0 à 5, #FF : aucun
        align 8
touches: ds 4,#FF               ; lignes 5 à 8 du clavier
carre_n: ds 40

        include 'ecran.asm'
        include 'police.asm'
        include 'donnees.asm'

; --- le code bas, assemblé pour #0100 ---------------------------------------------------------------------
bas_image:
        org BAS,bas_image
bas_debut:
        include 'bas.asm'
bas_fin:
        assert bas_fin <= PARTITION
        org bas_image+bas_fin-BAS
fin:
        assert fin <= #8000
        assert PARTITION+LIGNES*LIGNE_T <= PROG

        save 'build/serum.bin',debut,fin-debut
