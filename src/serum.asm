; ============================================================================
; CPC-SERUM - un synthétiseur à tables d'ondes pour le CPC 6128
;
; Lancement sur le CPC :  RUN"SERUM     (ou RUN"NOEL : droit à la démo de Noël)
;
; Ce programme met tout en place, puis disparaît : il décompresse le moteur, ses
; tables et la démo (préparés par tools/gen_disque.py) et donne la main à d_depart
; (tools/visuel_noel.py), qui dessine l'écran, règle la puce sonore et lance le
; moteur (src/moteur.asm).  Il ne s'arrête plus avant ESC.
;
; La mémoire ensuite :
;   #0008-#1EFF  le moteur, première partie        #1F00  ses variables
;   #2000-#3BFF  niveaux et erreurs de la puce, saturations
;   #3C00-#3EFF  la liste chaînée des points, les ondes, l'onde avant le filtre
;   #3F00-#3FFF  la neige et l'onde affichée de la démo
;   #4000-#7FFF  la fenêtre : banques 4 et 6, les ondes ; 5, les tables du filtre ;
;                7, les courbes (enveloppes, LFO, hauteurs) ; et la mémoire
;                normale : la démo de Noël
;   #8000-#90FF  amortissements du filtre, contrôle des messages
;   #9100-#A3FF  les 16 sons, le moteur, deuxième partie
;   #A400-#BF9F  les tables de l'écran, le tracé des courbes ; au-dessus, la pile
;   #C000-#FFFF  l'écran : mode 1, ou mode 0 pour la démo
; ============================================================================

        include '../build/adresses.asm'         ; D_DEPART, BAS_FIN, HAUT_FIN, NOEL_FIN, NOEL_LONG

PAQUET    equ #0200             ; la démo compressée, lue par le chargeur
ECRAN     equ #C000             ;   et l'écran, où elle attend que la place soit libre
FINIR     equ #BFA0             ; le haut de la mémoire du programme : la pile n'y est pas encore

        org #4000
debut:  di
        ld sp,#4000             ; pile provisoire
        ld (quoi+1),a           ; 0 : le synthé ; 1 : la démo
        ld bc,#FA7E             ; le lecteur de disquette s'arrête
        xor a                   ;   (le firmware ne le fera plus)
        out (c),a
        ld bc,#7FC0             ; mémoire normale
        out (c),c
        ld bc,#7F8C             ; ROM coupées
        out (c),c
        ld bc,#7F54             ; tout en noir : l'écran sert de réserve
        ld a,16
noir:   out (c),a
        out (c),c
        dec a
        jp p,noir
        ld hl,PAQUET
        ld de,ECRAN
        ld bc,NOEL_LONG
        ldir
        ld hl,bas_lz
        ld de,#0008
        ld ix,BAS_FIN
        call delz
        ld hl,haut_lz
        ld de,#8000
        ld ix,HAUT_FIN
        call delz
        ld hl,suite
        ld de,FINIR
        ld bc,suite_fin-suite
        ldir
        jp FINIR

; Copié en FINIR : la démo remplace ce programme.
suite:  ld hl,ECRAN
        ld de,#4000
        ld ix,NOEL_FIN
        call FINIR+delz-suite
quoi:   ld a,0
        jp D_DEPART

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
suite_fin:
        assert suite_fin-suite <= #60

bas_lz:   incbin '../build/bas.lz'
haut_lz:  incbin '../build/haut.lz'
fin:
        assert fin <= #8000

        save 'build/serum.bin',debut,fin-debut
