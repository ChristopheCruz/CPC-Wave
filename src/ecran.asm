; ============================================================================
; L'écran, sans le firmware (repris de MIDITEST, projet CPC-MIDI)
; Mode 1, 40 colonnes : marine, jaune, cyan, blanc.
; ============================================================================

ECRAN   equ #C000

; codes dans les textes (prtxt)
AT      equ 1                   ; AT,colonne,ligne
JAUNE   equ 2                   ; encre sur fond marine
CYAN    equ 3
BLANC   equ 4
PAVE_J  equ 5                   ; marine sur jaune
PAVE_C  equ 6                   ; marine sur cyan
TIRET   equ #9C                 ; signe de la police

; La police : pour chaque ligne de 8 points, 2 octets d'écran où les points sont
; allumés dans les deux plans ; putc en tire les couleurs (ET, OU exclusif).
police_init:
        ld hl,police
        ld de,POLICE_X
        ld bc,160*8
pi_a:   push bc
        ld a,(hl)
        and #F0
        ld c,a
        rrca
        rrca
        rrca
        rrca
        or c
        ld (de),a               ; les 4 points de gauche
        inc de
        ld a,(hl)
        and #0F
        ld c,a
        rlca
        rlca
        rlca
        rlca
        or c
        ld (de),a               ; les 4 points de droite
        inc de
        inc hl
        pop bc
        dec bc
        ld a,b
        or c
        jr nz,pi_a
        ret

ecran_neuf:                     ; tout en marine pendant le dessin (voir montre)
        call vbl
        ld hl,encres_marine
        call encres
        ld bc,#7F8D             ; mode 1, les deux ROM coupées
        out (c),c
        ld hl,ECRAN
        ld de,ECRAN+1
        ld bc,#3FFF
        ld (hl),0
        ldir
        ret

montre: call vbl                ; les couleurs, au retour de trame
        ld hl,encres_menu
encres:                         ; HL = 16 couleurs (0 à 26) ; la bordure prend
        ld de,0                 ;   celle de l'encre 0
        ld a,(hl)
        push af
en_l:   ld a,(hl)
        inc hl
        call encre
        inc e
        ld a,e
        cp 16
        jr nz,en_l
        pop af                  ; (E = 16 : la bordure)
encre:                          ; encre E <- couleur A du firmware
        push hl
        ld hl,couleurs
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
        ld b,#7F
        out (c),e
        ld a,(hl)
        out (c),a
        pop hl
        ret

couleurs:                       ; les 27 couleurs, numéros du Gate Array
        db #54,#44,#55,#5C,#58,#5D,#4C,#45,#4D
        db #56,#46,#57,#5E,#40,#5F,#4E,#47,#4F
        db #52,#42,#53,#5A,#59,#5B,#4A,#43,#4B
encres_marine:
        ds 16,1
encres_menu:                    ; marine, jaune vif, cyan vif, blanc
        db 1,24,20,26
        ds 12,1

vbl:                            ; attendre le début du retour de trame
        ld b,#F5
vb_1:   in a,(c)
        rra
        jr c,vb_1
vb_2:   in a,(c)
        rra
        jr nc,vb_2
        ret

placer:                         ; H = colonne, L = ligne (à partir de 1)
        push de                 ;   (garde BC et DE)
        ld a,l
        add a,a
        ld e,a
        ld d,0
        ld a,h
        ld hl,lignes_e-2
        add hl,de
        ld e,(hl)
        inc hl
        ld d,(hl)               ; DE = début de la ligne
        dec a
        add a,a                 ; 2 octets par caractère
        ld l,a
        ld h,0
        add hl,de
        ld (cur_adr),hl
        pop de
        ret
lignes_e:
ligne = 0
        repeat 25
        dw ECRAN+ligne*80
ligne = ligne+1
        rend

stylo:                          ; A = JAUNE, CYAN... (garde BC, DE, HL)
        push hl
        add a,a
        ld hl,stylos-2*JAUNE
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
        ld a,(hl)
        ld (pen),a
        inc hl
        ld a,(hl)
        ld (pen+1),a
        pop hl
        ret
stylos:                         ; encre OU exclusif fond, fond (4 points)
        db #F0,#00, #0F,#00, #FF,#00, #F0,#F0, #0F,#0F

putc:                           ; A = code (32 à 191), en cur_adr, encre pen
        push hl                 ;   (garde tous les registres)
        push de
        push bc
        push af
        rlca                    ; adresse = POLICE_X + (code - 32) x 16
        rlca
        rlca
        rlca
        ld e,a
        and #0F
        add a,POLICE_X/256-2
        ld d,a
        ld a,e
        and #F0
        ld e,a
        ld hl,(cur_adr)
        ld bc,(pen)             ; C = encre OU exclusif fond, B = fond
c1_l:   ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        inc l
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        dec l
        ld a,h                  ; ligne suivante ; après la 8e, retenue
        add a,8
        ld h,a
        jp nc,c1_l
        ld hl,(cur_adr)
        inc hl
        inc hl
        ld (cur_adr),hl
        pop af
        pop bc
        pop de
        pop hl
        ret

prtxt:                          ; HL = texte (0 = fin ; codes ci-dessus)
        ld a,(hl)
        inc hl
        or a
        ret z
        cp 32
        jr c,pt_code
        cp #C3                  ; UTF-8 : le second octet d'une lettre
        jr nz,pt_car            ;   accentuée est son code dans la police
        ld a,(hl)
        inc hl
pt_car: call putc
        jr prtxt
pt_code:
        cp AT
        jr z,pt_at
        call stylo
        jr prtxt
pt_at:  ld d,(hl)
        inc hl
        ld e,(hl)
        inc hl
        push hl
        ex de,hl
        call placer
        pop hl
        jr prtxt

repete: call putc               ; B fois le caractère A
        djnz repete
        ret

gros:                           ; HL = texte, en lettres de 16 x 16 points
        ld a,(hl)
        inc hl
        or a
        ret z
        cp #C3                  ; (lettre accentuée : voir prtxt)
        jr z,gros
        push hl
        call car_gros
        pop hl
        jr gros
car_gros:
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,police-32*8
        add hl,de
        ex de,hl                ; DE = les 8 lignes du caractère
        ld hl,(cur_adr)
        ld b,8
cg_l:   push bc
        ld a,(de)
        inc de
        ld c,a
        call cg_ligne           ; chaque ligne deux fois
        call cg_ligne
        pop bc
        djnz cg_l
        ld hl,(cur_adr)
        ld bc,4
        add hl,bc
        ld (cur_adr),hl
        ret
cg_ligne:                       ; C = 8 points -> 16 points en HL
        push hl
        ld b,4
        ld a,c
cg_p:   rlca                    ; 2 points -> 4 points
        rlca
        push af
        push hl
        and 3
        ld hl,cg_deux
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
        ld a,(hl)
        ld hl,(pen)
        and l
        xor h
        pop hl
        ld (hl),a
        inc hl
        pop af
        djnz cg_p
        pop hl
ligne_suiv:                     ; HL -> ligne de points suivante
        ld a,h
        add a,8
        ld h,a
        ret nc
        push bc
        ld bc,#C050
        add hl,bc
        pop bc
        ret
cg_deux:
        db #00,#33,#CC,#FF

trait:                          ; HL = octet d'écran, A = points : 80 octets
        ld d,h
        ld e,l
        inc de
        ld (hl),a
        ld bc,79
        ldir
        ret

cur_adr: dw ECRAN
pen:     db #FF,0
