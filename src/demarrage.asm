; ============================================================================
; CPC-WAVE - un synthétiseur à tables d'ondes pour le CPC 6128
;
; WAVE.BIN, lancé en #0200 par le chargeur (src/loader.asm), quand les banques, les
; sons et le programme de l'écran sont en place.  Il demande au CPC ce qu'écrivent
; ses touches, copie les lettres de l'écran depuis sa ROM, met tout le reste en
; place, puis disparaît : il décompresse le moteur et ses tables, règle la puce
; sonore et donne la main au moteur (src/moteur.asm), qui dessine son écran et ne
; s'arrête plus avant ESC.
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

ICI              equ #8000      ; où tourne « copie » : la place du moteur, encore libre

        include '../build/adresses.asm'         ; MOTEUR, BAS_FIN, HAUT_FIN, ABRI, FRAPPE_, DQ_..., LETTRE_A, POLICE_, NOMS_, LG_NOM_, ECRAN_LZ, COURBES_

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
de_3:   add a,LETTRE_A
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
de_8:   ld hl,encres_non        ; un écran tout bleu
        call encres
        ld bc,#7F8D             ; mode 1
        out (c),c
        ld hl,#C000
        ld de,#C001
        ld bc,#3FFF
        ld (hl),0
        ldir
        ld hl,copie             ; les lettres : la ROM va cacher ce programme
        ld de,ICI
        ld bc,copie_fin-copie
        ldir
        call ICI
        ld hl,NOMS_             ; les 16 sons de l'utilisateur : des noms en capitales, même s'ils viennent de la V4 ou de la V5
        ld c,16
no_1:   ld b,LG_NOM_
no_2:   ld a,(hl)
        sub 37
        cp 48
        jr nc,no_3
        push hl
        ld e,a
        ld d,0
        ld hl,anciennes
        add hl,de
        ld a,(hl)
        pop hl
        ld (hl),a
no_3:   inc hl
        djnz no_2
        ld de,64-LG_NOM_
        add hl,de
        dec c
        jr nz,no_1
        ld hl,ECRAN_LZ          ; SCREEN.BIN d'abord : la suite le recouvre
        ld de,COURBES_
        ld ix,HAUT_FIN
        call delz
        ld hl,haut_lz
        ld de,#8000
        ld ix,COURBES_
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
encres_oui: db #44,#4D,#53,#43,#44              ; marine, magenta, cyan, jaune pâle : les couleurs de SEQ-16

; Les lettres de l'écran, lues dans la ROM du CPC (#3800, huit octets par lettre) : seize octets chacune, quatre points par octet dans les deux
; moitiés, les lignes dans l'ordre 0 1 3 2 6 7 5 4, de gauche à droite puis de droite à gauche (tools/textes.py).  Tourne en ICI.
copie:  ld bc,#7F89             ; la ROM à la place de #0000-#3FFF
        out (c),c
        ld ix,ICI+ordre-copie
        ld iy,POLICE_
co_1:   ld a,(ix+0)
        inc ix
        or a
        jr z,co_4               ; (pas de lettre à ce numéro)
        ld l,a
        ld h,#38/8
        add hl,hl
        add hl,hl
        add hl,hl
        push iy
        pop de
        ld c,0
co_2:   ld a,c
        srl a
        xor c                   ; la ligne
        push hl
        or l
        ld l,a
        ld b,(hl)
        pop hl
        bit 0,c
        jr z,co_3
        ld a,b                  ; de droite à gauche : les deux moitiés échangées
        rrca
        rrca
        rrca
        rrca
        ld b,a
co_3:   ld a,b
        rrca
        rrca
        rrca
        rrca
        push af
        xor b
        and #0F
        xor b                   ; la moitié gauche, deux fois
        ld (de),a
        inc de
        pop af
        xor b
        and #F0
        xor b                   ; la droite
        ld (de),a
        inc de
        inc c
        bit 3,c
        jr z,co_2
co_4:   ld de,16
        add iy,de
        ld a,ixl
        cp (ICI+copie_fin-copie)&255
        jr nz,co_1
        ld bc,#7F8D             ; ROM coupées
        out (c),c
        ret
ordre:  incbin '../build/ordre.bin'             ; le code de chaque lettre dans le jeu de caractères du CPC
copie_fin:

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
anciennes: incbin '../build/anciennes.bin'      ; les minuscules et les accents d'autrefois
signes: incbin '../build/signes.bin'            ; caractère, lettre
NB_SIGNES equ ($-signes)/2
haut_lz:  incbin '../build/haut.lz'
bas_lz:   incbin '../build/bas.lz'
fin:
        assert fin <= #4000
        assert copie_fin-copie < 256
        assert ABRI+(delz_fin-delz) <= #BFE0

        save 'build/demarrage.bin',debut,fin-debut
