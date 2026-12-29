; ============================================================================
; CPC-SERUM - un synthétiseur à tables d'ondes pour le CPC 6128
;
; WAVE.BIN, lancé en #0200 par le chargeur (src/loader.asm), quand les banques, les
; sons et le programme de l'écran sont en place.  Il demande au CPC ce qu'écrivent
; ses touches, met tout le reste en place, puis disparaît : il décompresse le moteur
; et ses tables, règle la puce sonore et donne la main au moteur (src/moteur.asm),
; qui ne s'arrête plus avant ESC.
;
; La mémoire ensuite :
;   #0008-#1EFF  le moteur, première partie        #1F00  ses variables
;   #2000-#3BFF  niveaux et erreurs de la puce, saturations
;   #3C00-#3EFF  la liste chaînée des points, les ondes, l'onde avant le filtre
;   #4000-#7FFF  la fenêtre.  Banques 4 et 6 : les ondes ; 5 : les tables du filtre ; 7 : les
;                courbes (enveloppes, LFO, hauteurs).  Mémoire normale : la liste, l'éditeur
;                (tools/gen_fenetre.py), leurs textes, puis les 128 sons (#6000)
;   #8000-#90FF  amortissements du filtre, contrôle des messages
;   #9100-#A3FF  le moteur, deuxième partie ; l'enregistrement (src/disque.asm)
;   #A400-#BEFF  les tables de l'écran, le tracé des courbes ; au-dessus, la pile
;   #C000-#FFFF  l'écran, mode 1
; ============================================================================

KM_GET_TRANSLATE equ #BB2A
LECTEUR_AMSDOS   equ #BE7D      ; -> l'adresse où AMSDOS garde le lecteur courant

        include '../build/adresses.asm'         ; MOTEUR, BAS_FIN, HAUT_FIN, FRAPPE_, DQ_..., PETIT_A, ECRAN_LZ

        org #0200
debut:  ld hl,(LECTEUR_AMSDOS)
        ld a,(hl)
        and 1
        ld (de_lect+1),a
        ld de,frappe            ; les lettres de ce clavier-ci (AZERTY, QWERTY...)
        ld c,0
de_1:   ld a,(de)
        or a
        jr nz,de_4              ; (un chiffre : le même partout)
        ld a,c
        call KM_GET_TRANSLATE
        ld b,a
        sub 'a'
        cp 26
        jr c,de_3
        ld hl,signes
        ld a,b
        ld b,NB_SIGNES
de_2:   cp (hl)
        inc hl
        jr z,de_5
        inc hl
        djnz de_2
        xor a                   ; elle n'écrit rien d'utile
        jr de_6
de_3:   add a,PETIT_A
        jr de_6
de_5:   ld a,(hl)
de_6:   ld (de),a
de_4:   inc de
        inc c
        ld a,c
        cp 80
        jr nz,de_1

        di
        ld sp,#C000
        ld bc,#FA7E             ; le lecteur de disquette s'arrête
        xor a                   ;   (le firmware ne le fera plus)
        out (c),a
        ld bc,#7FC0             ; mémoire normale
        out (c),c
        ld bc,#7F8C             ; ROM coupées ; mode 0 : l'image reste affichée
        out (c),c
        ld hl,puce              ; la puce : muette, chaque voix à son poste
de_7:   ld a,(hl)
        inc hl
        cp #FF
        jr z,de_8
        ld b,#F4
        out (c),a               ; le registre
        ld bc,#F6C0
        out (c),c
        ld c,0
        out (c),c
        ld b,#F4
        ld a,(hl)
        inc hl
        out (c),a               ; sa valeur
        ld bc,#F680
        out (c),c
        ld c,0
        out (c),c
        jr de_7
de_8:   ld hl,encres_non        ; écran uni pendant qu'on le dessine (SCREEN.BIN est là où ira le moteur : il passe d'abord)
        call encres
        ld bc,#7F8D             ; mode 1
        out (c),c
        ld hl,ECRAN_LZ
        ld de,#C000
        ld ix,0
        call delz
        ld hl,haut_lz
        ld de,#8000
        ld ix,HAUT_FIN
        call delz
        ld hl,frappe
        ld de,FRAPPE_
        ld bc,80
        ldir
de_lect: ld a,0
        ld (DQ_CMD+1),a
        ld (DQ_VA+1),a
        ld (DQ_RETOUR+1),a
        ld hl,encres_oui
        call encres
        ; La première partie recouvre ce programme : d'abord à l'abri, au ras de #4000 et de la pile.
        ; (Elle se décompresse par-dessus elle-même : gen_disque.py vérifie qu'elle ne se rattrape pas.)
        ld hl,fin-1
        ld de,#3FFF
        ld bc,fin-bas_lz
        lddr
        ld hl,delz
        ld de,ABRI
        ld bc,delz_fin-delz
        ldir
        ld hl,#4000-(fin-bas_lz)
        ld de,#0008
        ld ix,BAS_FIN
        ld bc,MOTEUR
        push bc                 ; le retour de delz : le moteur
        jp ABRI

encres: ld b,#7F                ; les quatre encres, puis la bordure (16)
        ld e,0
en_1:   out (c),e
        ld a,(hl)
        inc hl
        out (c),a
        inc e
        ld a,e
        cp 4
        jr nz,en_2
        ld e,16
en_2:   cp 17
        jr nz,en_1
        ret
encres_non: db #44,#44,#44,#44,#44
encres_oui: db #44,#4A,#53,#4B,#44              ; marine, jaune, cyan, blanc

; Décompresse HL vers DE, jusqu'à DE = IX (tools/lz.py) ; sans adresse à lui : il sert aussi en ABRI
delz:   ld a,(hl)
        inc hl
        bit 7,a
        jr nz,dl_copie
        inc a                   ; octets bruts
        ld c,a
        ld b,0
        ldir
        jr dl_suite
dl_copie:
        sub 125                 ; A = longueur (3 à 130)
        ld c,a
        ld b,0
        ld a,(hl)               ; distance
        inc hl
        push hl                 ; (la suite des jetons)
        ld h,(hl)
        ld l,a
        ld a,e                  ; HL = DE - distance : ce qui est déjà écrit
        sub l
        ld l,a
        ld a,d
        sbc a,h
        ld h,a
        ldir
        pop hl
        inc hl
dl_suite:
        ld a,e
        cp ixl
        jr nz,delz
        ld a,d
        cp ixh
        jr nz,delz
        ret
delz_fin:

puce:   db 8,0, 9,0, 10,0       ; volumes à zéro
        db 7,#1E                ; A : la sous-basse ; B : rien, son volume suit l'onde ; C : bruit
        db 11,1, 12,0, 13,0     ; l'enveloppe de la puce descend à 0 et y reste
        db #FF

frappe: incbin '../build/frappe.bin'            ; les chiffres ; le reste : 0
signes: incbin '../build/signes.bin'            ; caractère, lettre
NB_SIGNES equ ($-signes)/2
haut_lz:  incbin '../build/haut.lz'
bas_lz:   incbin '../build/bas.lz'
fin:
        assert fin <= #4000
        assert ABRI+(delz_fin-delz) <= #BFE0

        save 'build/demarrage.bin',debut,fin-debut
