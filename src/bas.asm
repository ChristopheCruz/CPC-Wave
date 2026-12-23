; ============================================================================
; Ce qui doit rester visible quand la fenêtre #4000-#7FFF montre les banques :
; le moteur, le calcul des tables du filtre, les écritures dans la puce.
; Assemblé pour #0100 ; src/serum.asm le recopie là au démarrage.
; ============================================================================

        include 'moteur.asm'

; --- la puce -------------------------------------------------------------------
puce_liste:                     ; HL = registre, valeur... #FF
        ld d,(hl)
        inc d
        ret z
        dec d
        inc hl
        ld e,(hl)
        inc hl
        call puce_ecrit
        jr puce_liste

puce_ecrit:                     ; registre D <- E
        ld b,#F4
        out (c),d
        ld bc,#F6C0
        out (c),c
        out (c),0
        ld b,#F4
        out (c),e
        ld bc,#F680
        out (c),c
        out (c),0
        ret

; --- les tables du filtre ----------------------------------------------------------
; Une série de 256 valeurs sur 32 bits, départ + pas x n ; on garde les 16 bits
; du haut, poids faibles dans la page H, poids forts dans la suivante.
; n = 0 est le point -128 : la série commence à l'octet 128 de la page.
serie_banque:                   ; la même, dans la banque 5
        ld bc,#7FC5
        out (c),c
        call serie
        ld bc,#7FC0
        out (c),c
        ret
serie:  ld l,128
        ld b,0
        exx
        ld hl,(se_depart)
        ld de,(se_depart+2)
        ld bc,(se_pas)
        exx
se_1:   exx
        ld a,e
        exx
        ld (hl),a
        inc h
        exx
        ld a,d
        exx
        ld (hl),a
        dec h
        inc l
        exx
        add hl,bc
        ld a,e
se_lo:  adc a,0                 ; (le poids fort du pas, posé par calcule_tables)
        ld e,a
        ld a,d
se_hi:  adc a,0
        ld d,a
        exx
        djnz se_1
        ret
se_depart: ds 4
se_pas:    ds 4
