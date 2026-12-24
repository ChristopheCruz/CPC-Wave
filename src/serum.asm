; ============================================================================
; CPC-SERUM - un synthétiseur à tables d'ondes pour le CPC 6128
;
; Lancement sur le CPC :  RUN"SERUM
;
; Ce programme met tout en place, puis disparaît : il décompresse le moteur, ses
; tables et l'écran (préparés par tools/gen_disque.py), règle la puce sonore et
; donne la main au moteur (src/moteur.asm), qui ne s'arrête plus avant ESC.
;
; La mémoire ensuite :
;   #0008-#1EFF  le moteur, première partie        #1F00  ses variables
;   #2000-#3BFF  niveaux et erreurs de la puce, saturations
;   #3C00-#3EFF  la liste chaînée des points, les ondes, l'onde avant le filtre
;   #4000-#7FFF  la fenêtre : banques 4 et 6, les ondes ; 5, les tables du filtre ;
;                7, les courbes (enveloppes, LFO, hauteurs)
;   #8000-#90FF  amortissements du filtre, contrôle des messages
;   #9100-#A3FF  les 16 sons, le moteur, deuxième partie
;   #A400-#BEFF  les tables de l'écran, le tracé des courbes ; au-dessus, la pile
;   #C000-#FFFF  l'écran, mode 1
; ============================================================================

        include '../build/adresses.asm'         ; MOTEUR, BAS_FIN, HAUT_FIN

        org #4000
debut:  di
        ld sp,#4000             ; pile provisoire : cette page restera libre
        ld bc,#FA7E             ; le lecteur de disquette s'arrête
        xor a                   ;   (le firmware ne le fera plus)
        out (c),a
        ld bc,#7FC0             ; mémoire normale
        out (c),c
        ld bc,#7F8C             ; ROM coupées ; mode 0 : l'image reste affichée
        out (c),c

        ld hl,puce              ; la puce : muette, chaque voix à son poste
de_1:   ld a,(hl)
        inc hl
        cp #FF
        jr z,de_2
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
        jr de_1
de_2:
        ld hl,bas_lz
        ld de,#0008
        ld ix,BAS_FIN
        call delz
        ld hl,haut_lz
        ld de,#8000
        ld ix,HAUT_FIN
        call delz
        ld hl,encres_non        ; écran uni pendant qu'on le dessine
        call encres
        ld bc,#7F8D             ; mode 1
        out (c),c
        ld hl,ecran_lz
        ld de,#C000
        ld ix,0
        call delz
        ld hl,encres_oui
        call encres
        jp MOTEUR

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

; Décompresse HL vers DE, jusqu'à DE = IX (tools/lz.py)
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

puce:   db 8,0, 9,0, 10,0       ; volumes à zéro
        db 7,#1E                ; A : la sous-basse ; B : rien, son volume suit l'onde ; C : bruit
        db 11,1, 12,0, 13,0     ; l'enveloppe de la puce descend à 0 et y reste
        db #FF

bas_lz:   incbin '../build/bas.lz'
haut_lz:  incbin '../build/haut.lz'
ecran_lz: incbin '../build/ecran.lz'
fin:
        assert fin <= #8000

        save 'build/serum.bin',debut,fin-debut
