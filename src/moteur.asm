; ============================================================================
; Fichier généré par tools/gen_moteur.py - ne pas modifier à la main.
; Le moteur sonore joué en direct : voir ce programme et docs/moteur.md.
;
;   jp moteur       interruptions coupées, tables prêtes, puce muette
; ============================================================================
TXT_MSG0     equ #5492
TXT_BNQ7     equ #5494
TXT_BNQ2     equ #549B
TXT_BNQ3     equ #54A2
TXT_BNQ1     equ #54AA
TXT_BNQ6     equ #54B2
TXT_BNQ4     equ #54BB
TXT_MSG1     equ #54C5
TXT_BNQ0     equ #54D0
TXT_TIT15    equ #54DC
TXT_TIT05    equ #54E9
TXT_MSG2     equ #54F6
TXT_MIDI1    equ #5504
TXT_MIDI0    equ #5512
TXT_MSG6     equ #5520
TXT_MSG5     equ #552F
TXT_MSG3     equ #553E
TXT_MSG4     equ #554D
TXT_TIT04    equ #555D
TXT_TIT01    equ #5578
TXT_TIT03    equ #5597
TXT_TIT02    equ #55B9
TXT_TIT11    equ #55DD
TXT_TIT10    equ #5606
TXT_AIDE3    equ #5634
TXT_AIDE4    equ #5667
TXT_AIDE1    equ #569C
TXT_ONG0     equ #56D1
TXT_ONG1     equ #570A
TXT_TIT00    equ #5744
TXT_DISQUE   equ #577F
CHAINES      equ #57BB
FICHES       equ #5803
NOMS         equ #597D
POLICE       equ #5AF0
TEMPS        equ #5D40
MOTS         equ #5DB2
LETTRE_DE    equ #A520
HERTZ        equ #A570
SECTIONS     equ #A5BA
DOUZE        equ #A5D8
PAGES        equ #B100
FAMILLES     equ #B190
BCD          equ #B1BC
CHIFFRES     equ #B1C3
COULEURS     equ #B1D3
NOMS_NOTES   equ #B1DF
TXT_BNQ5     equ #B200
TXT_AIDE_FIN equ #B209
TXT_AIDE2    equ #B24F
TXT_AIDE0    equ #B29E
        ex af,af'
        exx
m_impair:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ret
        assert $ <= #20
        ds #20-$
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ret
        assert $ <= #38
        ds #38-$
        ex (sp),hl
        ex (sp),hl
        ret
        ds #40-$
moteur:
        ld sp,#C000
        ld hl,#3C00            ; la liste chaînée : chacun mène au suivant,
mo_1:   ld a,l                  ;   et une onde muette
        inc a
        ld (hl),a
        inc h
        ld (hl),#F0
        dec h
        inc l
        jr nz,mo_1
        ld h,#3C
        ld l,127
        ld (hl),0
        ld a,127
        ld (m_fin),a
        xor a                   ; (après un enregistrement, la puce est à refaire)
        ld (poly),a
        exx
        ld hl,#3C00
        ld bc,#F680
        exx
        ld bc,#F409             ; le registre du volume reste choisi
        out (c),c
        ld bc,#F6C0
        out (c),c
        out (c),0
        jp m_echange
m_ay:
        ld b,#F4
m_ayr:
        ld e,9
        ds 5
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,#C0
        out (c),c
        exx
        out (c),a
        out (c),0
        exx
        out (c),d
        exx
        out (c),c
        out (c),0
        exx
        out (c),e
        exx
        out (c),a
        out (c),0
m_h0:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ret
m_touches:
        ld d,#92
        ld hl,#82C0
        ld bc,#F40E
        ds 3
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
m_tor:
        ld a,9
        out (c),c
        inc b
        inc b
        out (c),l
        out (c),0
        inc b
        out (c),d
        dec b
        out (c),e
        dec b
        dec b
        in e,(c)
        ld b,#F7
        out (c),h
        ld b,#F4
        out (c),a
        inc b
        inc b
        out (c),l
        out (c),0
        exx
m_h1:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,e
        ret
m_salve:
        ld hl,e_ay
        ld c,0
        ld d,(hl)
        inc hl
        ld b,#F4
        ld e,9
        ds 11
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,#C0
        out (c),c
        exx
        out (c),a
        out (c),0
        exx
        out (c),d
        exx
        out (c),c
        out (c),0
        exx
        out (c),e
        exx
        out (c),a
        out (c),0
m_h2:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld c,1
        ld d,(hl)
        inc hl
        ld b,#F4
        ld e,9
        ds 28
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,#C0
        out (c),c
        exx
        out (c),a
        out (c),0
        exx
        out (c),d
        exx
        out (c),c
        out (c),0
        exx
        out (c),e
        exx
        out (c),a
        out (c),0
m_h3:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld c,8
        ld d,(hl)
        inc hl
        ld b,#F4
        ld e,9
        ds 28
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,#C0
        out (c),c
        exx
        out (c),a
        out (c),0
        exx
        out (c),d
        exx
        out (c),c
        out (c),0
        exx
        out (c),e
        exx
        out (c),a
        out (c),0
m_h4:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld c,10
        ld d,(hl)
        inc hl
        ld b,#F4
        ld e,9
        ds 28
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,#C0
        out (c),c
        exx
        out (c),a
        out (c),0
        exx
        out (c),d
        exx
        out (c),c
        out (c),0
        exx
        out (c),e
        exx
        out (c),a
        out (c),0
m_h5:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ret
m_reglages:
        ld a,(ctl+8)
        or a
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #20
        jr z,m_x1
        ld (carte),a
        ld (ev_tout),a
        xor a
        ld (ctl+8),a
        ld (porte),a
        dec a
        ld (coup),a
        jr m_x2
m_x1:
        ds 24
m_x2:
        ld a,(ctl+1)
        rst #08
        srl a
        ld (mol),a
        ld d,a
        ld a,(s_vibmol)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        srl a
        ld b,a
        jr $+2
        rst #20
        ld a,(s_vib)
        add a,b
        ld b,63
        cp b
        jr c,m_x3
        ld a,b
m_x3:
        ld (vibp),a
        ld a,(ctl+4)
        srl a
        sub 32
        ld (coupe_m),a
        ld a,(ctl+5)
        rst #08
        sub 64
        sra a
        sra a
        sra a
        ld hl,s_q
        add a,(hl)
        jp p,m_x4
        xor a
        jr m_x5
m_x4:
        ds 4
m_x5:
        ld b,14
        cp b
        jr c,m_x6
        ld a,b
m_x6:
        rrca
        rrca
        rrca
        ld l,a
        nop
        rst #20
        and 1
        add a,#4E
        ld h,a
        ld a,l
        and #E0
        ld l,a
        ld a,(demi)
        neg
        and #30
        or h
        ld h,a
        ld (reson_p),hl
        ld a,(ctl+3)
        cpl
        and 127
        rst #08
        srl a
        srl a
        ld (att_vol),a
        ret
m_lfos:
        ld a,(s_lfov)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(l_ph)
        nop
        rst #08
        add hl,de
        ld (l_ph),hl
        ld l,h
m_lfo:
        ld h,#46
        ld a,(hl)
        ld (tmp),a
        ld a,(s_fondu)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        nop
        rst #20
        ld hl,(f_ph)
        add hl,de
        jr nc,m_x7
        ld hl,#FFFF
        jr m_x8
m_x7:
        ds 5
m_x8:
        ld (f_ph),hl
        ld a,h
        srl a
        srl a
        ld d,a
        ld a,(tmp)
        rst #08
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        sra a
        ld (lfo),a
        ret
m_vie:
        ld a,(veille)
        cp 11
        jr c,m_x52
        sub 8
        jr m_x53
m_x52:
        ds 4
m_x53:
        ld (veille),a
        ld a,(logt)
        ld c,a
        ld a,(e1_vit)
        add a,c
        ld l,a
        ex af,af'
        exx
m_h11:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(e1_ph)
        add hl,de
        jp nc,m_x54
        ld a,(e1_et)
        dec a
        jp nz,m_x55
        ld a,2
        ld (e1_et),a
        ld a,#44
        ld (m_e1+1),a
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld hl,(s_dec)
        ld a,l
        ld (e1_vit),a
        ld a,h
        ld (e1_max),a
        ld hl,0
        jp m_x56
m_x55:
        ld hl,#FFFF
        ld a,(e1_max)
        cp 63
        ds 3
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        jr c,m_x57
        xor a
        ld (e1_et),a
        jr m_x58
m_x57:
        ds 7
m_x58:
        ds 11
m_x56:
        ds 17
        ex af,af'
        exx
m_h12:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 18
m_x54:
        ld (e1_ph),hl
        ld l,h
m_e1:
        ld h,#43
        ld b,(hl)
        ld a,(e1_max)
        cp b
        jr c,m_x59
        ld a,b
m_x59:
        ds 2
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (e1_att),a
        ld a,(e2_vit)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(e2_ph)
        add hl,de
        jp nc,m_x60
        ld a,(e2_et)
        dec a
        ld hl,#FFFF
        ds 2
        ex af,af'
        exx
m_h13:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        jp nz,m_x61
        ld a,2
        ld (e2_et),a
        ld a,(s_dec2)
        ld (e2_vit),a
        ld a,(s_sus2)
        ld (e2_cible),a
        ld b,a
        ld a,63
        sub b
        ld (e2_ecart),a
        ld hl,0
        ds 2
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 38
        ex af,af'
        exx
m_h14:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 3
m_x61:
        ds 35
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 28
m_x60:
        ld (e2_ph),hl
        ld l,h
        ld h,#45
        ld d,(hl)
        ds 1
        exx
m_h15:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(e2_ecart)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld hl,e2_cible
        add a,(hl)
        add a,(hl)
        srl a
        ld (e2),a
        ds 8
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 10
        call m_lfos
        ld hl,(cible)
        ld de,(haut)
        or a
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        sbc hl,de
        jp z,m_x62
        ld (ecart),hl
        ld a,(s_gliss)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(ecart)
        bit 7,h
        ds 6
        ex af,af'
        exx
m_h16:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        jr nz,m_x63
        or a
        sbc hl,de
        ld a,h
        cpl
        jr m_x64
m_x63:
        add hl,de
        ld a,h
        ds 5
m_x64:
        add a,a
        jr c,m_x65
        ld hl,0
        jr m_x66
m_x65:
        ds 5
m_x66:
        ex de,hl
        ld hl,(cible)
        or a
        sbc hl,de
        ld (haut),hl
        ds 1
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 7
m_x62:
        ld a,(lfo)
        ld d,a
        ld a,(vibp)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld l,a
        add a,a
        sbc a,a
        ld h,a
        ld a,(ctl)
        ex af,af'
        exx
m_h17:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        sub 128
        ld e,a
        add a,a
        sbc a,a
        ld d,a
        add hl,de
        add hl,de
        add hl,hl
        add hl,hl
        ld de,(haut)
        add hl,de
        srl h
        rr l
        srl h
        rr l
        ld a,l
        and #F0
        ld l,a
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld de,(p_table)
        add hl,de
        ld a,(etape)
        cp 2
        jr nz,m_x67
        ld hl,(entree)
        jr m_x68
m_x67:
        ds 7
m_x68:
        ld (entree),hl
        ld a,(premiere)
        or l
        ld l,a
        ld a,(hl)
        inc l
        ex af,af'
        exx
m_h18:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (m_fe+1),a
        and #FC
        ld (m_bx+2),a
        ld e,(hl)
        inc l
        ld d,(hl)
        inc l
        ld (m_sa+1),de
        ld c,(hl)
        inc l
        ld b,(hl)
        inc l
        ld (m_pa+1),bc
        ld a,(hl)
        inc l
        ds 1
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (per),a
        ld a,(hl)
        inc l
        ld (per+1),a
        ld a,(hl)
        ld (logt),a
        ld a,(s_boct)
        rra
        jr nc,m_x69
        sla e
        rl d
        sla c
        rl b
        jr m_x70
m_x69:
        ds 10
m_x70:
        ds 4
        exx
m_h19:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld (m_sb+1),de
        ld (tmp_h),bc
        ld a,(logt)
        ld c,a
        ld a,(s_derive)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(derive)
        add hl,de
        ds 2
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld (derive),hl
        ld a,h
        ld (tmp),a
        ld a,(lfo)
        ld d,a
        ld a,(s_phlfo)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld hl,tmp
        add a,(hl)
        ds 1
        ex af,af'
        exx
m_h20:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld hl,s_phase
        add a,(hl)
        ld h,a
        ld a,(derive)
        ld l,a
        ld bc,(tmp_h)
        add hl,bc
        ld (m_pb+2),hl
        ld a,(e2)
        ld d,a
        ld a,(s_cenv)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ds 1
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld c,a
        ld a,(lfo)
        ld d,a
        ld a,(s_clfo)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        add a,c
        ld c,a
        ds 4
        exx
m_h21:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(mol)
        ld d,a
        ld a,(s_cmol)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        add a,c
        ld c,a
        ld a,(coupe_n)
        ld hl,dcad
        add a,(hl)
        ld hl,coupe_m
        add a,(hl)
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        jp po,m_x71
        add a,a
        sbc a,a
        and #7F
        jr m_x72
m_x71:
        ds 7
m_x72:
        add a,c
        jp po,m_x73
        add a,a
        sbc a,a
        and #7F
        jr m_x74
m_x73:
        ds 7
m_x74:
        jp p,m_x75
        xor a
        jr m_x76
m_x75:
        ds 4
m_x76:
        or #80
        ld l,a
        ld h,#4C
        ld b,(hl)
        ld a,b
        inc a
        ds 1
        ex af,af'
        exx
m_h22:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        and #FE
        add a,#40
        ld (m_fl1+1),a
        ld a,b
        and #FE
        add a,#40
        ld (m_fl2+1),a
        srl b
        ld hl,(reson_p)
        ld a,l
        add a,b
        ld l,a
        ld a,(hl)
        ld (m_flq+1),a
        ld a,(e2)
        ld d,a
        ds 1
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(s_penv)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld c,a
        ld a,(lfo)
        ld d,a
        ld a,(s_plfo)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ds 1
        exx
m_h23:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,b
        sub (hl)
        add a,c
        ld c,a
        ld a,(mol)
        ld d,a
        ld a,(s_pmol)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        add a,c
        ld c,a
        ld a,(n_abase)
        add a,c
        ds 4
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        jp po,m_x77
        add a,a
        sbc a,a
        and #7F
        jr m_x78
m_x77:
        ds 7
m_x78:
        jp p,m_x79
        xor a
        jr m_x80
m_x79:
        ds 4
m_x80:
        ld b,a
        ld a,(s_amax)
        cp b
        jr c,m_x81
        ld a,b
m_x81:
        srl a
        ld hl,s_apage
        add a,(hl)
        ld (m_fa1+1),a
        ds 1
        ex af,af'
        exx
m_h24:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (m_fa2+1),a
        ld (m_fa3+1),a
        ld (m_fa4+1),a
        ld a,(s_bsuit)
        or a
        jr nz,m_x82
        ld c,a
m_x82:
        ld a,(n_bbase)
        add a,c
        jp po,m_x83
        add a,a
        sbc a,a
        and #7F
        jr m_x84
m_x83:
        ds 7
m_x84:
        ds 3
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        jp p,m_x85
        xor a
        jr m_x86
m_x85:
        ds 4
m_x86:
        ld b,a
        ld a,(s_bmax)
        cp b
        jr c,m_x87
        ld a,b
m_x87:
        srl a
        ld hl,s_bpage
        add a,(hl)
        ld (m_fb1+1),a
        ld (m_fb2+1),a
        ld (m_fb3+1),a
        ds 3
        ex af,af'
        exx
m_h25:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (m_fb4+1),a
        ld a,(logt)
        ld c,a
        ld a,(s_brd)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(br_ph)
        add hl,de
        jr nc,m_x88
        ld hl,#FFFF
        jr m_x89
m_x88:
        ds 5
m_x89:
        ds 1
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld (br_ph),hl
        ld a,h
        rrca
        rrca
        rrca
        rrca
        and 15
        ld ixl,a
        ld a,(e1_att)
        ld b,a
        ld a,(e1_et)
        or a
        jr nz,m_x90
        ld b,64
        jr m_x91
m_x90:
        ds 4
m_x91:
        ld a,(att_note)
        add a,b
        ld b,a
        ds 3
        exx
m_h26:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(att_vol)
        add a,b
        ld c,a
        ld a,(lfo)
        ld d,a
        ld a,(s_trem)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        sra a
        ld b,a
        ld a,e
        sub b
        add a,c
        ld b,64
        ds 2
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        cp b
        jr c,m_x92
        ld a,b
m_x92:
        ld c,a
        srl a
        srl a
        ld (m_n+1),a
        ld e,a
        ld a,c
        and 3
        add a,a
        ld b,a
        ld a,(s_gain)
        add a,a
        add a,a
        add a,a
        add a,b
        add a,#20
        ld (m_so+1),a
        ld a,(s_sub)
        sub e
        ex af,af'
        exx
m_h27:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        jr nc,m_x93
        xor a
m_x93:
        ld c,a
        ld a,ixl
        add a,e
        ld b,a
        ld a,(s_bruit)
        sub b
        jr nc,m_x94
        xor a
m_x94:
        ld b,a
        ld hl,(per)
        ld a,(s_suboct)
        rra
        jr c,m_x95
        srl h
        rr l
        jr m_x96
m_x95:
        ds 6
m_x96:
        ds 2
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld de,(e_ay)
        ld (e_ay),hl
        or a
        sbc hl,de
        ld a,h
        or l
        ld d,a
        ld hl,(e_ay+2)
        ld (e_ay+2),bc
        or a
        sbc hl,bc
        ld a,h
        or l
        or d
        ex af,af'
        exx
m_h28:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        jp z,m_x97
        ds 7
        call m_salve
        ds 34
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 38
        ex af,af'
        exx
m_h29:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 3
m_x97:
        ld a,(m_fin)
        ld c,a
        and #80
        rrca
        xor #FB
        ld (m_moitie+1),a
        ld a,c
        cpl
        and #80
        ld b,a
        ld a,(m_fe+1)
        and #7F
        or b
        ld (m_deb),a
        ld (m_dep3+1),a
        ld a,c
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        xor #80
        ld (m_dep1+1),a
        ld (m_dep2+1),a
        ld a,(lien_ok)
        ld b,a
        ld a,(rate)
        cpl
        and b
        ld a,#01
        jr z,m_x98
        ld a,#F2
        jr m_x99
m_x98:
        ds 4
m_x99:
        ld (m_al1),a
        ld c,a
        xor a
        ds 2
        ex af,af'
        exx
m_h30:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (rate),a
        ld a,(m_flq+1)
        and 15
        sub 15
        ld d,a
        ld a,(etape)
        dec a
        or d
        jr nz,m_x100
        ld h,a
        ld l,a
        ld (m_sx),hl
        ld (m_sy),hl
        jr m_x101
m_x100:
        ds 14
m_x101:
        ds 2
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld hl,m_flt
        ld a,(etape)
        dec a
        jr nz,m_x102
        ld hl,m_depart
        ld c,#01
        jr m_x103
m_x102:
        ds 7
m_x103:
        ld (m_suite+1),hl
        ld a,c
        ld (m_al2),a
        ds 11
        exx
m_h31:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
m_bk:
        ld bc,#7FC4
        out (c),c
        ld ixh,#3E
m_bx:
        ld ixl,0
m_pa:
        ld hl,0
m_sa:
        ld de,0
m_pb:
        ld iy,0
m_sb:
        ld sp,0
        ds 14
m_raw0:
m_raw:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        add hl,de
m_fa1:
        ld b,0
        ld c,h
        ld a,(bc)
        ld (m_t1+1),a
        add iy,sp
m_fb1:
        ld b,0
        ld c,iyh
        ld a,(bc)
m_t1:
        add a,0
        ld c,a
m_fo1:
        ld b,0
        ld a,(bc)
        ld (ix+0),a
        inc ixl
        add hl,de
        ds 1
        exx
m_h32:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
m_fa2:
        ld b,0
        ld c,h
        ld a,(bc)
        ld (m_t2+1),a
        add iy,sp
m_fb2:
        ld b,0
        ld c,iyh
        ld a,(bc)
m_t2:
        add a,0
        ld c,a
m_fo2:
        ld b,0
        ld a,(bc)
        ld (ix+0),a
        inc ixl
        add hl,de
m_fa3:
        ld b,0
        ld c,h
        ds 1
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(bc)
        ld (m_t3+1),a
        add iy,sp
m_fb3:
        ld b,0
        ld c,iyh
        ld a,(bc)
m_t3:
        add a,0
        ld c,a
m_fo3:
        ld b,0
        ld a,(bc)
        ld (ix+0),a
        inc ixl
        ds 1
        ld a,#F5
        in a,(#FF)
        add a,a
m_al1:
        jp p,m_alarme1
        exx
m_h33:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        add hl,de
m_fa4:
        ld b,0
        ld c,h
        ld a,(bc)
        ld (m_t4+1),a
        add iy,sp
m_fb4:
        ld b,0
        ld c,iyh
        ld a,(bc)
m_t4:
        add a,0
        ld c,a
m_fo4:
        ld b,0
        ld a,(bc)
        ld (ix+0),a
        inc ixl
        ds 1
        jp nz,m_raw
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld sp,#C000
        ld ix,(m_sx)
        ld iy,(m_sy)
        ld bc,#7FC5
        out (c),c
        ld a,(m_err)
        ex af,af'
        ds 13
        exx
m_h34:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld d,#3E
m_fe:
        ld e,0
        ds 36
m_flt:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,ixh
        ld l,a
m_fl1:
        ld h,0
        ld c,(hl)
        inc h
        ld b,(hl)
        add iy,bc
m_flq:
        ld h,0
        ld a,(de)
        sub iyh
        add a,(hl)
        ld l,a
m_fl2:
        ld h,0
        ld c,(hl)
        inc h
        ld b,(hl)
        add ix,bc
        ds 6
        exx
m_h35:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
m_type:
        ld a,iyh
        ld l,a
        ex af,af'
        add a,l
        ld l,a
m_so:
        ld h,0
        ld c,(hl)
        inc h
        ld a,(hl)
        ex af,af'
        ld a,c
m_n:
        sub 0
        dec d
m_moitie:
        res 7,e
        ld (de),a
        set 7,e
        inc d
        ld a,#F5
        in a,(#FF)
        add a,a
m_al2:
        jp p,m_alarme2
        ds 2
        inc e
m_suite:
        jp nz,m_flt
m_onde1:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (m_err),a
        ex af,af'
        ld (m_sx),ix
        ld (m_sy),iy
        ld bc,#7FC7
        out (c),c
        ld a,(e1_et)
        or a
        ds 5
        rst #08
        jr nz,m_x104
        ld a,1
        ld (muet),a
        jr m_x105
m_x104:
        ds 8
m_x105:
        ld a,(etape)
        or a
        jp nz,m_x106
        ld h,#3C
        ld a,(m_deb)
        ld b,a
        ld (m_debj),a
        ld a,(m_fin)
        ld c,a
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        xor #80
        ld l,a
        ld (m_fin),a
        ld (hl),b
        ld l,c
        ld (hl),b
        jp m_x107
m_x106:
        dec a
        jp nz,m_x108
        ld a,(m_deb)
        ld (m_debj),a
        ld a,(demi)
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        dec a
        and 2
        ld (etape),a
        xor a
        ld (premiere),a
        ld a,(demi)
        neg
        and 10
        ld (dcad),a
        ld a,#7E
        ld (m_h0),a
        ld (m_h1),a
        rst #08
        ld (m_h2),a
        ld (m_h3),a
        ld (m_h4),a
        ld (m_h5),a
        ld (m_h6),a
        ld (m_h7),a
        ld (m_h8),a
        ld (m_h9),a
        ds 3
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (m_h10),a
        ld (m_h11),a
        ld (m_h12),a
        ld (m_h13),a
        ld (m_h14),a
        ld (m_h15),a
        ld (m_h16),a
        ld (m_h17),a
        ds 2
        rst #08
        ld (m_h18),a
        ld (m_h19),a
        ld (m_h20),a
        ld (m_h21),a
        ld (m_h22),a
        ld (m_h23),a
        ld (m_h24),a
        ld (m_h25),a
        ds 3
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (m_h26),a
        ld (m_h27),a
        ld (m_h28),a
        ld (m_h29),a
        ld (m_h30),a
        ld (m_h31),a
        ld (m_h32),a
        ld (m_h33),a
        ds 2
        rst #08
        ld (m_h34),a
        ld (m_h36),a
        ld (m_h37),a
        ld (m_h38),a
        ld (m_h39),a
        ld (m_h40),a
        ld (m_h41),a
        ld (m_h42),a
        ds 3
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (m_h43),a
        ld (m_h44),a
        ld (m_h51),a
        ld (m_h52),a
        ld bc,#7FC0
        out (c),c
        ld (m_h45),a
        ld (m_h46),a
        ds 3
        rst #08
        ld (m_h47),a
        ld (m_h48),a
        ld (m_h49),a
        ld (m_h50),a
        ld bc,#7FC7
        out (c),c
        jp m_x109
m_x108:
        xor a
        ld (etape),a
        ld h,#3C
        ld a,(m_deb)
        ld b,a
        ds 1
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(m_fin)
        xor #80
        ld l,a
        ld (m_fin),a
        ld (hl),b
        ld a,(m_debj)
        ld (m_r1+1),a
        ld a,b
        ld (m_debj),a
        ld (m_r4+1),a
        ld a,(m_fe+1)
        ds 1
        rst #08
        neg
        ld (m_r2+1),a
        ld (m_r3+1),a
        ds 25
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 5
        exx
        ld a,l
        exx
m_r1:
        sub 0
        add a,a
m_r2:
        cp 0
        jr c,m_x110
m_r3:
        sub 0
        jr m_x111
m_x110:
        ds 4
m_x111:
m_r4:
        add a,0
        exx
        ld l,a
        exx
        ld a,#6E
        ld (m_impair),a
        ld a,#6E
        ds 1
        rst #08
        ld (m_h0),a
        ld (m_h1),a
        ld (m_h2),a
        ld (m_h3),a
        ld (m_h4),a
        ld (m_h5),a
        ld (m_h6),a
        ld (m_h7),a
        ds 3
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (m_h8),a
        ld (m_h9),a
        ld (m_h10),a
        ld (m_h11),a
        ld (m_h12),a
        ld (m_h13),a
        ld (m_h14),a
        ld (m_h15),a
        ds 2
        rst #08
        ld (m_h16),a
        ld (m_h17),a
        ld (m_h18),a
        ld (m_h19),a
        ld (m_h20),a
        ld (m_h21),a
        ld (m_h22),a
        ld (m_h23),a
        ds 3
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (m_h24),a
        ld (m_h25),a
        ld (m_h26),a
        ld (m_h27),a
        ld (m_h28),a
        ld (m_h29),a
        ld (m_h30),a
        ld (m_h31),a
        ds 2
        rst #08
        ld (m_h32),a
        ld (m_h33),a
        ld (m_h34),a
        ld (m_h35),a
        ld (m_h36),a
        ld (m_h37),a
        ld (m_h38),a
        ld (m_h39),a
        ds 3
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (m_h40),a
        ld (m_h41),a
        ld (m_h42),a
        ld (m_h43),a
        ld (m_h44),a
        ld (m_h51),a
        ld (m_h52),a
        ld bc,#7FC0
        ds 3
        rst #08
        out (c),c
        ld (m_h45),a
        ld (m_h46),a
        ld (m_h47),a
        ld (m_h48),a
        ld (m_h49),a
        ld (m_h50),a
        ld bc,#7FC7
        out (c),c
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 34
        rst #08
        ds 26
m_x109:
        ds 9
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 15
m_x107:
        ds 19
        rst #08
        ds 5
        jp m_ecran
m_alarme1:
        exx
m_h36:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld sp,#C000
        ds 34
        jp m_echange
m_alarme2:
        ds 3
        jp m_echange
m_depart:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,#7E
        ld (m_impair),a
        ld (m_h35),a
        ld (m_h37),a
        ds 26
        exx
m_h37:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        exx
m_dep1:
        ld l,0
        exx
        ld hl,m_flt
        ld (m_suite+1),hl
m_dep2:
        ld hl,#3C00
m_dep3:
        ld (hl),0
        ld a,l
        ld (m_fin),a
        ds 14
        jp m_flt
m_touche:
        ld a,1
        ld (po_ev),a
        ld ix,#3F00
        bit 5,d
        jp nz,m_x112
        ld a,d
        and 1
        dec a
        rst #08
        ld l,a
        nop
        nop
m_x113:
        ld a,(ix+0)
        xor e
        and l
        ld b,a
        ld a,(ix+1)
        dec a
        and 254
        or b
        jp nz,m_x114
        ld (ix+1),3
        nop
        nop
        rst #20
        ld (ix+5),64
        ld (ix+2),0
        ld a,(ix+6)
        ld b,63
        cp b
        jr c,m_x115
        ld a,b
m_x115:
        add a,a
        add a,a
        ld (ix+3),a
        nop
        rst #08
        ld a,(ctl+7)
        srl a
        ld b,a
        ld a,(s_rel)
        add a,32
        sub b
        ld b,33
        cp b
        jr nc,m_x116
        ld a,b
m_x116:
        ld (ix+4),a
        jr $+2
        jr $+2
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        inc hl
        dec hl
        rst #38
m_x114:
        ld a,ixl
        add a,32
        ld ixl,a
        cp 96
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jp nz,m_x113
        jp m_x117
m_x112:
        ld c,0
        nop
        nop
        rst #08
        ld hl,0
m_x118:
        ld a,(ix+8)
        cp 63
        jr nc,m_x119
        inc a
m_x119:
        ld (ix+8),a
        ld b,a
        ld a,(ix+1)
        or h
        ld h,a
        ld a,(ix+1)
        rst #20
        or a
        jr nz,m_x120
        set 7,b
        jr m_x121
m_x120:
        ds 4
m_x121:
        cp 3
        jr nz,m_x122
        set 6,b
        jr m_x123
m_x122:
        ds 4
m_x123:
        ld a,(ix+0)
        cp e
        jr nz,m_x124
        ld b,255
        jr m_x125
m_x124:
        ds 4
m_x125:
        ld a,b
        rst #08
        cp c
        jr c,m_x126
        ld c,a
        ld a,ixl
        ld l,a
        jr m_x127
m_x126:
        ds 6
m_x127:
        ld a,ixl
        add a,32
        ld ixl,a
        cp 96
        nop
        ex (sp),hl
        ex (sp),hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jp nz,m_x118
        ld a,l
        ld ixl,a
        ld a,h
        or a
        jr nz,m_x128
        ld (f_ph),a
        ld (f_ph+1),a
        jr m_x129
m_x128:
        ds 10
m_x129:
        ld a,(s_lforet)
        or a
        nop
        inc hl
        dec hl
        rst #20
        jr z,m_x130
        xor a
        ld (l_ph),a
        ld (l_ph+1),a
        jr m_x131
m_x130:
        ds 11
m_x131:
        ld (ix+0),e
        ld (ix+1),1
        ld (ix+5),64
        rst #08
        ld l,(ix+6)
        ld h,#4C
        ld a,(hl)
        ld (ix+3),a
        xor a
        ld (ix+2),a
        ld (ix+8),a
        ld (ix+9),a
        nop
        rst #20
        ld (ix+10),a
        ld (ix+11),a
        ld (ix+12),a
        ld (ix+13),a
        ld (ix+14),a
        ld h,#4D
        ld l,e
        ld a,(hl)
        nop
        rst #08
        cp 36
        jr nc,m_x132
        add a,12
        jr m_x133
m_x132:
        ds 4
m_x133:
        ld (ix+16),a
        ld a,(s_transp)
        add a,e
        ld l,a
        ld a,(hl)
        ld (ix+15),a
        ld a,(ctl+6)
        rst #20
        srl a
        ld b,a
        ld a,(s_att)
        add a,32
        sub b
        ld b,33
        cp b
        jr nc,m_x134
        ld a,b
m_x134:
        ld (ix+4),a
        ld a,d
        and 31
        ld b,a
        ld a,31
        sub b
        ld d,a
        nop
        nop
        rst #08
        ld a,(s_vamp)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld hl,s_vol
        add a,(hl)
        ld (ix+7),a
        jr $+2
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        jr $+2
m_x117:
        ret
m_poly:
        ld a,(poly)
        or a
        jp nz,m_x135
        ld (e1_et),a
        ld (etape),a
        ld (porte),a
        ld (neuve),a
        ld (premiere),a
        rst #20
        ld (touche),a
        ld (muet),a
        ld (po_lu),a
        ld (ev_midi+1),a
        dec a
        ld (poly),a
        ld (po_r6),a
        ld (po_r7),a
        nop
        nop
        rst #08
        ld (po_ev),a
        ld a,219
        ld (m_fe+1),a
        ld a,15
        ld (m_ayr+1),a
        ld (m_tor+1),a
        ld a,#E6
        ld (m_fr1+1),a
        ld (m_fr2+1),a
        nop
        rst #20
        ld d,0
        ld c,8
        nop
        push hl
        pop hl
        rst #38
        rst #08
        jr $+2
        rst #38
        call m_ay
        inc c
        nop
        rst #38
        call m_ay
        inc c
        nop
        rst #38
        call m_ay
        ld a,128
        ld (#3C7F),a
        xor a
        ld (#3CFF),a
        ld ix,#3F00
        ld de,#0801
        ld c,0
m_x136:
        ld (ix+23),c
        ld (ix+24),e
        rst #20
        ld (ix+25),d
        ld a,#FF
        ld (ix+0),a
        ld (ix+18),a
        ld (ix+19),a
        ld (ix+20),a
        inc hl
        dec hl
        rst #08
        ld (ix+21),a
        inc a
        ld (ix+1),a
        ld (ix+8),a
        ld (ix+7),a
        ld (ix+6),64
        inc c
        sla e
        nop
        rst #20
        sla d
        ld a,ixl
        add a,32
        ld ixl,a
        cp 96
        nop
        nop
        rst #38
        rst #08
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        jp nz,m_x136
        exx
        ld a,l
        exx
        ld (po_t),a
m_passage:
        jr $+2
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        inc hl
        dec hl
        push hl
        pop hl
m_x135:
        ld a,(ev_tout)
        or a
        jp z,m_x137
        xor a
        ld (ev_tout),a
        ld d,65
        nop
        inc hl
        dec hl
        rst #20
        push hl
        pop hl
        call m_touche
        jr $+2
        push hl
        pop hl
m_x137:
        ld de,(ev_touche)
        ld a,d
        or a
        jp z,m_x138
        xor a
        rst #20
        ld (ev_touche+1),a
        jr $+2
        call m_touche
        nop
        nop
        rst #38
m_x138:
        nop
        rst #20
        ld de,(ev_midi)
        ld a,d
        or a
        jp z,m_x139
        xor a
        ld (ev_midi+1),a
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        push hl
        pop hl
        call m_touche
        jr $+2
        rst #38
        rst #20
        inc hl
        dec hl
        push hl
        pop hl
m_x139:
        ld a,(po_lu)
        or a
        jp z,m_x140
        xor a
        ld (po_lu),a
        ld hl,po_file
        inc (hl)
        nop
        rst #08
        ld a,(hl)
        cp 6
        jp nc,m_x141
        push hl
        pop hl
        rst #38
        jp m_echange
m_x141:
        nop
        inc hl
        dec hl
        rst #38
        rst #20
        rst #38
m_x140:
        xor a
        ld (po_file),a
        ld a,(po_ev)
        or a
        nop
        nop
        rst #08
        jp nz,m_x142
        ld a,(muet)
        or a
        inc hl
        dec hl
        rst #38
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        inc hl
        dec hl
        jp nz,m_ecran
        inc hl
        dec hl
        rst #38
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
m_x142:
        exx
        ld a,l
        exx
        ld b,a
        ld hl,po_t
        sub (hl)
        ld c,a
        ld a,(m_impair)
        cp #7E
        ld a,c
        jr z,m_x143
        srl a
        jr m_x144
m_x143:
        ds 4
m_x144:
        ld c,a
        jr $+2
        rst #20
        ld a,(po_ev)
        or a
        ld a,c
        jr z,m_x145
        or 32
        jr m_x146
m_x145:
        ds 4
m_x146:
        cp 32
        jp nc,m_x147
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_x147:
        ld a,b
        ld (po_t),a
        ld a,c
        srl a
        ld b,95
        jr $+2
        rst #08
        cp b
        jr c,m_x148
        ld a,b
m_x148:
        add a,#A0
        ld l,a
        ld h,#B0
        ld a,(hl)
        ld (po_logt),a
        ld c,a
        xor a
        ld (po_ev),a
        ld a,(veille)
        cp 11
        inc hl
        dec hl
        rst #20
        jr c,m_x149
        sub 8
        jr m_x150
m_x149:
        ds 4
m_x150:
        ld (veille),a
m_passe:
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        push hl
        pop hl
        call m_lfos
        ld a,(lfo)
        ld d,a
        jr $+2
        rst #20
        ld a,(vibp)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        sra a
        sra a
        sra a
        ld b,a
        ld a,(ctl)
        sub 128
        rst #08
        sra a
        sra a
        add a,b
        ld (po_h),a
        ld a,(lfo)
        ld d,a
        ld a,(s_trem)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        nop
        rst #20
        sub (hl)
        sra a
        ld b,a
        ld a,e
        sub b
        ld hl,att_vol
        add a,(hl)
        ld (po_base),a
        ld a,#38
        ld (po_mix),a
        ld ix,#3F00
m_x151:
        ld a,(ix+1)
        rst #08
        or a
        jp z,m_x152
        cp 2
        jr nz,m_x153
        ld a,(s_dec)
        ld (ix+4),a
        ld a,(s_sus)
        ld (ix+5),a
        jr m_x154
m_x153:
        ds 20
m_x154:
        nop
        nop
        rst #20
        ld a,(po_logt)
        ld c,a
        ld a,(ix+4)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld l,(ix+2)
        ld h,(ix+3)
        nop
        nop
        rst #08
        add hl,de
        sbc a,a
        ld b,a
        or a
        jr z,m_x155
        ld hl,#FFFF
        jr m_x156
m_x155:
        ds 5
m_x156:
        ld a,(ix+5)
        cp 63
        ccf
        sbc a,a
        and b
        jp z,m_x157
        inc hl
        dec hl
        rst #20
        ld a,(ix+1)
        dec a
        ld b,0
        jr nz,m_x158
        ld b,2
        ld hl,0
        jr m_x159
m_x158:
        ds 7
m_x159:
        ld (ix+1),b
        nop
        push hl
        pop hl
        rst #08
        nop
        push hl
        pop hl
        rst #38
m_x157:
        inc hl
        dec hl
        rst #20
        ld (ix+2),l
        ld (ix+3),h
        ld l,h
        ld h,#44
        ld a,(ix+1)
        dec a
        jr nz,m_x160
        ld h,#43
        jr m_x161
m_x160:
        ds 4
m_x161:
        ld b,(hl)
        jr $+2
        rst #08
        ld a,(ix+5)
        cp b
        jr c,m_x162
        ld a,b
m_x162:
        ld (ix+6),a
        ld a,(s_abase)
        or a
        ld a,(ix+15)
        jp z,m_x163
        ld a,(s_amax)
        rst #20
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld l,(ix+9)
        ld h,(ix+10)
        add hl,de
        ld (ix+9),l
        inc hl
        dec hl
        rst #08
        ld (ix+10),h
        ld a,h
        rlca
        rlca
        and 3
        ld l,a
        ld a,(s_abase)
        add a,a
        add a,a
        add a,l
        add a,#80
        ld l,a
        ld h,#B0
        ld a,(hl)
        add a,(ix+15)
        nop
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        push hl
        pop hl
        rst #38
m_x163:
        ld l,a
        ld h,0
        nop
        rst #20
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ld a,(s_bbase)
        or a
        jp z,m_x164
        push hl
        ld a,(s_bmax)
        add a,c
        ld l,a
        nop
        rst #08
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld l,(ix+11)
        ld h,(ix+12)
        add hl,de
        jr nc,m_x165
        ld hl,#FFFF
        jr m_x166
m_x165:
        ds 5
m_x166:
        jr $+2
        rst #20
        ld (ix+11),l
        ld (ix+12),h
        ld l,h
        ld h,#45
        ld d,(hl)
        ld a,(s_bbase)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        rst #08
        sub (hl)
        ld l,a
        add a,a
        sbc a,a
        ld h,a
        add hl,hl
        add hl,hl
        add hl,hl
        pop de
        add hl,de
        jr $+2
        push hl
        pop hl
        rst #20
        nop
        rst #38
m_x164:
        ld a,(s_phase)
        bit 0,(ix+23)
        nop
        rst #08
        jr z,m_x167
        xor a
m_x167:
        bit 1,(ix+23)
        jr nz,m_x168
        neg
        jr m_x169
m_x168:
        ds 4
m_x169:
        ld e,a
        ld a,(po_h)
        add a,e
        ld e,a
        add a,a
        sbc a,a
        ld d,a
        add hl,de
        ld a,l
        nop
        rst #20
        xor (ix+17)
        ld b,a
        ld a,h
        xor (ix+18)
        or b
        jp z,m_x170
        ld (ix+17),l
        ld (ix+18),h
        ld de,-16*24
        nop
        nop
        rst #08
        add hl,de
        bit 7,h
        jr z,m_x171
        ld hl,0
        jr m_x172
m_x171:
        ds 5
m_x172:
        ld a,h
        cp 6
        jr c,m_x173
        ld hl,1535
        jr m_x174
m_x173:
        ds 5
m_x174:
        ld b,0
        ld a,h
        cp 3
        nop
        nop
        rst #20
        jr c,m_x175
        sub 3
        ld h,a
        set 2,b
        jr m_x176
m_x175:
        ds 7
m_x176:
        ld de,-384
        add hl,de
        jr nc,m_x177
        set 1,b
        ds 1
        jr m_x178
m_x177:
        or a
        sbc hl,de
m_x178:
        ld de,-192
        add hl,de
        nop
        rst #08
        jr nc,m_x179
        set 0,b
        ds 1
        jr m_x180
m_x179:
        or a
        sbc hl,de
m_x180:
        add hl,hl
        ld de,#AF00
        add hl,de
        ld e,(hl)
        inc hl
        ld d,(hl)
        ex de,hl
        bit 2,b
        nop
        inc hl
        dec hl
        rst #20
        jr z,m_x181
        srl h
        rr l
        srl h
        rr l
        srl h
        rr l
        srl h
        rr l
        jr m_x182
m_x181:
        ds 18
m_x182:
        bit 1,b
        nop
        push hl
        pop hl
        rst #08
        jr z,m_x183
        srl h
        rr l
        srl h
        rr l
        jr m_x184
m_x183:
        ds 10
m_x184:
        bit 0,b
        jr z,m_x185
        srl h
        rr l
        jr m_x186
m_x185:
        ds 6
m_x186:
        ld de,8
        add hl,de
        nop
        rst #20
        srl h
        rr l
        srl h
        rr l
        srl h
        rr l
        srl h
        rr l
        ld a,l
        cp (ix+19)
        jp z,m_x187
        ld (ix+19),a
        ld d,a
        rst #08
        ld a,(ix+23)
        add a,a
        ld c,a
        jr $+2
        ex (sp),hl
        ex (sp),hl
        call m_ay
        inc hl
        dec hl
        push hl
        pop hl
        rst #38
        rst #20
        jr $+2
        jr $+2
        rst #38
m_x187:
        ld a,h
        cp (ix+20)
        rst #08
        jp z,m_x188
        ld (ix+20),a
        ld d,a
        ld a,(ix+23)
        add a,a
        inc a
        ld c,a
        nop
        inc hl
        dec hl
        call m_ay
        nop
        nop
m_x188:
        nop
        nop
        push hl
        pop hl
        rst #38
        rst #20
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x170:
        ld a,(s_bruit)
        or a
        jp z,m_x189
        ld a,(po_logt)
        ld c,a
        nop
        nop
        rst #08
        ld a,(s_brd)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld l,(ix+13)
        ld h,(ix+14)
        add hl,de
        nop
        inc hl
        dec hl
        rst #20
        jr nc,m_x190
        ld hl,#FFFF
        jr m_x191
m_x190:
        ds 5
m_x191:
        ld (ix+13),l
        ld (ix+14),h
        ld a,h
        and l
        inc a
        jp z,m_x192
        ld a,(ix+25)
        cpl
        nop
        rst #08
        ld hl,po_mix
        and (hl)
        ld b,a
        or (ix+24)
        ld (hl),a
        ld a,(s_bruit)
        dec a
        jr nz,m_x193
        ld (hl),b
        jr m_x194
m_x193:
        ds 4
m_x194:
        jr $+2
        jr $+2
        rst #20
        nop
        inc hl
        dec hl
        rst #38
m_x192:
m_x189:
        push hl
        pop hl
        rst #08
        inc hl
        dec hl
m_x152:
        ld a,(ix+1)
        or a
        ld a,(ix+6)
        jr nz,m_x195
        ld a,64
        jr m_x196
m_x195:
        ds 4
m_x196:
        ld (ix+6),a
        inc hl
        dec hl
        rst #20
        add a,(ix+7)
        ld hl,po_base
        add a,(hl)
        ld b,63
        cp b
        jr c,m_x197
        ld a,b
m_x197:
        srl a
        srl a
        neg
        add a,15
        ld (ix+22),a
        ld a,ixl
        rst #08
        add a,32
        ld ixl,a
        cp 96
        jr $+2
        jr $+2
        rst #38
        rst #20
        inc hl
        dec hl
        rst #38
        jp nz,m_x151
        ld a,(s_brp)
        nop
        rst #08
        ld hl,po_r6
        cp (hl)
        jp z,m_x198
        ld (hl),a
        ld d,a
        ld c,6
        nop
        nop
        push hl
        pop hl
        call m_ay
        push hl
        pop hl
m_x198:
        ld a,(po_mix)
        ld hl,po_r7
        cp (hl)
        jp z,m_x199
        ld (hl),a
        ld d,a
        ld c,7
        jr $+2
        jr $+2
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        rst #38
        call m_ay
        rst #38
m_x199:
        ld ix,#3F00
m_x200:
        ld a,(ix+22)
        nop
        nop
        rst #20
        cp (ix+21)
        jp z,m_x201
        ld (ix+21),a
        ld d,a
        ld a,(ix+23)
        add a,8
        ld c,a
        nop
        nop
        push hl
        pop hl
        rst #08
        jr $+2
        rst #38
        call m_ay
        inc hl
        dec hl
        push hl
        pop hl
        rst #38
        rst #20
        nop
        push hl
        pop hl
m_x201:
        ld a,ixl
        add a,32
        ld ixl,a
        cp 96
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        rst #38
        jp nz,m_x200
m_montre:
        ld a,(16128+6)
        jr $+2
        rst #20
        ld (e1_att),a
        ld b,63
        ld a,(16160+6)
        cp b
        jr c,m_x202
        ld a,b
m_x202:
        ld c,a
        ld a,b
        sub c
        ld (e2),a
        ld a,(16192+6)
        cp b
        jr c,m_x203
        ld a,b
m_x203:
        add a,a
        ld c,a
        rst #08
        ld a,b
        sub c
        ld (lfo),a
        ld a,(16128+1)
        dec a
        cp 2
        sbc a,a
        ld hl,16128+16
        and (hl)
        ld (cible_n),a
        ld b,a
        ld a,(16160+1)
        dec a
        cp 2
        rst #20
        sbc a,a
        ld hl,16160+16
        and (hl)
        cp b
        jr nz,m_x204
        xor a
m_x204:
        ld (cible_n+1),a
        ld c,a
        ld a,(16192+1)
        dec a
        cp 2
        sbc a,a
        ld hl,16192+16
        and (hl)
        cp b
        nop
        nop
        rst #08
        jr nz,m_x205
        xor a
m_x205:
        cp c
        jr nz,m_x206
        xor a
m_x206:
        ld (cible_n+2),a
        ld a,(16128+1)
        ld hl,16160+1
        or (hl)
        ld hl,16192+1
        or (hl)
        cp 1
        sbc a,a
        and 1
        nop
        rst #20
        ld (muet),a
        nop
        push hl
        pop hl
        rst #38
        rst #08
        nop
        inc hl
        dec hl
        jp m_ecran
m_ecran:
        ld bc,#7FC0
        out (c),c
        ds 20
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 4
        jp m_fen
m_g_notes:
        db #06,#06,#07,#07,#07,#08,#08,#09,#09,#0A,#0A,#0B,#06,#06,#07,#07,#07,#08,#08,#09,#09,#0A,#0A,#0B,#06,#06,#07,#07,#07,#08,#08,#09
        db #09,#0A,#0A,#0B,#06,#06,#07,#07,#07,#08,#08,#09,#09,#0A,#0A,#0B,#0C,#0C,#0D,#0E,#0F,#10,#10,#11,#12,#14,#15,#16,#17,#19,#1A,#1C
        db #1D,#1F,#21,#23,#25,#27,#29,#2C,#2F,#31,#34,#37,#3B,#3E,#42,#23,#25,#27,#29,#2C,#2F,#31,#34,#37,#3B,#3E,#42,#23,#25,#27,#29,#2C
        db #2F,#31,#34,#37,#3B,#3E,#42,#23,#25,#27,#29,#2C,#2F,#31,#34,#37,#3B,#3E,#42,#23,#25,#27,#29,#2C,#2F,#31,#34,#37,#3B,#3E,#42,#23
m_c_rien:
        nop
        push hl
        pop hl
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_c_octave:
        ld a,b
        neg
        ld b,a
        add a,a
        add a,b
        add a,a
        add a,a
        ld hl,octave
        add a,(hl)
        ld e,a
        add a,24
        cp 49
        jr nc,m_x474
        ld (hl),e
        jr m_x475
m_x474:
        ds 4
m_x475:
        ld a,1
        rst #08
        ld (ev_tout),a
        jr $+2
        push hl
        pop hl
        rst #38
        jp m_echange
m_c_silence:
        xor a
        ld (porte),a
        ld (touche),a
        inc a
        ld (ev_tout),a
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_c_page:
        ld a,c
        sub 16
        cp 6
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nc,m_c_rien
        ld hl,vue
        cp (hl)
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_c_rien
        nop
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_c_vue
m_c_suivante:
        ld a,(vue)
        inc a
        cp 6
        jr c,m_x476
        xor a
m_x476:
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_c_vue
m_c_fermer:
        xor a
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_c_vue
m_c_regler:
        ld a,1
        jr $+2
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_c_vue
m_c_vue:
        ld hl,vue
        ld b,(hl)
        ld (hl),a
        ld c,a
        ld e,0
        or a
        jr z,m_x477
        inc e
m_x477:
        cp 5
        jr nz,m_x478
        ld e,4
        jr m_x479
m_x478:
        ds 4
m_x479:
        ld a,e
        jr $+2
        rst #08
        ld (mode),a
        xor a
        ld (message),a
        ld (curseur),a
        dec e
        jp nz,m_x480
        ld a,c
        dec a
        ld (ed_page),a
        ld a,1
        ld (sel),a
        nop
        nop
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x480:
        ld a,(son)
        cp 112
        jp c,m_x481
        and 15
        jr $+2
        rst #20
        ld (place),a
        nop
        push hl
        pop hl
        rst #38
        rst #08
        push hl
        pop hl
        rst #38
m_x481:
        ld a,b
        dec a
        cp 4
        sbc a,a
        rst #20
        ld d,a
        ld a,c
        dec a
        cp 4
        sbc a,a
        and d
        nop
        inc hl
        dec hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_c_tout
        ld a,(aff_poly)
        or a
        ld a,11
        jr z,m_x482
        xor a
m_x482:
        ld hl,ef_n
        ld b,(hl)
        cp b
        jr nc,m_x483
        ld a,b
m_x483:
        ld (hl),a
        or a
        ld a,1<<1|1<<5
        jr z,m_x484
        inc a
m_x484:
        rst #08
        ld hl,sale
        or (hl)
        ld (hl),a
        nop
        inc hl
        dec hl
        rst #38
        rst #20
        nop
        jp m_c_rangees
m_c_rangees:
        ld hl,sale+1
        ld a,#FF
        ld (hl),a
        inc hl
        ld (hl),a
        inc hl
        ld a,3
        or (hl)
        ld (hl),a
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_c_courbes
m_c_tout:
        ld a,38
        ld (ef_n),a
        ld (ef_tout),a
        ld hl,#FFFF
        ld (sale),hl
        ld hl,#7FF
        ld (sale+2),hl
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_c_courbes
m_c_son:
        ld hl,ctl+2
        ld a,(hl)
        ld c,a
        add a,b
        xor c
        and 15
        xor c
        ld (hl),a
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_c_banque:
        ld a,b
        add a,a
        add a,a
        add a,a
        add a,a
        ld hl,ctl+2
        add a,(hl)
        and 127
        ld (hl),a
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_c_finir:
        ld a,3
        ld (mode),a
        ld hl,sale
        set 7,(hl)
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_c_rester:
        xor a
        ld (mode),a
        ld hl,sale
        set 7,(hl)
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_d_place:
        ld a,(place)
        ld e,a
        add a,b
        and 15
        ld (place),a
        inc a
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_marque
        ld a,e
        inc a
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_marque
        ld hl,sale+3
        set 26-24,(hl)
        nop
        push hl
        pop hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_d_nom:
        ld a,2
        ld (mode),a
        ld (vierge),a
        xor a
        ld (curseur),a
        ld hl,sale
        set 7,(hl)
        ld hl,sale+3
        nop
        nop
        rst #08
        set 26-24,(hl)
        jr $+2
        push hl
        pop hl
        rst #38
        jp m_echange
m_d_garder:
        ld a,1
        ld (enreg),a
        ld (message),a
        ld hl,sale+3
        set 26-24,(hl)
        jr $+2
        push hl
        pop hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_n_curseur:
        ld a,(curseur)
        add a,b
        cp 10
        jr nc,m_x526
        ld (curseur),a
        jr m_x527
m_x526:
        ds 6
m_x527:
        inc hl
        dec hl
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_n_montre
m_n_effacer:
        ld a,(curseur)
        or a
        jr z,m_x528
        dec a
m_x528:
        ld (curseur),a
        ld e,a
        ld d,0
        ld hl,s_nom
        add hl,de
        ld (hl),d
        ld a,1
        nop
        nop
        rst #08
        ld (modif),a
        nop
        push hl
        pop hl
        rst #38
        rst #20
        nop
        jp m_n_montre
m_n_espace:
        xor a
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_n_ecrire
m_n_chiffre:
        ld a,c
        sub 15-1
        nop
        inc hl
        dec hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_n_ecrire
m_n_ecrire:
        ld c,a
        ld a,(vierge)
        or a
        jp z,m_x529
        ld hl,s_nom
        xor a
        ld (hl),a
        inc hl
        ld (hl),a
        inc hl
        ld (hl),a
        inc hl
        ld (hl),a
        rst #08
        inc hl
        ld (hl),a
        inc hl
        ld (hl),a
        inc hl
        ld (hl),a
        inc hl
        ld (hl),a
        inc hl
        ld (hl),a
        inc hl
        ld (hl),a
        inc hl
        nop
        inc hl
        dec hl
        rst #20
        nop
        ex (sp),hl
        ex (sp),hl
m_x529:
        ld a,(curseur)
        ld e,a
        ld d,0
        ld hl,s_nom
        add hl,de
        ld (hl),c
        cp 9
        nop
        rst #08
        jr nc,m_x530
        inc a
m_x530:
        ld (curseur),a
        ld a,1
        ld (modif),a
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        jp m_n_montre
m_n_montre:
        xor a
        ld (vierge),a
        ld hl,sale
        set 2,(hl)
        ld hl,sale+3
        set 26-24,(hl)
        nop
        push hl
        pop hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_n_finir:
        ld a,4
        ld (mode),a
        ld hl,sale
        set 7,(hl)
        ld hl,sale+3
        set 26-24,(hl)
        push hl
        pop hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_c_rentre:
        ld bc,#7FC7
        out (c),c
        nop
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_fin_bas:
        assert $ <= #1F00
        org #1F00

; --- les variables ------------------------------------------------------------------
ctl:                            ; les réglages du clavier MIDI, dans l'ordre des messages
        db 128,0,0,127,64,64,64,64,0,0,0,0,0,0,0,0
lien_ok:  db 0                  ; 1 : le Pro Micro a répondu
echecs:   db 0
rate:     db 0                  ; 1 : le dernier message était faux
veille:   db 3                  ; lignes avant le prochain appel à l'aveugle
coup:     db 0                  ; compteur de notes du Pro Micro
porte:    db 0                  ; 128 : une touche est enfoncée
note:     db 60
velo:     db 24
neuve:    db 0                  ; 1 : une note à lancer
son:      db #FF
maj:      db 0                  ; 1 : les réglages du son ont changé
edite:    db 0                  ; 1 :   dans l'éditeur
etape:    db 0                  ; 0 : suite ; 1 : première onde d'une note ; 2 : deuxième
muet:     db 1                  ; 1 : l'onde qui joue est muette
demi:     db 0                  ; 1 : note à mi-cadence
liee:     db 0
nf:       db 60
premiere: db 0                  ; 8 pendant le calcul d'une première onde
dcad:     db 0                  ; ce que la mi-cadence ajoute à la coupure
cible:    dw 60*512
haut:     dw 60*512
p_table:  dw 0
entree:   dw 0
per:      dw 0
logt:     db 20
att_note: db 0                  ; atténuation : force de frappe, volume du clavier
att_vol:  db 0
coupe_n:  db 0                  ; coupure : la note, le bouton du clavier
coupe_m:  db 0
reson_p:  dw #4E00              ; la résonance demandée (table)
bornes:   dw 0                  ; hauteurs de la table choisie
n_abase:  db 0                  ; position des images, selon la note
n_bbase:  db 0
e1_et:    db 0                  ; 0 : éteint ; 1 : attaque ; 2 : déclin et maintien ; 3 : relâche
e1_ph:    dw 0
e1_vit:   db 0
e1_max:   db 64
e1_att:   db 64
e2_et:    db 0
e2_ph:    dw 0
e2_vit:   db 0
e2_cible: db 0
e2_ecart: db 0
e2:       db 0
l_ph:     dw 0
f_ph:     dw 0
lfo:      db 0
mol:      db 0                  ; molette de modulation, 0 à 63
vibp:     db 0                  ; profondeur du vibrato
derive:   dw 0
br_ph:    dw 0
ecart:    dw 0
tmp:      db 0
tmp_h:    dw 0
e_ay:     db #FF,#FF,#FF,#FF    ; ce que la puce a reçu : R0, R1, R8, R10
v_note:   db 60                 ; pour l'écran
m_fin:    db 127                ; dernière case de l'onde qui joue
m_deb:    db 0                  ; première case de l'onde calculée
m_debj:   db 0                  ; première case de l'onde qui joue
m_err:    db 0
m_sx:     dw 0
m_sy:     dw 0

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

; --- l'écran et le clavier (tools/gen_ecran.py, tools/gen_fenetre.py) ------------------
rang:     db 0
touche:   db 0                  ; la note tenue sur le clavier du CPC
octave:   db 0
cible_n:  db 0,0,0              ; les touches du piano à allumer,
aff_n:    db 0,0,0              ;   celles qui le sont
aff_lien: db 0                  ; le voyant MIDI affiché
ev_touche: dw 0                 ; accords : une touche du CPC (force, note),
ev_tout:  db 0                  ;   ou tout relâcher
; --- les courbes
gr_x:     db 0                  ; celle qu'on trace : la prochaine colonne (0 : aucune),
gr_d:     db 0                  ;   ce qu'il faut ajouter pour trouver sa place dans les listes,
gr_fin:   db 0                  ;   la fin,
gr_c:     db 0                  ;   l'encre,
gr_2:     db 0                  ;   et combien de jaunes viendront ensuite
gr_debut: dw #B300              ; les courbes de cette vue,
gr_l:     dw #B300              ;   la prochaine,
gr_f:     dw 0                  ;   et la fiche de celle-ci
gr_b:     db 10                 ; les paires de tranches d'un passage,
gr_mod:   db 0                  ; 1 : cette vue montre une modulation, colonne par colonne,
gr_k:     db 0                  ;   arrivée là,
gr_dir:   db 0                  ;   et c'est elle qu'on trace
gr_v:     db 0
gr_m:     db 0                  ; accords : la voix que le mélange ajoute
aff_a:    dw #FFFF              ; ce que montrent les courbes : la page et la banque des images (ou du LFO),
aff_b:    dw #FFFF
aff_f:    dw #FFFF              ;   le filtre,
aff_e:    dw #FFFF,#FFFF        ;   l'enveloppe,
aff_v:    dw #FFFF,#FFFF,#FFFF  ;   le pas et le volume des trois voix,
aff_m:    dw #FFFF              ;   leur mélange, à refaire si ce n'est pas 0,
aff_s:    dw #FFFF              ;   et la sortie : 0 si c'était au silence
; le son en cours (tools/sons.py)
s_banque:  db 0
s_apage:   db 0
s_abase:   db 0
s_amax:    db 0
s_bpage:   db 0
s_bbase:   db 0
s_bmax:    db 0
s_bsuit:   db 0
s_boct:    db 0
s_derive:  db 0
s_phase:   db 0
s_phlfo:   db 0
s_forme:   db 0
s_type:    db 0
s_q:       db 0
s_gain:    db 0
s_coupe:   db 0
s_cenv:    db 0
s_clfo:    db 0
s_cmol:    db 0
s_cvel:    db 0
s_csuivi:  db 0
s_plfo:    db 0
s_penv:    db 0
s_pmol:    db 0
s_psuivi:  db 0
s_vib:     db 0
s_vibmol:  db 0
s_trem:    db 0
s_att:     db 0
s_dec:     db 0
s_sus:     db 0
s_rel:     db 0
s_att2:    db 0
s_dec2:    db 0
s_sus2:    db 0
s_rel2:    db 0
s_lfov:    db 0
s_lfof:    db 0
s_lforet:  db 0
s_fondu:   db 0
s_vamp:    db 0
s_vol:     db 0
s_sub:     db 0
s_suboct:  db 0
s_bruit:   db 0
s_brp:     db 0
s_brd:     db 0
s_transp:  db 0
s_gliss:   db 0
s_legato:  db 0
s_nom:     ds 10
        assert $ <= #2000
        org #4000
m_marque:
        ld c,a
        and 7
        ld b,a
        ld a,1
        bit 0,b
        jr z,m_x255
        add a,a
m_x255:
        bit 1,b
        jr z,m_x256
        add a,a
        add a,a
        jr m_x257
m_x256:
        ds 4
m_x257:
        bit 2,b
        nop
        rst #08
        jr z,m_x258
        rlca
        rlca
        rlca
        rlca
        jr m_x259
m_x258:
        ds 6
m_x259:
        ld hl,sale+1
        bit 3,c
        jr z,m_x260
        inc hl
        jr m_x261
m_x260:
        ds 4
m_x261:
        bit 4,c
        nop
        push hl
        pop hl
        rst #20
        jr z,m_x262
        inc hl
        inc hl
        jr m_x263
m_x262:
        ds 6
m_x263:
        or (hl)
        ld (hl),a
        ret
m_code:
        ld c,a
        ld a,(aff_poly)
        add a,a
        add a,a
        ld hl,ed_page
        add a,(hl)
        add a,a
        ld b,a
        add a,a
        add a,a
        add a,a
        add a,b
        add a,c
        ld l,a
        ld h,#B1
        nop
        rst #08
        ld a,(hl)
        ret
m_fiche:
        dec a
        ld l,a
        ld h,0
        ld d,h
        ld e,l
        add hl,hl
        add hl,hl
        add hl,hl
        or a
        sbc hl,de
        ld de,FICHES
        rst #08
        add hl,de
        push hl
        pop ix
        ret
m_famille:
        ld a,(de)
        ld c,a
        push de
        ld hl,FAMILLES
        ld de,0
        ld b,11
m_x264:
        ld a,(s_banque)
        xor (hl)
        nop
        nop
        rst #08
        ld (tmp_n),a
        inc hl
        ld a,c
        cp (hl)
        sbc a,a
        push hl
        ld hl,tmp_n
        or (hl)
        pop hl
        jr nz,m_x265
        ld d,e
m_x265:
        inc hl
        inc hl
        inc hl
        rst #20
        inc e
        dec b
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        jp nz,m_x264
        ld b,d
        pop de
        ret
m_nomme:
        cp 24
        jr nc,m_x266
        add a,12
        jr m_x267
m_x266:
        ds 4
m_x267:
        cp 24
        jr nc,m_x268
        add a,12
        jr m_x269
m_x268:
        ds 4
m_x269:
        sub 24
        ld c,1
        nop
        rst #08
        cp 96
        jr c,m_x270
        sub 96
        ld c,1+8
        jr m_x271
m_x270:
        ds 6
m_x271:
        cp 48
        jr c,m_x272
        sub 48
        inc c
        inc c
        inc c
        inc c
        jr m_x273
m_x272:
        ds 8
m_x273:
        cp 24
        nop
        inc hl
        dec hl
        rst #20
        jr c,m_x274
        sub 24
        inc c
        inc c
        jr m_x275
m_x274:
        ds 6
m_x275:
        cp 12
        jr c,m_x276
        sub 12
        inc c
        jr m_x277
m_x276:
        ds 5
m_x277:
        add a,223
        ld l,a
        ld h,#B1
        ld a,(hl)
        ret
m_fen:
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        jp z,m_x278
        jr $+2
        push hl
        pop hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_x278:
m_fen1:
        ld hl,rang
        inc (hl)
        ld a,(gr_x)
        rst #08
        or a
        ld e,13
        jr z,m_x279
        ld e,24
        jr m_x280
m_x279:
        ds 4
m_x280:
        ld a,(muet)
        neg
        ld hl,rebond
        and (hl)
        sub e
        jp c,m_x281
        ld (hl),a
        jp m_x282
m_x281:
        ld (hl),0
        ld e,#40
        nop
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        rst #38
        call m_touches
        ld (#B350),a
        ld e,#41
        call m_touches
        ld (#B350+1),a
        ld e,#42
        call m_touches
        ld (#B350+2),a
m_t8:
        ld e,#48
        call m_touches
        ld (#B350+3),a
m_tx:
        ld e,#43
        call m_touches
        ld (#B350+4),a
        ld (#B350+5),a
        ld a,(m_tx+1)
        ld ixl,a
        ld ixh,a
        ld b,a
        rst #20
        ld a,(m_fe+1)
        cp 256-64
        sbc a,a
        cpl
        ld hl,lien_ok
        and (hl)
        jp nz,m_x283
        ld a,b
        add a,2
        cp #48
        jr c,m_x284
        sub 5
        jr m_x285
m_x284:
        ds 4
m_x285:
        ld ixh,a
        ld e,a
        rst #08
        nop
        rst #38
        call m_touches
        ld (#B350+5),a
        nop
        ex (sp),hl
        ex (sp),hl
        rst #20
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x283:
        ld a,ixl
        inc a
        cp #48
        jr nz,m_x286
        ld a,#43
        jr m_x287
m_x286:
        ds 4
m_x287:
        jr $+2
        rst #08
        ld (m_tx+1),a
        ld de,#B350
        ld hl,#B340
        ld a,(de)
        xor (hl)
        jr nz,m_x288
        inc e
        inc l
        ld a,(de)
        xor (hl)
        jr m_x289
m_x288:
        ds 8
m_x289:
        jr $+2
        jr $+2
        rst #20
        jr nz,m_x290
        inc e
        inc l
        ld a,(de)
        xor (hl)
        jr m_x291
m_x290:
        ds 8
m_x291:
        jr nz,m_x292
        inc e
        ld a,(m_t8+1)
        ld l,a
        ld a,(de)
        xor (hl)
        jr m_x293
m_x292:
        ds 12
m_x293:
        nop
        inc hl
        dec hl
        rst #08
        jr nz,m_x294
        inc e
        ld a,ixl
        ld l,a
        ld a,(de)
        xor (hl)
        jr m_x295
m_x294:
        ds 10
m_x295:
        jr nz,m_x296
        inc e
        ld a,ixh
        ld l,a
        ld a,(de)
        xor (hl)
        jr m_x297
m_x296:
        ds 10
m_x297:
        jp z,m_x298
        ld c,a
        nop
        rst #20
        ld a,40
        ld (rebond),a
        ld a,c
        neg
        and c
        ld b,a
        ld a,(hl)
        xor b
        ld (hl),a
        and b
        ld c,a
        ld e,0
        ld a,b
        and #AA
        jr z,m_x299
        inc e
m_x299:
        ld a,b
        and #CC
        nop
        nop
        rst #08
        jr z,m_x300
        set 1,e
        jr m_x301
m_x300:
        ds 4
m_x301:
        ld a,b
        and #F0
        jr z,m_x302
        set 2,e
        jr m_x303
m_x302:
        ds 4
m_x303:
        ld a,l
        add a,a
        add a,a
        add a,a
        add a,e
        or #80
        ld l,a
        ld b,(hl)
        ld a,(mode)
        rst #20
        cp 2
        ld a,b
        jp nz,m_x304
        cp #80
        jp nc,m_x305
        ld a,c
        or a
        jr nz,m_x306
        ld a,l
        sub 127
        ld (frappe),a
        jr m_x307
m_x306:
        ds 9
m_x307:
        ld a,c
        or 1
        ld c,a
        ld b,0
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        inc hl
        dec hl
        push hl
        pop hl
m_x305:
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        jr $+2
m_x304:
        ld a,b
        cp #80
        jp c,m_x308
        ld a,c
        or a
        jp nz,m_x309
        ld a,(#B350+2)
        bit 5,a
        ld a,b
        jr nz,m_x310
        add a,12
        jr m_x311
m_x310:
        ds 4
m_x311:
        rst #08
        ld e,a
        ld a,b
        cp #84
        jr c,m_x312
        ld e,b
m_x312:
        ld hl,cmd
        ld (hl),e
        cp #85
        ld a,e
        jr c,m_x313
        xor a
m_x313:
        ld (rep_c),a
        ld hl,1560
        ld (rep_t),hl
        xor a
        rst #20
        ld (rep_n),a
        jp m_x314
m_x309:
        xor a
        ld (rep_c),a
        nop
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        push hl
        pop hl
m_x314:
        jp m_x315
m_x308:
        or a
        jp z,m_x316
        ld a,(octave)
        add a,b
        ld e,a
        ld a,(s_banque)
        or a
        jp z,m_x317
        ld a,c
        rst #08
        or a
        ld hl,touche
        jp nz,m_x318
        ld (hl),b
        ld a,e
        ld (note),a
        ld a,25
        ld (velo),a
        ld a,128
        ld (porte),a
        ld a,1
        jr $+2
        rst #20
        ld (neuve),a
        jp m_x319
m_x318:
        ld a,b
        cp (hl)
        jr nz,m_x320
        xor a
        ld (hl),a
        ld (porte),a
        jr m_x321
m_x320:
        ds 9
m_x321:
        nop
        nop
        push hl
        pop hl
        rst #20
        push hl
        pop hl
m_x319:
        jp m_x322
m_x317:
        ld a,c
        rst #08
        or a
        ld d,32+25
        jr z,m_x323
        ld d,64
        jr m_x324
m_x323:
        ds 4
m_x324:
        ld (ev_touche),de
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #20
        jr $+2
        push hl
        pop hl
m_x322:
        jr $+2
        jr $+2
m_x316:
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        push hl
        pop hl
m_x315:
        nop
        nop
        rst #38
        rst #08
        jr $+2
        push hl
        pop hl
        rst #38
m_x298:
        nop
        nop
        rst #20
        ld a,(mode)
        add a,255
        sbc a,a
        ld e,a
        ld hl,m_t8+1
        ld a,(hl)
        cpl
        and e
        and 1
        or #48
        ld (hl),a
        jr $+2
        push hl
        pop hl
        rst #08
        inc hl
        dec hl
        push hl
        pop hl
        rst #38
m_x282:
m_fen2:
        nop
        rst #20
        ld a,(rep_c)
        or a
        jp z,m_x325
        ld a,(gr_x)
        or a
        ld e,13
        jr z,m_x326
        ld e,24
        jr m_x327
m_x326:
        ds 4
m_x327:
        ld a,(muet)
        or a
        jp nz,m_x328
        nop
        rst #08
        ld a,(m_fe+1)
        neg
        ld e,a
        srl a
        srl a
        ld d,a
        ld a,e
        sub d
        add a,29
        ld e,a
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #20
        inc hl
        dec hl
        push hl
        pop hl
        rst #38
m_x328:
        nop
        rst #08
        ld d,0
        ld hl,(rep_t)
        or a
        sbc hl,de
        ld (rep_t),hl
        jp nc,m_x329
        ld hl,280
        ld (rep_t),hl
        jr $+2
        rst #20
        ld a,(rep_c)
        ld (cmd),a
        ld hl,rep_n
        ld a,(hl)
        cp 20
        jr nc,m_x330
        inc (hl)
        jr m_x331
m_x330:
        ds 5
m_x331:
        nop
        push hl
        pop hl
        rst #08
        nop
        rst #38
m_x329:
        inc hl
        dec hl
        push hl
        pop hl
        rst #20
        nop
        push hl
        pop hl
m_x325:
m_fen3:
        ld a,(etape)
        or a
        jp z,m_x332
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_c_rentre
m_x332:
m_fen4:
        ld a,(porte)
        rla
        sbc a,a
        ld hl,v_note
        and (hl)
        ld e,a
        jr $+2
        rst #08
        ld a,(s_banque)
        or a
        jr z,m_x333
        ld a,e
        ld (cible_n),a
        jr m_x334
m_x333:
        ds 7
m_x334:
m_fen5:
        ld a,(lien_ok)
        ld hl,aff_lien
        cp (hl)
        ld (hl),a
        ld hl,sale
        nop
        nop
        rst #20
        jr z,m_x335
        set 3,(hl)
        jr m_x336
m_x335:
        ds 6
m_x336:
        ld hl,(cible_n)
        ld bc,(aff_n)
        or a
        sbc hl,bc
        ld a,h
        or l
        inc hl
        dec hl
        rst #08
        ld hl,(cible_n+1)
        ld bc,(aff_n+1)
        or a
        sbc hl,bc
        or h
        or l
        ld d,a
        ld a,(son)
        ld hl,aff_son
        xor (hl)
        or d
        nop
        nop
        rst #20
        ld hl,(sale)
        or h
        or l
        ld hl,(sale+2)
        or h
        or l
        ld hl,a_faire
        or (hl)
        inc hl
        or (hl)
        inc hl
        or (hl)
        inc hl
        or (hl)
        rst #08
        ld hl,m_j_suite
        jp z,m_x337
        ld de,m_j_disque
        ld hl,(sale)
        ld a,h
        or l
        ld hl,(sale+2)
        or h
        or l
        ld hl,tx_et
        or (hl)
        jr $+2
        rst #20
        jr z,m_x338
        ld de,m_j_texte
        jr m_x339
m_x338:
        ds 5
m_x339:
        ld a,(cmd)
        ld hl,frappe
        or (hl)
        jr z,m_x340
        ld de,m_j_cmd
        jr m_x341
m_x340:
        ds 5
m_x341:
        ld a,(son)
        nop
        nop
        rst #08
        ld hl,aff_son
        cp (hl)
        jr z,m_x342
        ld de,m_j_son
        jr m_x343
m_x342:
        ds 5
m_x343:
        ld hl,(cible_n)
        ld bc,(aff_n)
        or a
        sbc hl,bc
        ld a,h
        or l
        rst #20
        ld hl,cible_n+2
        ld b,(hl)
        ld hl,aff_n+2
        ld c,a
        ld a,b
        xor (hl)
        or c
        jr z,m_x344
        ld de,m_j_note
        jr m_x345
m_x344:
        ds 5
m_x345:
        ex de,hl
        nop
        nop
        push hl
        pop hl
        rst #08
        jr $+2
        jr $+2
m_x337:
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        jp z,m_x346
        jr $+2
        push hl
        pop hl
        jp m_echange
m_x346:
        nop
        push hl
        pop hl
        rst #20
        jr $+2
        jp (hl)
m_j_note:
        ld hl,sale
        set 4,(hl)
        ld hl,aff_n
        ld de,cible_n
        ld a,(de)
        cp (hl)
        jr $+2
        push hl
        pop hl
        rst #08
        jr nz,m_x347
        inc hl
        inc de
        ld a,(de)
        cp (hl)
        jr m_x348
m_x347:
        ds 10
m_x348:
        jr nz,m_x349
        inc hl
        inc de
        jr m_x350
m_x349:
        ds 6
m_x350:
        ld a,(hl)
        or a
        jr $+2
        jr $+2
        rst #20
        jr nz,m_x351
        ld a,(de)
        ld (hl),a
        jr m_x352
m_x351:
        ld (hl),0
        ds 3
m_x352:
        ld c,a
        ld a,(vue)
        or a
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nz,m_c_rien
        ld a,c
        cp 36
        jr nc,m_x353
        add a,12
        jr m_x354
m_x353:
        ds 4
m_x354:
        cp 36
        jr nc,m_x355
        add a,12
        jr m_x356
m_x355:
        ds 4
m_x356:
        cp 36
        jr $+2
        jr $+2
        rst #08
        jr nc,m_x357
        add a,12
        jr m_x358
m_x357:
        ds 4
m_x358:
        cp 97
        jr c,m_x359
        sub 12
        jr m_x360
m_x359:
        ds 4
m_x360:
        cp 97
        jr c,m_x361
        sub 12
        jr m_x362
m_x361:
        ds 4
m_x362:
        cp 97
        inc hl
        dec hl
        rst #20
        jr c,m_x363
        sub 12
        jr m_x364
m_x363:
        ds 4
m_x364:
        sub 36
        ld e,4
        cp 12
        jr c,m_x365
        sub 12
        ld c,a
        ld a,e
        add a,14
        ld e,a
        ld a,c
        jr m_x366
m_x365:
        ds 10
m_x366:
        cp 12
        jr $+2
        rst #08
        jr c,m_x367
        sub 12
        ld c,a
        ld a,e
        add a,14
        ld e,a
        ld a,c
        jr m_x368
m_x367:
        ds 10
m_x368:
        cp 12
        jr c,m_x369
        sub 12
        ld c,a
        ld a,e
        add a,14
        ld e,a
        ld a,c
        jr m_x370
m_x369:
        ds 10
m_x370:
        cp 12
        nop
        rst #20
        jr c,m_x371
        sub 12
        ld c,a
        ld a,e
        add a,14
        ld e,a
        ld a,c
        jr m_x372
m_x371:
        ds 10
m_x372:
        cp 12
        jr c,m_x373
        ld e,4+70
        jr m_x374
m_x373:
        ds 4
m_x374:
        ld c,a
        add a,a
        add a,c
        add a,216
        ld l,a
        ld h,#A5
        nop
        rst #08
        ld a,(hl)
        inc hl
        add a,e
        ld e,a
        ld b,(hl)
        inc hl
        ld c,(hl)
        ld a,64
        add a,e
        ld l,a
        ld h,#D6
        ld ixl,2
m_x375:
        ld a,(hl)
        xor b
        ld (hl),a
        inc l
        ld a,(hl)
        xor c
        nop
        rst #20
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
        ld a,(hl)
        xor b
        ld (hl),a
        inc l
        ld a,(hl)
        xor c
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
        ld a,(hl)
        xor b
        ld (hl),a
        inc l
        ld a,(hl)
        rst #08
        xor c
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
        ld a,(hl)
        xor b
        ld (hl),a
        inc l
        ld a,(hl)
        xor c
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
        ld a,(hl)
        xor b
        ld (hl),a
        inc l
        nop
        rst #20
        ld a,(hl)
        xor c
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
        ld a,(hl)
        xor b
        ld (hl),a
        inc l
        ld a,(hl)
        xor c
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
        ld a,ixl
        dec a
        nop
        nop
        rst #08
        jp z,m_x376
        ld de,#C050
        add hl,de
        ld a,b
        cp #30
        rst #38
        rst #20
        nop
        jp z,m_c_rien
        ld a,(hl)
        xor b
        ld (hl),a
        inc l
        ld a,(hl)
        xor c
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
        ld bc,#FFEE
        nop
        push hl
        pop hl
        rst #08
        jr $+2
m_x376:
        dec ixl
        nop
        ex (sp),hl
        ex (sp),hl
        jp nz,m_x375
        ex (sp),hl
        ex (sp),hl
        jp m_echange
m_j_son:
        ld a,(son)
        ld hl,aff_son
        ld b,(hl)
        ld (hl),a
        ld c,a
        xor a
        ld (message),a
        ld hl,sale
        set 2,(hl)
        jr $+2
        rst #08
        ld a,(s_banque)
        or a
        ld a,0
        jr nz,m_x377
        inc a
m_x377:
        ld hl,aff_poly
        cp (hl)
        jp z,m_x378
        ld (hl),a
        ld a,1
        ld (sel),a
        nop
        inc hl
        dec hl
        rst #20
        nop
        jp m_c_tout
m_x378:
        ld a,(vue)
        or a
        jp nz,m_x379
        ld a,b
        xor c
        and #F0
        nop
        rst #20
        nop
        jp nz,m_c_rangees
        push bc
        ld a,b
        and 15
        inc a
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_marque
        pop bc
        ld a,c
        and 15
        inc a
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_marque
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_x379:
        cp 5
        jr $+2
        rst #20
        nop
        jp nz,m_c_rangees
        ld hl,sale+3
        set 26-24,(hl)
        ld a,(mode)
        cp 2
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nz,m_c_rien
        nop
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_n_finir
m_j_texte:
        ld a,(lien_ok)
        rrca
        rrca
        ld iyh,a
        ld iyl,54
        xor a
        ld (rebond),a
        ld a,(tx_et)
        or a
        jr $+2
        jr $+2
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_t_zone
        ld ix,(tx_src)
        ld hl,(tx_ecran)
        ld bc,(tx_c)
        jr $+2
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_suite
m_t_zone:
        ld hl,sale
        ld b,0
        ld a,(hl)
        or a
        jr nz,m_x380
        inc hl
        ld a,b
        add a,8
        ld b,a
        ld a,(hl)
        jr m_x381
m_x380:
        ds 10
m_x381:
        or a
        nop
        inc hl
        dec hl
        rst #08
        jr nz,m_x382
        inc hl
        ld a,b
        add a,8
        ld b,a
        ld a,(hl)
        jr m_x383
m_x382:
        ds 10
m_x383:
        or a
        jr nz,m_x384
        inc hl
        ld a,b
        add a,8
        ld b,a
        ld a,(hl)
        jr m_x385
m_x384:
        ds 10
m_x385:
        or a
        jr $+2
        rst #20
        nop
        jp z,m_c_rien
        ld c,a
        neg
        and c
        ld d,a
        xor (hl)
        ld (hl),a
        ld a,d
        and #AA
        jr z,m_x386
        inc b
m_x386:
        ld a,d
        and #CC
        jr z,m_x387
        inc b
        inc b
        jr m_x388
m_x387:
        ds 4
m_x388:
        ld a,d
        nop
        rst #08
        and #F0
        jr z,m_x389
        ld a,b
        add a,4
        ld b,a
        jr m_x390
m_x389:
        ds 6
m_x390:
        ld a,b
        cp 8
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        jp nc,m_z_rangee
        ld de,m_zones
        nop
        inc hl
        dec hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_va
m_t_va:
        add a,a
        ld l,a
        ld h,0
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        jp (hl)
m_t_suite:
m_x391:
        ld a,(ix+0)
        inc ix
        cp #80
        jp nc,m_t_ordre
        or a
        jp z,m_t_blanc
        ex de,hl
        add a,#AF
        ld l,a
        ld h,#05
        add hl,hl
        add hl,hl
        add hl,hl
        exx
m_h45:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        add hl,hl
        ex de,hl
        ld a,(de)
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
        set 3,h
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        dec l
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        set 4,h
        ds 2
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(de)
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
        res 3,h
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        dec l
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        set 5,h
        ld a,(de)
        inc e
        and c
        xor b
        ex af,af'
        exx
m_h46:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (hl),a
        inc l
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        set 3,h
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        dec l
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        res 4,h
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        inc l
        ds 2
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        res 3,h
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        dec l
        ld a,(de)
        inc e
        and c
        xor b
        ld (hl),a
        res 5,h
        inc l
        inc hl
        ld a,#F5
        in a,(#FF)
        cpl
        and iyh
        ld e,a
        ds 2
        exx
m_h47:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,iyl
        sub 3
        ld iyl,a
        jp p,m_x392
        ld e,1
        jr m_x393
m_x392:
        ds 5
m_x393:
        ld a,e
        or a
        ds 23
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 4
        jp z,m_x391
        ld (tx_src),ix
        ld (tx_ecran),hl
        ld (tx_c),bc
        ds 14
        ex af,af'
        exx
m_h48:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 36
        jp m_echange
m_t_blancs:
m_x394:
        ld (hl),b
        inc l
        ld (hl),b
        set 3,h
        ld (hl),b
        dec l
        ld (hl),b
        set 4,h
        ld (hl),b
        inc l
        ld (hl),b
        res 3,h
        ld (hl),b
        dec l
        ld (hl),b
        set 5,h
        ld (hl),b
        inc l
        ex af,af'
        exx
m_h49:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (hl),b
        set 3,h
        ld (hl),b
        dec l
        ld (hl),b
        res 4,h
        ld (hl),b
        inc l
        ld (hl),b
        res 3,h
        ld (hl),b
        dec l
        ld (hl),b
        res 5,h
        inc l
        inc hl
        dec iyl
        dec e
        ds 7
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 4
        jp nz,m_x394
        ds 31
        ex af,af'
        exx
m_h50:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 38
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 4
        jp m_t_suite
m_t_blanc:
        ld e,1
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_blancs
m_t_ordre:
        cp #C0
        jp c,m_x395
        cp #FF
        jp z,m_t_fin
        and 63
        ld e,a
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_blancs
m_x395:
        cp #88
        jp nc,m_x396
        rra
        jr $+2
        rst #08
        ld e,(ix+0)
        ld d,(ix+1)
        jp nc,m_x397
        push de
        pop ix
        jr $+2
        push hl
        pop hl
        rst #20
        nop
        jp m_t_suite
m_x397:
        ex de,hl
        inc ix
        inc ix
        inc hl
        dec hl
        push hl
        pop hl
        rst #20
        nop
        jp m_t_suite
m_x396:
        cp #90
        nop
        nop
        rst #08
        jp c,m_x398
        ld e,a
        and 7
        ld d,a
        bit 3,e
        ld e,#89
        jr z,m_x399
        ld e,#88
        jr m_x400
m_x399:
        ds 4
m_x400:
        ld a,(vue)
        cp d
        ld a,e
        jr nz,m_x401
        ld a,#8C
        jr m_x402
m_x401:
        ds 4
m_x402:
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
m_x398:
        add a,a
        add a,195
        ld e,a
        ld d,#B1
        ld a,(de)
        ld b,a
        inc e
        ld a,(de)
        ld c,a
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        jp m_t_suite
m_t_chaine:
        add a,a
        ld l,a
        ld h,0
        ld de,CHAINES
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        push hl
        pop ix
        nop
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_ecrit
m_t_tampon:
        ld ix,#AEC0
        inc hl
        dec hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_ecrit
m_t_ecrit:
        ld a,1
        ld (tx_et),a
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_suite
m_t_fin:
        xor a
        jr $+2
        rst #08
        ld (tx_et),a
        ld a,iyl
        sub 24
        add a,a
        jr $+2
        rst #38
        rst #20
        nop
        jp nc,m_t_zone
        nop
        push hl
        pop hl
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_z_rangee:
        sub 8
        ld (tx_r),a
        cp 18
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_z_disque
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        ld d,h
        ld e,l
        add hl,hl
        add hl,hl
        add hl,de
        nop
        rst #08
        ld de,#C0F0
        add hl,de
        ld (#AEC0+1),hl
        ld a,(vue)
        dec a
        cp 4
        nop
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        jp c,m_z_reglage
        ld a,(tx_r)
        or a
        jp nz,m_x419
        ld a,(vue)
        or a
        ld a,(son)
        jr z,m_x420
        ld a,#70
        jr m_x421
m_x420:
        ds 4
m_x421:
        rrca
        rrca
        rrca
        rst #08
        rrca
        and 7
        ld b,a
        add a,1+1
        ld h,a
        ld l,#8A
        ld (#AEC0+3),hl
        ld hl,#8100
        ld (#AEC0+5),hl
        ld a,b
        add a,28
        add a,a
        ld l,a
        ld h,0
        nop
        nop
        rst #20
        ld de,CHAINES
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        ld (#AEC0+7),hl
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_tampon
m_x419:
        cp 17
        jp nz,m_x422
        ld a,(vue)
        or a
        nop
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_t_zone
        ld hl,#C088+8*256
        ld (#AEC0+3),hl
        ld a,255
        ld (#AEC0+5),a
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_tampon
m_x422:
        dec a
        ld b,a
        ld a,(vue)
        or a
        ld a,(son)
        jr $+2
        rst #08
        jr z,m_x423
        ld a,(place)
        or #70
        jr m_x424
m_x423:
        ds 8
m_x424:
        ld c,a
        and #70
        or b
        ld h,a
        ld l,0
        srl h
        rr l
        srl h
        rr l
        ld de,#6000+51
        nop
        nop
        rst #20
        add hl,de
        ld a,c
        xor b
        and 15
        ld de,#8889
        jr nz,m_x425
        ld de,#8B8B
        jr m_x426
m_x425:
        ds 5
m_x426:
        ld a,d
        ld (#AEC0+3),a
        ld a,e
        ld (#AEC0+6),a
        ld a,b
        inc a
        nop
        rst #08
        ld d,1
        cp 10
        jr c,m_x427
        sub 10
        inc d
        jr m_x428
m_x427:
        ds 5
m_x428:
        add a,1
        ld e,a
        ld a,d
        ld d,e
        ld e,a
        ld (#AEC0+4),de
        xor a
        ld (#AEC0+7),a
        nop
        nop
        rst #20
        ld de,#AEC0+8
        ldi
        ldi
        ldi
        ldi
        ldi
        jr $+2
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        xor a
        ld (de),a
        inc e
        dec a
        nop
        rst #20
        ld (de),a
        jr $+2
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_tampon
m_z_disque:
        ld a,(vue)
        cp 5
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nz,m_t_zone
        ld hl,s_nom
        ld de,l_disque+4
        ldi
        ldi
        ldi
        ldi
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #20
        ld a,(curseur)
        ld e,a
        ld d,0
        ld hl,s_nom
        add hl,de
        ld b,(hl)
        add a,a
        add a,#C4
        ld (l_disque+15),a
        ld a,b
        ld (l_disque+18),a
        ld a,(mode)
        rst #08
        cp 2
        ld a,#89
        jr nz,m_x429
        ld a,#8D
        jr m_x430
m_x429:
        ds 4
m_x430:
        ld (l_disque+17),a
        ld a,(place)
        ld h,a
        ld l,0
        srl h
        rr l
        srl h
        rr l
        nop
        rst #20
        ld de,#7C00+51
        add hl,de
        ld de,l_disque+26
        ldi
        ldi
        ldi
        ldi
        nop
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #20
        ld a,(place)
        inc a
        ld d,1
        cp 10
        jr c,m_x431
        sub 10
        inc d
        jr m_x432
m_x431:
        ds 5
m_x432:
        add a,1
        ld e,a
        ld a,d
        ld d,e
        ld e,a
        ld (l_disque+23),de
        nop
        nop
        rst #08
        ld a,(message)
        add a,21
        add a,a
        ld l,a
        ld h,0
        ld de,CHAINES
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        ld (l_disque+40),hl
        jr $+2
        rst #20
        ld ix,l_disque
        nop
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_ecrit
m_z_notes:
        ld hl,#C088
        ld (#AEC0+1),hl
        ld hl,#AEC0+3
        ld (hl),#8A
        inc l
        ld (hl),0
        inc l
        ld (hl),0
        inc l
        ld (hl),0
        inc l
        rst #08
        ld (hl),0
        inc l
        ld (hl),0
        inc l
        ld (hl),0
        inc l
        ld (hl),0
        inc l
        ld (hl),0
        inc l
        ld (hl),0
        inc l
        ld (hl),0
        inc l
        ld (hl),0
        rst #20
        inc l
        ld (hl),0
        ex de,hl
        ld hl,cible_n+2
        ld ixl,3
m_x433:
        ld a,(hl)
        dec hl
        or a
        jp z,m_x434
        push hl
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_nomme
        ex de,hl
        nop
        rst #08
        ld (hl),c
        dec l
        ld c,a
        rla
        jr nc,m_x435
        ld (hl),77
        dec l
        jr m_x436
m_x435:
        ds 6
m_x436:
        ld a,c
        and #80
        ld b,a
        ld a,(aff_poly)
        or b
        jr nz,m_x437
        dec l
m_x437:
        ld a,c
        and 127
        ld (hl),a
        rst #20
        dec l
        dec l
        ex de,hl
        pop hl
        nop
        ex (sp),hl
        ex (sp),hl
m_x434:
        dec ixl
        jr $+2
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        push hl
        pop hl
        jp nz,m_x433
        ld a,e
        cp #AEC0+15&255
        jr z,m_x438
        inc e
        ld a,78
        ld (de),a
        jr m_x439
m_x438:
        ds 7
m_x439:
        ld ix,#AEC0+17
        jr $+2
        rst #08
        ld a,(vue)
        cp 5
        ld a,(aff_poly)
        jr nz,m_x440
        xor a
m_x440:
        or a
        jp z,m_x441
        ld (ix-1),#89
        ld de,#C122
        ld a,(vue)
        or a
        rst #20
        jr z,m_x442
        ld e,#30
        jr m_x443
m_x442:
        ds 4
m_x443:
        ld hl,cible_n
        ld b,3
m_x444:
        ld (ix+0),#80
        ld (ix+1),e
        ld (ix+2),d
        ld a,(hl)
        nop
        rst #08
        inc hl
        or a
        jp z,m_x445
        push hl
        nop
        nop
        rst #38
        rst #20
        jr $+2
        call m_nomme
        nop
        nop
        rst #08
        ld (ix+5),c
        ld c,a
        and 127
        ld (ix+3),a
        ld a,c
        rla
        sbc a,a
        and 77
        ld (ix+4),a
        pop hl
        jp m_x446
m_x445:
        ld (ix+3),a
        ld (ix+4),a
        ld (ix+5),a
        nop
        push hl
        pop hl
m_x446:
        nop
        nop
        rst #20
        push hl
        ld hl,320
        add hl,de
        ex de,hl
        pop hl
        ld a,ixl
        add a,6
        ld ixl,a
        dec b
        jr $+2
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        nop
        push hl
        pop hl
        jp nz,m_x444
        inc ixl
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x441:
        ld (ix-1),255
        nop
        push hl
        pop hl
        rst #20
        nop
        jp m_t_tampon
m_z_reglage:
        ld a,(tx_r)
        inc hl
        dec hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_code
        or a
        jp nz,m_x447
        ld hl,#C088+22*256
        ld (#AEC0+3),hl
        ld a,255
        ld (#AEC0+5),a
        nop
        push hl
        pop hl
        rst #20
        nop
        jp m_t_tampon
m_x447:
        jp p,m_x448
        add a,a
        add a,186
        ld l,a
        ld h,#A5
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        ld bc,#8A16
        jp m_x449
m_x448:
        rst #38
        rst #20
        jr $+2
        call m_fiche
        ld l,(ix+0)
        ld h,(ix+1)
        ld bc,#880F
        inc hl
        dec hl
m_x449:
        rst #20
        ld a,(hl)
        inc hl
        push bc
        push af
        ld a,b
        ld de,#AEC0+3
        ld (de),a
        inc e
        ldi
        ldi
        nop
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #20
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #08
        pop af
        pop bc
        ld b,a
        add a,#AEC0+4&255
        ld e,a
        ld a,c
        sub b
        or #C0
        ld (de),a
        inc e
        ld a,c
        cp 15
        jp z,m_x450
        ld a,255
        ld (de),a
        inc hl
        dec hl
        rst #20
        nop
        jp m_t_tampon
m_x450:
        ld a,(sel)
        ld hl,tx_r
        nop
        rst #20
        cp (hl)
        ld a,#89
        jr nz,m_x451
        ld a,#8B
        jr m_x452
m_x451:
        ds 4
m_x452:
        ld (de),a
        inc e
        ld a,(ix+5)
        add a,a
        ld l,a
        ld h,0
        ld bc,m_ecritures
        add hl,bc
        ld a,(hl)
        rst #08
        inc hl
        ld h,(hl)
        ld l,a
        ld a,(ix+2)
        add a,s_banque&255
        ld c,a
        ld b,s_banque>>8
        ld a,(bc)
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #20
        jr $+2
        jp (hl)
m_j_cmd:
        ld hl,frappe
        ld a,(hl)
        or a
        jp z,m_x453
        ld (hl),0
        dec a
        ld l,a
        ld h,0
        ld de,#A520
        add hl,de
        ld a,(hl)
        or a
        nop
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nz,m_n_ecrire
        nop
        push hl
        pop hl
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_x453:
        ld hl,cmd
        ld a,(hl)
        ld (hl),0
        and 31
        ld c,a
        and 1
        add a,a
        dec a
        ld b,a
        ld a,c
        nop
        rst #08
        cp 16
        jr c,m_x454
        ld a,9
        jr m_x455
m_x454:
        ds 4
m_x455:
        ld e,a
        ld a,(mode)
        rlca
        rlca
        rlca
        rlca
        or e
        ld de,m_actions
        nop
        nop
        push hl
        pop hl
        rst #20
        nop
        jp m_t_va
m_f_signe:
        ld c,0
        or a
        jp z,m_x456
        ld c,63
        jp p,m_x457
        neg
        ld c,64
        jr m_x458
m_x457:
        ds 7
m_x458:
        nop
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        push hl
        pop hl
m_x456:
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_deux
m_f_baisse:
        cp 63
        jp nz,m_x459
        ld a,0
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_sept
m_x459:
        ld c,a
        add a,a
        add a,c
        add a,2
        srl a
        srl a
        ld c,0
        or a
        jr z,m_x460
        ld c,64
        jr m_x461
m_x460:
        ds 4
m_x461:
        jr $+2
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_deux
m_f_phase:
        srl a
        srl a
        inc hl
        dec hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_nombre
m_f_nombre:
        ld c,0
        jr $+2
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_deux
m_f_deux:
        ld b,a
        rrca
        rrca
        rrca
        rrca
        and 7
        add a,188
        ld l,a
        ld h,#B1
        ld a,b
        and 15
        or a
        daa
        add a,(hl)
        daa
        ld b,a
        ld a,(ix+5)
        nop
        rst #08
        cp 2
        ld hl,#C000+6*256
        jr nz,m_x462
        ld hl,#C001+3*256
        jr m_x463
m_x462:
        ds 5
m_x463:
        ld a,b
        cp 16
        jr c,m_x464
        dec h
m_x464:
        ld a,c
        or a
        jr z,m_x465
        dec h
m_x465:
        ld a,h
        ld (de),a
        inc e
        ld a,c
        or a
        nop
        rst #20
        jr z,m_x466
        ld (de),a
        inc e
        jr m_x467
m_x466:
        ds 5
m_x467:
        ld a,b
        rrca
        rrca
        rrca
        rrca
        and 15
        jr z,m_x468
        add a,1
        ld (de),a
        inc e
        jr m_x469
m_x468:
        ds 7
m_x469:
        ld a,b
        and 15
        add a,1
        nop
        rst #08
        ld (de),a
        inc e
        dec l
        jr nz,m_x470
        xor a
        ld (de),a
        inc e
        ld a,14
        ld (de),a
        inc e
        ld a,12
        ld (de),a
        inc e
        jr m_x471
m_x470:
        ds 16
m_x471:
        ld a,255
        ld (de),a
        inc hl
        dec hl
        rst #20
        nop
        jp m_t_tampon
m_f_temps:
        or a
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_f_rien
        ld c,a
        ld a,(ix+6)
        and 127
        add a,c
        ld c,a
        ld a,144
        sub c
        and #FE
        ld c,a
        ld hl,#1D17
        cp 80
        jr $+2
        jr $+2
        rst #08
        jr c,m_x472
        xor a
        ld (de),a
        inc e
        ld hl,#FF1D
        jr m_x473
m_x472:
        ds 9
m_x473:
        ld (tx_u),hl
        ld b,0
        ld hl,TEMPS
        add hl,bc
        jr $+2
        jr $+2
        rst #20
        nop
        jp m_f_quatre
m_f_hertz:
        or a
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_f_rien
        sub 32
        and #FE
        ld c,a
        ld b,0
        ld hl,#2412
        ld (tx_u),hl
        ld hl,HERTZ
        add hl,bc
        jr $+2
        jr $+2
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_quatre
m_f_quatre:
        ld b,#B1
        ld a,(hl)
        rrca
        rrca
        rrca
        rrca
        and 15
        add a,195
        ld c,a
        ld a,(bc)
        ld (de),a
        inc e
        ld a,(hl)
        inc hl
        and 15
        add a,195
        ld c,a
        rst #08
        ld a,(bc)
        ld (de),a
        inc e
        ld a,(hl)
        rrca
        rrca
        rrca
        rrca
        and 15
        add a,195
        ld c,a
        ld a,(bc)
        ld (de),a
        inc e
        ld a,(hl)
        inc hl
        and 15
        add a,195
        ld c,a
        nop
        rst #20
        ld a,(bc)
        ld (de),a
        inc e
        xor a
        ld (de),a
        inc e
        ld hl,(tx_u)
        ld a,l
        ld (de),a
        inc e
        ld a,h
        ld (de),a
        inc e
        ld a,255
        ld (de),a
        nop
        inc hl
        dec hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_tampon
m_f_rien:
        ld a,#C0+6
        ld (de),a
        inc e
        ld a,64
        ld (de),a
        inc e
        ld a,255
        ld (de),a
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_tampon
m_f_mot:
        add a,(ix+6)
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_sept
m_f_sept:
        ld l,a
        ld h,0
        ld b,h
        ld c,l
        add hl,hl
        add hl,hl
        add hl,hl
        or a
        sbc hl,bc
        ld bc,MOTS
        add hl,bc
        nop
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #20
        ldi
        ld a,255
        ld (de),a
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_tampon
m_f_famille:
        push de
        ld d,b
        ld e,c
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_famille
        nop
        rst #08
        pop de
        ld a,b
        add a,29
        jr $+2
        jr $+2
        rst #38
        rst #20
        nop
        jp m_f_sept
m_f_image:
        push de
        ld d,b
        ld e,c
        dec e
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_famille
        ld a,b
        rst #08
        add a,a
        add a,a
        add a,144+1
        ld l,a
        ld h,#B1
        ld a,(de)
        sub (hl)
        ld c,a
        inc e
        ld a,(de)
        srl a
        add a,c
        pop de
        jr $+2
        push hl
        pop hl
        rst #20
        nop
        jp m_f_nombre
m_zones: dw m_z_efface,m_z_onglets,m_z_son,m_z_midi,m_z_notes,m_z_titres,m_z_piano,m_z_aide
m_actions:
        dw m_c_son,m_c_son,m_c_banque,m_c_banque,m_c_rien,m_c_regler,m_c_finir,m_c_silence,m_c_suivante,m_c_page,m_c_rien,m_c_rien,m_c_octave,m_c_octave,m_c_rien,m_c_rien
        dw m_e_ligne,m_e_ligne,m_e_valeur,m_e_valeur,m_e_origine,m_c_rien,m_c_fermer,m_c_silence,m_c_suivante,m_c_page,m_c_rien,m_c_rien,m_c_octave,m_c_octave,m_e_valeur,m_e_valeur
        dw m_n_finir,m_n_finir,m_n_curseur,m_n_curseur,m_n_effacer,m_n_finir,m_n_finir,m_n_espace,m_n_finir,m_n_chiffre,m_n_finir,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien
        dw m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_quitter,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester
        dw m_d_place,m_d_place,m_c_rien,m_c_rien,m_e_origine,m_d_garder,m_c_fermer,m_c_silence,m_c_suivante,m_c_page,m_d_nom,m_c_rien,m_c_octave,m_c_octave,m_c_rien,m_c_rien
m_formats: dw m_v_nombre,m_v_nombre,m_v_baisse,m_v_phase,m_v_temps,m_v_temps,m_v_mot,m_v_famille,m_v_image
m_ecritures: dw m_f_nombre,m_f_signe,m_f_baisse,m_f_phase,m_f_temps,m_f_hertz,m_f_mot,m_f_famille,m_f_image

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
rep_c:    db 0                  ; la commande qui se répète, combien de fois, et quand
rep_n:    db 0
rep_t:    dw 0
sens:     db 0
pas:      db 0
avant:    db 0
tmp_n:    db 0
sale:     db #FF,#FF,#FF,#07    ; les zones à refaire
ef_n:     db 38                 ; les rangées qui restent à effacer
ef_tout:  db 1                  ; 1 : la courbe du bas aussi
aff_poly: db 0
aff_son:  db #FF
l_son:    db #80,#50,#C0,#88,#1D,#19,#18,#48,#89,#01,#01,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#8A,#00,#FF
l_disque: db #80,#C4,#C1,#89,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#80,#C4,#C1,#89,#00,#80,#14,#C2,#89,#01,#01,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#80,#F2,#C2,#81,#00,#00

m_fin_fen:
        assert $ <= #5492
        org #9100
m_haut:
m_ligne0:
m_echange:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#E6
        out (c),c
        out (c),0
        exx
        ds 34
        ld a,#F5
        in a,(#FF)
        ld e,a
        exx
m_h6:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld d,12
        ld a,e
m_masque:
        and #40
        jp nz,m_rien
        ds 32
m_bits:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#E6
        out (c),c
        out (c),0
        exx
        rl e
        rl e
        adc hl,hl
        rl c
        ds 24
        ld a,#F5
        in a,(#FF)
        ld e,a
        exx
m_h7:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#E6
        out (c),c
        out (c),0
        exx
        rl e
        rl e
        adc hl,hl
        rl c
        dec d
        ds 20
        ld a,#F5
        in a,(#FF)
        ld e,a
        jp nz,m_bits
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        rl e
        rl e
        adc hl,hl
        rl c
        ld a,c
        xor #5A
        ld e,a
        ld d,#90
        ld a,(de)
        xor h
        ld e,a
        ld a,(de)
        cp l
        ds 14
        jp nz,m_rate
        exx
m_h8:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#E6
        out (c),c
        out (c),0
        exx
        ld a,1
        ld (lien_ok),a
        dec a
        ld (echecs),a
        ds 29
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
m_fr2:
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,c
        ld b,h
        add a,a
        jp nc,m_x9
        ld a,c
        and 15
        ld l,a
        ld h,ctl/256
        ld (hl),b
        ld bc,#7FC7
        out (c),c
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        jr $+2
        call m_reglages
        jp m_x10
m_x9:
        ld a,(poly)
        or a
        jp z,m_x11
        ld hl,(ev_dit)
        ld (ev_dit),bc
        or a
        sbc hl,bc
        jp z,m_x12
        ld a,b
        nop
        rst #08
        and 31
        or 32
        bit 7,b
        jr nz,m_x13
        ld a,64
        jr m_x14
m_x13:
        ds 4
m_x14:
        ld d,a
        ld e,c
        ld (ev_midi),de
        ld (po_lu),a
        ld a,(carte)
        cp 3
        rst #20
        jp nc,m_x15
        ld a,d
        and 32
        ld hl,ev_tout
        or (hl)
        ld (hl),a
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
m_x15:
        push hl
        pop hl
        rst #38
m_x12:
        nop
        nop
        rst #08
        nop
        inc hl
        dec hl
        jp m_ctl
m_x11:
        ld a,b
        and #60
        ld hl,coup
        ld e,(hl)
        ld (hl),a
        xor e
        ld e,a
        ld a,(note)
        xor c
        or e
        ld e,a
        ld a,b
        nop
        rst #08
        and 128
        ld (porte),a
        jp z,m_x16
        ld a,e
        or a
        jp z,m_x17
        ld a,c
        ld (note),a
        ld a,b
        and 31
        ld (velo),a
        ld a,1
        jr $+2
        rst #20
        ld (neuve),a
        nop
        push hl
        pop hl
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
m_x17:
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        push hl
        pop hl
m_x16:
        nop
        inc hl
        dec hl
m_x10:
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        inc hl
        dec hl
        jp m_ctl
m_rate:
        exx
m_h9:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(m_masque+1)
        or a
        jp z,m_x18
        ld a,1
        ld (rate),a
        ld hl,echecs
        inc (hl)
        ld a,(hl)
        cp 20
        inc hl
        dec hl
        push hl
        pop hl
        rst #20
        jr c,m_x19
        xor a
        ld (lien_ok),a
        ld (hl),a
        jr m_x20
m_x19:
        ds 9
m_x20:
        rst #38
        rst #08
        inc hl
        dec hl
m_x18:
        nop
        jp m_ctl
m_rien:
        ds 32
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
m_fr1:
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 39
        ex af,af'
        exx
m_h10:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 8
        jp m_ctl
m_ctl:
        ld hl,veille
        dec (hl)
        ld a,(hl)
        cp 2
        ld a,#40
        jr nc,m_x21
        xor a
m_x21:
        ld (m_masque+1),a
        ld bc,#7FC7
        nop
        rst #20
        out (c),c
        ld a,(ctl+2)
        and #7F
        ld hl,son
        cp (hl)
        jp z,m_x22
        ld (hl),a
        ld h,a
        ld l,0
        srl h
        rr l
        srl h
        rr l
        rst #08
        ld de,#6000
        add hl,de
        ld de,s_banque
        ld bc,#7FC0
        out (c),c
        ldi
        ldi
        ldi
        rst #20
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #20
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #20
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #20
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #20
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        xor a
        ld (modif),a
        ld (edite),a
        ld h,a
        ld l,a
        rst #20
        inc a
        ld (maj),a
        ld (m_sx),hl
        ld (m_sy),hl
        ld bc,#7FC7
        out (c),c
        nop
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
m_x22:
        ld a,(maj)
        or a
        jp z,m_x23
        xor a
        ld (maj),a
        rst #08
        ld a,(s_lfof)
        add a,#46
        ld (m_lfo+1),a
        nop
        nop
        rst #38
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        call m_reglages
        ld a,(s_banque)
        or a
        jp z,m_x24
        ld (m_bk+1),a
        ld a,(s_forme)
        add a,#38
        nop
        nop
        rst #20
        ld (m_fo1+1),a
        ld (m_fo2+1),a
        ld (m_fo3+1),a
        ld (m_fo4+1),a
        ld a,(s_type)
        rrca
        rrca
        rrca
        xor #FD
        ld (m_type),a
        nop
        nop
        rst #08
        ld a,(s_brp)
        ld d,a
        ld c,6
        jr $+2
        ex (sp),hl
        ex (sp),hl
        call m_ay
        ld a,(s_abase)
        srl a
        ld hl,s_apage
        add a,(hl)
        ld (m_fa1+1),a
        ld a,(s_bbase)
        srl a
        ld hl,s_bpage
        add a,(hl)
        ld (m_fb1+1),a
        rst #20
        ld a,(s_coupe)
        ld hl,dcad
        add a,(hl)
        ld b,63
        cp b
        jr c,m_x25
        ld a,b
m_x25:
        or #80
        ld l,a
        ld h,#4C
        ld b,(hl)
        ld a,b
        and #FE
        add a,#40
        ld (m_fl2+1),a
        rst #08
        srl b
        ld hl,(reson_p)
        ld a,l
        add a,b
        ld l,a
        ld a,(hl)
        ld (m_flq+1),a
        ld a,(porte)
        or a
        jp z,m_x26
        ld a,1
        ld (neuve),a
        nop
        rst #20
        ld a,(e1_et)
        cp 2
        jp nz,m_x27
        ld hl,(s_dec)
        ld a,l
        ld (e1_vit),a
        ld a,h
        ld (e1_max),a
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        nop
        push hl
        pop hl
m_x27:
        ld a,(e2_et)
        cp 2
        jp nz,m_x28
        ld a,(s_dec2)
        ld (e2_vit),a
        ld a,(s_sus2)
        nop
        rst #08
        ld (e2_cible),a
        ld b,a
        ld a,63
        sub b
        ld (e2_ecart),a
        rst #38
        rst #20
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
m_x28:
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        inc hl
        dec hl
        rst #38
m_x26:
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        rst #38
m_x24:
        ex (sp),hl
        ex (sp),hl
        rst #20
        push hl
        pop hl
        rst #38
m_x23:
        ld a,(s_banque)
        or a
        rst #08
        jp z,m_poly
        ld a,(poly)
        or a
        jp z,m_x29
        xor a
        ld (poly),a
        ld (porte),a
        ld (neuve),a
        ld (cible_n),a
        jr $+2
        rst #20
        ld (cible_n+1),a
        ld (cible_n+2),a
        inc a
        ld (muet),a
        ld a,#FF
        ld (coup),a
        ld d,0
        ld c,8
        nop
        push hl
        pop hl
        rst #08
        jr $+2
        rst #38
        call m_ay
        inc c
        nop
        rst #38
        call m_ay
        inc c
        nop
        rst #38
        call m_ay
        ld hl,#3D00
        ld a,#F0
m_x30:
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        nop
        rst #20
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        ld (hl),a
        inc l
        inc l
        dec l
        nop
        inc hl
        dec hl
        rst #08
        jr $+2
        jp nz,m_x30
        ld a,128
        ld (#3CFF),a
        xor a
        ld (#3C7F),a
        exx
        ld a,l
        exx
        or 127
        ld (m_fin),a
        and 128
        jr $+2
        rst #20
        ld (m_debj),a
        ld (m_deb),a
        ld hl,#FFFF
        ld (e_ay),hl
        ld (e_ay+2),hl
        ld a,#F6
        ld (m_fr1+1),a
        ld (m_fr2+1),a
        rst #08
        ld a,9
        ld (m_ayr+1),a
        ld (m_tor+1),a
        ld c,7
        ld d,#1E
        nop
        push hl
        pop hl
        call m_ay
        jr $+2
        push hl
        pop hl
m_x29:
        ld a,(neuve)
        or a
        jp z,m_x31
        xor a
        ld (neuve),a
        ld (muet),a
        jr $+2
        rst #20
        ld (gr_k),a
        inc a
        ld (etape),a
        ld a,8
        ld (premiere),a
        ld a,10
        ld (dcad),a
        ld a,(note)
        ld (v_note),a
        nop
        nop
        rst #08
        ld hl,s_transp
        add a,(hl)
        ld l,a
        ld h,#4D
        ld a,(hl)
        ld (nf),a
        add a,a
        ld d,a
        ld e,0
        ld (cible),de
        cp 100
        ld hl,#4000
        nop
        nop
        rst #20
        ld bc,#8246
        ld a,1
        jr c,m_x32
        ld hl,#4C10
        ld bc,#C05E
        ld a,0
        jr m_x33
m_x32:
        ds 10
m_x33:
        ld (bornes),bc
        ld (p_table),hl
        nop
        nop
        rst #08
        ld (demi),a
        neg
        and #30
        ld b,a
        ld a,(reson_p+1)
        and #CF
        or b
        ld (reson_p+1),a
        ld bc,(bornes)
        ld a,(e1_et)
        dec a
        rst #20
        cp 2
        sbc a,a
        ld (liee),a
        ld hl,s_gliss
        and (hl)
        ld hl,(haut)
        jr nz,m_x34
        ld h,d
        ld l,e
        jr m_x35
m_x34:
        ds 4
m_x35:
        ld a,h
        cp c
        nop
        inc hl
        dec hl
        rst #08
        jr nc,m_x36
        ld h,c
        ld l,0
        jr m_x37
m_x36:
        ds 5
m_x37:
        ld a,h
        cp b
        jr c,m_x38
        ld h,b
        ld l,0
        jr m_x39
m_x38:
        ds 5
m_x39:
        ld (haut),hl
        ld a,(velo)
        ld b,a
        ld a,31
        sub b
        rst #20
        ld d,a
        ld a,(s_vamp)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld hl,s_vol
        add a,(hl)
        ld (att_note),a
        jr $+2
        rst #08
        ld a,(nf)
        sub 48
        ld d,a
        ld a,(s_psuivi)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld b,a
        ld hl,s_abase
        add a,(hl)
        rst #20
        ld (n_abase),a
        ld a,b
        ld hl,s_bbase
        add a,(hl)
        ld (n_bbase),a
        ld a,(nf)
        sub 60
        ld d,a
        ld a,(s_csuivi)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        rst #08
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld c,a
        ld a,(velo)
        sub 16
        ld d,a
        ld a,(s_cvel)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        rst #20
        ld a,b
        sub (hl)
        add a,c
        ld hl,s_coupe
        add a,(hl)
        ld (coupe_n),a
        ld a,(s_legato)
        ld hl,edite
        or (hl)
        ld (hl),0
        ld hl,liee
        and (hl)
        nop
        rst #08
        jp nz,m_x40
        ld a,(e1_et)
        or a
        ld a,(e1_att)
        jr nz,m_x41
        ld a,64
        jr m_x42
m_x41:
        ds 4
m_x42:
        ld l,a
        ld h,#4C
        ld h,(hl)
        ld l,0
        ld (e1_ph),hl
        rst #20
        ld a,1
        ld (e1_et),a
        ld (e2_et),a
        ld a,#43
        ld (m_e1+1),a
        ld a,64
        ld (e1_max),a
        ld a,(ctl+6)
        srl a
        ld b,a
        nop
        nop
        rst #08
        ld a,(s_att)
        add a,32
        sub b
        ld b,33
        cp b
        jr nc,m_x43
        ld a,b
m_x43:
        ld (e1_vit),a
        ld a,(s_att2)
        ld (e2_vit),a
        ld a,(e2)
        sub 63
        rst #20
        ld (e2_ecart),a
        ld a,63
        ld (e2_cible),a
        ld hl,0
        ld (e2_ph),hl
        ld (br_ph),hl
        ld (f_ph),hl
        jr $+2
        rst #08
        ld a,(s_lforet)
        or a
        jr z,m_x44
        ld (l_ph),hl
        jr m_x45
m_x44:
        ds 7
m_x45:
        ld a,(s_derive)
        or a
        jr nz,m_x46
        ld (derive),hl
        jr m_x47
m_x46:
        ds 7
m_x47:
        nop
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
m_x40:
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x31:
        ld a,(porte)
        or a
        jp nz,m_x48
        ld a,(e1_et)
        rst #20
        dec a
        cp 2
        jp nc,m_x49
        ld a,3
        ld (e1_et),a
        ld a,#44
        ld (m_e1+1),a
        ld a,(e1_att)
        add a,a
        add a,a
        ld h,a
        ld l,0
        inc hl
        dec hl
        rst #08
        ld (e1_ph),hl
        ld a,64
        ld (e1_max),a
        ld a,(ctl+7)
        srl a
        ld b,a
        ld a,(s_rel)
        add a,32
        sub b
        ld b,33
        cp b
        jr nc,m_x50
        ld a,b
m_x50:
        rst #20
        ld (e1_vit),a
        ld a,(e2)
        ld (e2_ecart),a
        xor a
        ld (e2_cible),a
        ld l,a
        ld h,a
        ld (e2_ph),hl
        ld a,2
        ld (e2_et),a
        nop
        rst #08
        ld a,(s_rel2)
        ld (e2_vit),a
        inc hl
        dec hl
        rst #38
        rst #20
        jr $+2
        jr $+2
m_x49:
        jr $+2
        jr $+2
        rst #38
        rst #08
        nop
        push hl
        pop hl
        rst #38
m_x48:
        ld a,(e1_et)
        rst #20
        or a
        jp nz,m_x51
        ld a,(muet)
        or a
        jr $+2
        rst #38
        rst #08
        nop
        inc hl
        dec hl
        jp nz,m_ecran
        inc hl
        dec hl
        rst #38
        rst #20
        inc hl
        dec hl
m_x51:
        jp m_vie
m_g_reglee:
        ld de,aff_e
        ld bc,#400
m_x209:
        ld a,(de)
        xor (hl)
        or c
        ld c,a
        ld a,(hl)
        ld (de),a
        inc hl
        inc de
        dec b
        nop
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        inc hl
        dec hl
        push hl
        pop hl
        jp nz,m_x209
        ld a,c
        or a
        jp z,m_x210
        ld hl,(gr_f)
        inc hl
        ld a,(hl)
        ld iyh,a
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_g_cadre
        ld hl,(gr_f)
        inc hl
        nop
        rst #20
        inc hl
        inc hl
        ld a,(hl)
        inc hl
        add a,(hl)
        ld (gr_v),a
        ld bc,#7FC7
        out (c),c
        ld a,1
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        rst #38
m_x210:
        ret
m_g_volume:
m_x211:
        add hl,de
        jp nc,m_x212
        ld a,(m_ge1+1)
        cp #44
        ld hl,#FFFF
        jp z,m_x213
        ld a,#44
        jr $+2
        rst #08
        ld (m_ge1+1),a
        ld a,(s_sus)
        ld (m_ge2+1),a
        ld a,(s_dec)
        add a,32
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,0
        nop
        nop
        rst #20
        push hl
        pop hl
        rst #38
m_x213:
        nop
        inc hl
        dec hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        nop
        ex (sp),hl
        ex (sp),hl
m_x212:
        ld c,h
m_ge1:
        ld b,#43
        ld a,(bc)
m_ge2:
        ld b,64
        cp b
        jr c,m_x214
        ld a,b
m_x214:
        ld (gr_v),a
        add a,#BA
        rst #08
        ld c,a
        ld b,#AD
        ld a,(bc)
        add a,iyh
        ld c,a
        ld b,#A6+1
        ld a,(bc)
        ld (ix+0),a
        inc ixl
        ld a,ixl
m_ge3:
        cp 0
        nop
        push hl
        pop hl
        rst #20
        nop
        inc hl
        dec hl
        jp nz,m_x211
        ret
m_g_deux:
m_x215:
        add hl,de
        jp nc,m_x216
        ld a,(m_gd1+1)
        ld hl,#FFFF
        or a
        jp p,m_x217
        ld a,(s_sus2)
        ld b,a
        add a,a
        rst #08
        ld (m_gd2+1),a
        ld a,63
        sub b
        ld (m_gd1+1),a
        ld a,(s_dec2)
        add a,32
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,0
        jr $+2
        rst #20
        jr $+2
        jr $+2
        rst #38
m_x217:
        jr $+2
        jr $+2
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        nop
        ex (sp),hl
        ex (sp),hl
m_x216:
        push hl
        push de
        ld l,h
        ld h,#45
        ld d,(hl)
m_gd1:
        ld e,0
        ld a,d
        add a,e
        rst #08
        ld l,a
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        pop de
        pop hl
m_gd2:
        add a,0
        srl a
        ld (gr_v),a
        add a,iyh
        ld c,a
        ld b,#A6+1
        nop
        rst #20
        ld a,(bc)
        add a,8
        ld (ix+0),a
        inc ixl
        ld a,ixl
m_gd3:
        cp 0
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        inc hl
        dec hl
        jp nz,m_x215
        ret
m_g_a:
        ld a,(m_fa1+1)
        ld d,a
        ld a,(m_bk+1)
        ld e,a
        ld hl,(aff_a)
        or a
        sbc hl,de
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_pareille
        ld (aff_a),de
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_image
m_g_b:
        ld a,(m_fb1+1)
        ld d,a
        ld a,(m_bk+1)
        ld e,a
        ld hl,(aff_b)
        or a
        sbc hl,de
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_pareille
        ld (aff_b),de
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_image
m_g_image:
        nop
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_g_cadre
        ld a,c
        ld iyh,a
        and 1
        add a,#A6
        ld h,a
        rst #20
        ld l,d
        ld a,b
        ld c,e
        ld b,#7F
        out (c),c
        ld b,l
        ld d,h
        cp 32
        ld hl,256*256/32
        jr z,m_x242
        ld hl,256*256/22
        jr m_x243
m_x242:
        ds 5
m_x243:
        ld sp,hl
        ld hl,0
        ds 6
        ex af,af'
        exx
m_h43:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 38
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 4
        jp m_g_releve
m_g_sortie:
        ld a,(muet)
        dec a
        ld b,a
        ld hl,aff_s
        or (hl)
        ld (hl),b
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_pareille
        nop
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_g_cadre
        ld a,(m_debj)
        ld c,a
        jr $+2
        rst #20
        ld a,(m_fin)
        sub c
        inc a
        ld l,a
        ld h,0
        ld d,h
        ld e,l
        add hl,hl
        add hl,hl
        ld a,b
        cp 32
        inc hl
        dec hl
        push hl
        pop hl
        rst #08
        jr z,m_x244
        add hl,de
        ld a,e
        srl a
        ld e,a
        add hl,de
        srl a
        srl a
        srl a
        ld e,a
        add hl,de
        jr m_x245
m_x244:
        add hl,hl
        ds 19
m_x245:
        ld a,(m_n+1)
        ld b,7
        rst #20
        cp b
        jr c,m_x246
        ld a,b
m_x246:
        rrca
        rrca
        rrca
        add a,16
        ld iyh,a
        ld b,#3D
        ld d,#AC
        ld sp,hl
        ld h,c
        ld l,0
        ds 15
        ex af,af'
        exx
m_h44:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 38
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 4
        jp m_g_releve
m_g_direct:
        ld hl,gr_k
        ld a,(hl)
        ld c,a
        inc a
        and 31
        ld (hl),a
        ld a,c
        add a,32
        ld l,a
        ld a,(vue)
        cp 3
        jp nz,m_x247
        jr $+2
        rst #08
        ld a,(e1_att)
        add a,#BA
        ld e,a
        ld d,#AD
        ld a,(de)
        add a,129
        ld e,a
        ld d,#A6+1
        ld a,(de)
        add a,8
        ld e,a
        ld d,79
        jp m_x248
m_x247:
        jr $+2
        rst #08
        ld a,(lfo)
        add a,192
        ld e,a
        ld d,#A6
        ld a,(de)
        ld e,a
        ld d,64
        ex (sp),hl
        ex (sp),hl
m_x248:
        ld h,#AE
        ld (hl),e
        inc l
        rst #20
        ld (hl),d
        ld a,c
        add a,48
        ld c,a
        ld b,0
        add a,2
        cp 48+33
        jr nz,m_x249
        dec a
m_x249:
        ld (m_gf2+1),a
        ld a,32-48&255
        ld (m_gi+1),a
        ld a,#0F
        ld (m_gc+1),a
        rst #08
        ld a,1
        ld (gr_dir),a
        jr $+2
        jr $+2
        rst #38
        rst #20
        nop
        jp m_g_colonnes
m_g_fiches:
        db #01,#40,#22,#DE,#38,#0F,#00,#10,#02,#40,#3A,#DC,#50,#0F,#00,#10,#05,#81,#22,#0A,#38,#0F,#00,#47,#06,#81,#3A,#08,#47,#0F,#09,#47
        db #04,#00,#22,#68,#50,#FF,#00,#6B,#01,#41,#30,#D0,#50,#0F,#00,#14,#02,#C0,#30,#F0,#50,#0F,#00,#40,#05,#C1,#30,#D0,#50,#0F,#00,#27
        db #06,#C1,#30,#D0,#43,#0F,#0D,#27,#07,#81,#30,#F0,#43,#0F,#0D,#4F,#00,#00,#30,#F0,#50,#0F,#00,#4F,#03,#41,#30,#D0,#50,#0F,#00,#14
        db #00,#00,#30,#F0,#50,#0F,#00,#40,#04,#00,#30,#5A,#50,#FF,#00,#6B,#08,#00,#22,#DE,#50,#0F,#00,#0B,#08,#20,#22,#0C,#50,#0F,#00,#2B
        db #08,#40,#22,#3A,#50,#0F,#00,#4B,#09,#00,#22,#68,#50,#FF,#00,#6F,#08,#00,#30,#D0,#50,#0F,#00,#0B,#08,#20,#30,#FE,#50,#0F,#00,#2B
        db #08,#40,#30,#2C,#50,#0F,#00,#4B,#09,#00,#30,#5A,#50,#FF,#00,#6F
m_g_releveurs:
        dw m_g_rien,m_g_a,m_g_b,m_g_lfo,m_g_sortie,m_g_filtre,m_g_env,m_g_env2,m_g_voix,m_g_melange
m_e_origine:
        ld a,(rep_n)
        or a
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nz,m_c_rien
        ld (message),a
        dec a
        ld (son),a
        ld hl,sale
        set 2,(hl)
        ld hl,sale+3
        set 26-24,(hl)
        ld a,(vue)
        rst #08
        cp 5
        jr $+2
        push hl
        pop hl
        rst #38
        rst #20
        nop
        jp z,m_c_rien
        nop
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_c_rangees
m_e_ligne:
        ld d,b
        ld a,(sel)
        ld e,a
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_marque
m_x485:
        ld a,e
        add a,d
        jp p,m_x486
        ld a,17
        jr m_x487
m_x486:
        ds 5
m_x487:
        cp 18
        jr c,m_x488
        xor a
m_x488:
        rst #08
        ld e,a
        inc hl
        dec hl
        push hl
        pop hl
        rst #38
        rst #20
        jr $+2
        call m_code
        dec a
        cp 127
        inc hl
        dec hl
        rst #38
        rst #20
        nop
        ex (sp),hl
        ex (sp),hl
        jp nc,m_x485
        ld a,e
        ld (sel),a
        jr $+2
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_marque
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_e_valeur:
        ld a,b
        ld (sens),a
        ld d,a
        ld a,(rep_n)
        cp 12
        ld a,b
        jr c,m_x489
        add a,a
        add a,a
        ld d,a
        jr m_x490
m_x489:
        ds 5
m_x490:
        ld a,c
        cp 12
        ld a,b
        nop
        nop
        rst #08
        jr c,m_x491
        add a,a
        add a,a
        add a,b
        add a,a
        ld d,a
        jr m_x492
m_x491:
        ds 7
m_x492:
        ld a,d
        ld (pas),a
        ld a,(sel)
        ex (sp),hl
        ex (sp),hl
        rst #20
        jr $+2
        call m_code
        push hl
        pop hl
        rst #38
        rst #20
        jr $+2
        call m_fiche
        ld a,(ix+5)
        add a,a
        ld l,a
        ld h,0
        ld de,m_formats
        add hl,de
        ld a,(hl)
        rst #20
        inc hl
        ld h,(hl)
        ld l,a
        ld a,(ix+2)
        add a,s_banque&255
        ld e,a
        ld d,s_banque>>8
        ld a,(de)
        ld (avant),a
        jr $+2
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        jp (hl)
m_v_mot:
        ld a,(sens)
        ld (pas),a
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_v_nombre
m_v_baisse:
        ld a,(pas)
        neg
        ld (pas),a
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_v_nombre
m_v_nombre:
        ld a,(avant)
        add a,128
        ld hl,pas
        add a,(hl)
        ld b,(ix+3)
        cp b
        jr nc,m_x493
        ld a,b
m_x493:
        ld b,(ix+4)
        nop
        nop
        rst #08
        cp b
        jr c,m_x494
        ld a,b
m_x494:
        sub 128
        ld (de),a
        ld a,(ix+5)
        cp 1
        ld a,(ix+6)
        jr z,m_x495
        xor a
m_x495:
        or a
        jp z,m_x496
        dec a
        ld hl,s_plfo
        rst #20
        jr z,m_x497
        ld hl,s_cenv
        jr m_x498
m_x497:
        ds 5
m_x498:
        ld b,0
        ld a,(hl)
        inc hl
        or a
        jp p,m_x499
        neg
        jr m_x500
m_x499:
        ds 5
m_x500:
        add a,b
        ld b,a
        ld a,(hl)
        inc hl
        or a
        nop
        rst #08
        jp p,m_x501
        neg
        jr m_x502
m_x501:
        ds 5
m_x502:
        add a,b
        ld b,a
        ld a,(hl)
        inc hl
        or a
        jp p,m_x503
        neg
        jr m_x504
m_x503:
        ds 5
m_x504:
        add a,b
        ld b,a
        cp 64
        inc hl
        dec hl
        rst #20
        jr c,m_x505
        ld a,(avant)
        ld (de),a
        jr m_x506
m_x505:
        ds 8
m_x506:
        nop
        rst #38
        rst #08
        nop
        push hl
        pop hl
        rst #38
m_x496:
        inc hl
        dec hl
        rst #20
        nop
        jp m_v_fait
m_v_phase:
        ld a,(pas)
        add a,a
        add a,a
        ld hl,avant
        add a,(hl)
        ld (de),a
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_v_fait
m_v_temps:
        ld a,(avant)
        ld c,a
        ld a,(ix+5)
        cp 4
        jr nz,m_x507
        ld a,(ix+4)
        sub c
        jr m_x508
m_x507:
        ld a,c
        sub (ix+3)
        ds 2
m_x508:
        ld b,a
        ld a,c
        or a
        nop
        rst #08
        jr nz,m_x509
        ld b,#FE
        jr m_x510
m_x509:
        ds 4
m_x510:
        ld a,(pas)
        add a,a
        add a,b
        cp #C0
        jp c,m_x511
        xor a
        ld b,(ix+6)
        bit 7,b
        jp z,m_x512
        ld (de),a
        rst #20
        nop
        jp m_v_fait
m_x512:
        nop
        nop
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
m_x511:
        ld c,a
        ld a,(ix+4)
        sub (ix+3)
        ld b,a
        ld a,c
        rst #20
        cp b
        jr c,m_x513
        ld a,b
m_x513:
        ld c,a
        ld a,(ix+5)
        cp 4
        jr nz,m_x514
        ld a,(ix+4)
        sub c
        jr m_x515
m_x514:
        ld a,(ix+3)
        add a,c
        ds 2
m_x515:
        ld (de),a
        jr $+2
        jr $+2
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_v_fait
m_v_famille:
        nop
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_famille
        nop
        rst #08
        ld a,(sens)
        add a,b
        jp p,m_x516
        ld a,11-1
        jr m_x517
m_x516:
        ds 5
m_x517:
        cp 11
        jr c,m_x518
        xor a
m_x518:
        ld c,a
        ld a,b
        add a,a
        add a,a
        add a,144+3
        ld l,a
        ld h,177
        ld b,(hl)
        ld a,c
        add a,a
        rst #20
        add a,a
        add a,144
        ld l,a
        ld a,(hl)
        inc l
        ld c,a
        ld a,(s_banque)
        cp c
        ld a,c
        ld (s_banque),a
        jp z,m_x519
        ld a,(hl)
        inc l
        ld (s_apage),a
        jr $+2
        rst #08
        ld (s_bpage),a
        ld a,(hl)
        dec l
        ld (s_amax),a
        ld (s_bmax),a
        xor a
        ld (s_abase),a
        ld (s_bbase),a
        push hl
        pop hl
        rst #20
        nop
        nop
        rst #38
m_x519:
        ld a,(hl)
        inc l
        ld (de),a
        inc e
        xor a
        ld (de),a
        inc e
        rst #08
        ld a,(hl)
        inc l
        ld (de),a
        ld a,(ix+6)
        or a
        jp nz,m_x520
        ld a,b
        sub (hl)
        ld hl,s_transp
        add a,(hl)
        add a,128
        ld b,128-24
        cp b
        jr nc,m_x521
        ld a,b
m_x521:
        nop
        rst #20
        ld b,128+24
        cp b
        jr c,m_x522
        ld a,b
m_x522:
        sub 128
        ld (hl),a
        nop
        nop
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
m_x520:
        ld hl,sale+1
        ld a,(hl)
        or #3E
        ld (hl),a
        nop
        push hl
        pop hl
        rst #20
        nop
        jp m_v_fait
m_v_image:
        dec e
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_famille
        ld a,b
        rst #08
        add a,a
        add a,a
        add a,144+1
        ld l,a
        ld h,177
        ld a,(de)
        sub (hl)
        ld c,a
        inc e
        ld a,(de)
        srl a
        add a,c
        ld b,a
        ld a,(pas)
        add a,b
        jp p,m_x523
        xor a
        jr m_x524
m_x523:
        ds 4
m_x524:
        rst #20
        add a,a
        ld c,a
        ld a,(hl)
        inc l
        ld b,(hl)
        dec e
        ld (de),a
        inc e
        ld a,c
        cp b
        jr c,m_x525
        ld a,b
m_x525:
        ld (de),a
        inc e
        ld a,b
        ld (de),a
        nop
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_v_fait
m_v_fait:
        ld a,1
        ld (maj),a
        ld (edite),a
        ld (modif),a
        ld hl,sale
        set 2,(hl)
        ld a,(sel)
        nop
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_marque
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_c_quitter:
        jp m_quitter
m_j_disque:
        jp m_disque

m_quitter:                      ; ESC : silence, puis le CPC redémarre
        ld sp,#C000
        ld hl,qu_puce
        call puce_met
        ld bc,#7FC0             ; la mémoire normale, puis la ROM du bas
        out (c),c
        ld bc,#7F89
        out (c),c
        jp 0
puce_met:                       ; HL = registre, valeur... #FF
        ld a,(hl)
        inc hl
        cp #FF
        ret z
        ld b,#F4
        out (c),a
        ld bc,#F6C0
        out (c),c
        out (c),0
        ld b,#F4
        ld a,(hl)
        inc hl
        out (c),a
        ld bc,#F680
        out (c),c
        out (c),0
        jr puce_met
qu_puce: db 7,#3F, 8,0, 9,0, 10,0, #FF
DQ_PERSO  equ #7C00
DQ_LG     equ 61
DQ_TAMPON equ #3D00
DQ_GRAINE equ #A5
; ============================================================================
; disque.asm : enregistrer la banque de l'utilisateur (16 sons, 1 Ko)
;
; Elle va dans USER.BNK, sur la disquette qui est dans le lecteur.  AMSDOS a
; disparu de la mémoire : ce programme parle directement au contrôleur (µPD765).
; Le fichier est déjà sur la disquette ; ses trois secteurs sont lus, modifiés,
; écrits, puis relus et comparés.  Le reste de la disquette n'est jamais touché.
;
; Le son est coupé pendant ces quelques secondes, puis le moteur redémarre.
; Placé dans la partie haute du moteur par tools/gen_moteur.py, qui définit :
;   DQ_PERSO  la banque en mémoire       DQ_LG      octets d'un son, nom compris
;   DQ_TAMPON 512 octets (l'onde et son brouillon : le moteur les refera)
;   DQ_GRAINE début de la somme
;
; Format DATA : 9 secteurs de 512 octets par piste, de #C1 à #C9 ; un bloc = deux
; secteurs ; le catalogue occupe les quatre premiers secteurs.
; ============================================================================
DQ_BON    equ 2                 ; les messages (tools/textes.py)
DQ_ABSENT equ 3
DQ_PROTEGE equ 4
DQ_SANS   equ 5
DQ_ERREUR equ 6
DQ_LIRE   equ #46
DQ_ECRIRE equ #45

m_disque:
        ld sp,#C000
        ld hl,qu_puce+2         ; silence (le mélangeur, lui, garde ses réglages)
        call puce_met
        ld a,(place)            ; le son en cours prend sa place dans la banque
        ld h,a
        ld l,0
        srl h
        rr l
        srl h
        rr l
        ld de,DQ_PERSO
        add hl,de
        ex de,hl
        ld hl,s_banque
        ld bc,DQ_LG
        ldir
        ld hl,DQ_PERSO          ; le dernier octet ajuste la somme (voir src/loader.asm)
        ld bc,1023
        ld a,DQ_GRAINE
dq_1:   add a,(hl)
        rlca
        cpi
        jp pe,dq_1
        neg
        ld (hl),a

        ld bc,#FA7E             ; le moteur du lecteur, un peu plus d'une seconde pour prendre sa vitesse
        ld a,1
        out (c),a
        ld hl,#8000
        ld d,3
dq_att: dec hl
        ld a,h
        or l
        jr nz,dq_att
        dec d
        jr nz,dq_att
        ld hl,dq_regle
        ld d,3
        call dq_ordre
        call dq_zero
        jp nz,dq_fin
        ld l,0                  ; le catalogue
dq_2:   push hl
        ld h,0
        ld a,DQ_LIRE
        call dq_acces
        pop hl
        jr nz,dq_fin
        push hl
        ld hl,DQ_TAMPON
        ld b,16
dq_3:   push bc
        push hl
        ld a,(hl)
        cp 16
        jr nc,dq_5              ; (place vide)
        inc hl
        ld de,dq_nom
        ld b,12
dq_4:   ld a,(de)               ; (et le début du fichier : le douzième octet est 0)
        xor (hl)
        and #7F
        jr nz,dq_5
        inc hl
        inc de
        djnz dq_4
        inc hl
        inc hl
        ld a,(hl)               ; sa longueur
        cp 9
        jr c,dq_5
        inc hl
        ld e,(hl)               ; ses deux blocs
        inc hl
        ld d,(hl)
        ld (dq_blocs),de
        jr dq_6                 ; (la pile sera refaite)
dq_5:   pop hl
        ld de,32
        add hl,de
        pop bc
        djnz dq_3
        pop hl
        inc l
        ld a,l
        cp 4
        jr nz,dq_2
        ld a,DQ_SANS
        jr dq_fin

dq_6:   xor a                   ; les trois secteurs du fichier
dq_7:   ld (dq_rang),a
        ld a,DQ_LIRE
        call dq_fichier
        jr nz,dq_fin
        call dq_part
        ldir
        ld a,DQ_ECRIRE
        call dq_fichier
        jr nz,dq_fin
        ld a,DQ_LIRE
        call dq_fichier
        jr nz,dq_fin
        call dq_part
dq_8:   ld a,(de)
        inc de
        cpi
        ld a,DQ_ERREUR
        jr nz,dq_fin
        jp pe,dq_8
        ld a,(dq_rang)
        inc a
        cp 3
        jr nz,dq_7
        ld a,DQ_BON

dq_fin: ld (message),a
        ld bc,#FA7E
        out (c),0               ; le moteur s'arrête
        ld hl,sale              ; à refaire : le nom du son, la liste, le message (tools/gen_fenetre.py)
        set 2,(hl)
        ld hl,#FFFF
        ld (sale+1),hl
        ld a,7
        ld (sale+3),a
        ld a,(place)            ; le son en cours est maintenant celui de la banque
        add a,112
        ld (son),a
        ld (aff_son),a
        ld (ctl+2),a
        ld hl,dq_zeros          ; rien ne joue, rien n'attend
dq_9:   ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,d
        or a
        jr z,dq_10
        xor a
        ld (de),a
        jr dq_9
dq_10:  inc a
        ld (muet),a
        ld a,3                  ; et le Pro Micro sera appelé tout de suite
        ld (veille),a
        ld a,64
        ld (e1_att),a
        ld hl,#FFFF             ; la puce sera réglée de nouveau
        ld (e_ay),hl
        ld (e_ay+2),hl
        jp moteur

; Le secteur numéro (dq_rang) du fichier ; A = DQ_LIRE ou DQ_ECRIRE
dq_fichier:
        ld (dq_cmd),a
        ld a,(dq_rang)
        ld c,a
        srl a
        ld e,a
        ld d,0
        ld hl,dq_blocs
        add hl,de
        ld l,(hl)
        ld h,d
        add hl,hl
        ld a,c
        and 1
        or l
        ld l,a
        ld a,(dq_cmd)
; Le secteur HL, compté depuis le début du disque.  -> Z : fait ; sinon A = le message
dq_acces:
        ld (dq_cmd),a
        ld de,9
        ld b,0
da_1:   or a
        sbc hl,de
        jr c,da_2
        inc b
        jr da_1
da_2:   ld a,l
        add a,#C1+9
        ld (dq_cmd+4),a
        ld (dq_cmd+6),a
        ld a,b
        ld (dq_cmd+2),a
        ld (dq_va+2),a
        ld b,6                  ; six essais, un sur deux en repassant par la piste 0
da_3:   push bc
        bit 0,b
        call nz,dq_zero
        call dq_aller
        call z,dq_transfert
        pop bc
        ret z
        cp DQ_ERREUR
        jr nz,da_4
        djnz da_3
da_4:   or a
        ret

; Quelle part de la banque va dans ce secteur : HL = où, DE = place dans le tampon, BC = combien
dq_part:
        ld a,(dq_rang)
        add a,a
        ld c,a
        add a,a
        add a,c
        ld e,a
        ld d,0
        ld hl,dq_parts
        add hl,de
        ld c,(hl)
        inc hl
        ld b,(hl)
        inc hl
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        ret

; Déplacer la tête.  -> Z : fait ; sinon A = le message
dq_zero:
        ld hl,dq_retour
        ld d,2
        jr dz_1
dq_aller:
        ld hl,dq_va
        ld d,3
dz_1:   call dq_ordre
        ld hl,2000              ; deux secondes au plus
dz_2:   push hl
        ld b,0                  ; (une milliseconde)
dz_3:   djnz dz_3
        ld a,8                  ; arrivée ?
        call dq_envoi
        call dq_resultat
        pop hl
        ld a,(dq_res)
        bit 5,a
        jr nz,dz_4
        dec hl
        ld a,h
        or l
        jr nz,dz_2
        jr dt_err
dz_4:   ld b,60                 ; quinze millisecondes de repos
dz_5:   push bc
        ld b,64
dz_6:   djnz dz_6
        pop bc
        djnz dz_5
        bit 3,a
        jr nz,dt_abs
        and #C0
        ret z
dt_err: ld a,DQ_ERREUR
        or a
        ret
dt_abs: ld a,DQ_ABSENT
        or a
        ret

; L'ordre dq_cmd, avec DQ_TAMPON.  -> Z : fait ; sinon A = le message
dq_transfert:
        ld hl,dt_lit
        ld a,(dq_cmd)
        rra
        jr nc,dt_1
        ld hl,dt_ecrit
dt_1:   ld (dt_saut+1),hl
        ld hl,dq_cmd
        ld d,9
        call dq_ordre
        ld hl,DQ_TAMPON
        ld bc,#FB7E
        ld de,0                 ; le début du secteur : 0,7 s au plus (trois tours et demi)
dt_2:   in a,(c)
dt_saut: jp m,dt_lit
        dec e
        jr nz,dt_2
        dec d
        jr nz,dt_2
        ld b,#FA                ; rien : le moteur coupé, le contrôleur renonce
        out (c),0
        jr dt_fin
dt_3:   in a,(c)                ; un octet toutes les 32 µs
        jp p,dt_3
dt_lit: and #20                 ; (à 0 : c'est fini)
        jr z,dt_fin
        inc c
        ini
        inc b
        dec c
        jr dt_3
dt_4:   in a,(c)
        jp p,dt_4
dt_ecrit:
        and #20
        jr z,dt_fin
        inc c
        inc b
        outi
        dec c
        jr dt_4
dt_fin: call dq_resultat
        jr c,dt_abs
        ld hl,dq_res
        ld a,(hl)
        inc hl
        bit 3,a                 ; le lecteur n'est pas prêt
        jr nz,dt_abs
        and #C0
        ret z
        ld a,(hl)
        inc hl
        bit 1,a
        jr nz,dt_pro
        xor #80                 ; (« fin de piste » : sur un CPC, c'est la fin normale)
        or (hl)
        ret z
        jr dt_err
dt_pro: ld a,DQ_PROTEGE
        or a
        ret

; D octets, depuis HL, vers le contrôleur
dq_ordre:
        ld a,(hl)
        inc hl
        call dq_envoi
        dec d
        jr nz,dq_ordre
        ret
dq_envoi:                       ; A vers le contrôleur (perd B, C, E)
        ld e,a
        ld bc,#FB7E
        push de
        ld d,0
dv_1:   in a,(c)
        add a,a
        jr c,dv_2
        dec d
        jr nz,dv_1
        jr dv_3                 ; (il ne répond pas : la suite le dira)
dv_2:   add a,a
        jr c,dv_3
        inc c
        out (c),e
dv_3:   pop de
        ld a,5
dv_4:   dec a
        jr nz,dv_4
        ret

dq_resultat:                    ; la réponse du contrôleur, dans dq_res ; retenue : il ne répond pas
        ld hl,dq_res
        ld bc,#FB7E
        ld de,0
dr_1:   in a,(c)
        cp #C0
        jr nc,dr_2
        dec de
        ld a,d
        or e
        jr nz,dr_1
        scf
        ret
dr_2:   inc c
        ini
        inc b
        dec c
        ld a,5
dr_3:   dec a
        jr nz,dr_3
        in a,(c)
        and #10                 ; (encore un octet ?)
        jr nz,dr_1
        ret

dq_regle:  db 3,#A1,3           ; un pas en 12 ms ; pas de DMA
dq_retour: db 7,0               ; l'ordre et le lecteur (écrit par src/demarrage.asm)
dq_va:     db #0F,0,0
dq_cmd:    db DQ_LIRE,0,0,0,#C1,2,#C1,#2A,#FF
dq_res:    ds 8
dq_rang:   db 0
dq_blocs:  dw 0
dq_parts:  dw 384,DQ_TAMPON+128,DQ_PERSO
           dw 512,DQ_TAMPON,DQ_PERSO+384
           dw 128,DQ_TAMPON,DQ_PERSO+896
dq_nom:    db "USER    BNK",0
dq_zeros:  dw modif,enreg,cmd,frappe,rep_c,porte,touche,neuve,etape,e1_et,e2_et,lien_ok,0

m_fin_haut:
        assert $ <= #A400
        org #B400
m_g_cadre:
        ld hl,(gr_f)
        inc hl
        inc hl
        ld b,(hl)
        inc hl
        ld a,(hl)
        add a,b
        ld ixl,a
        ld ixh,#AE
        inc hl
        rst #08
        ld a,(hl)
        inc hl
        inc hl
        add a,(hl)
        sub b
        ld b,a
        add a,3
        and #FC
        add a,ixl
        ld (m_gf+1),a
        ret
m_g_quarante:
        ld b,3
m_x207:
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        rst #08
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        ld (hl),c
        inc l
        dec b
        jr $+2
        rst #20
        push hl
        pop hl
        jp nz,m_x207
        ret
m_g_carre:
        ld d,0
        ld b,10
m_x208:
        ld a,d
        add a,e
        ld d,a
        rla
        sbc a,a
        and c
        add a,(hl)
        ld (hl),a
        inc l
        ld a,d
        add a,e
        ld d,a
        rla
        sbc a,a
        and c
        add a,(hl)
        rst #08
        ld (hl),a
        inc l
        ld a,d
        add a,e
        ld d,a
        rla
        sbc a,a
        and c
        add a,(hl)
        ld (hl),a
        inc l
        ld a,d
        add a,e
        ld d,a
        rla
        sbc a,a
        and c
        add a,(hl)
        ld (hl),a
        inc l
        ld a,d
        add a,e
        ld d,a
        rla
        sbc a,a
        and c
        rst #20
        add a,(hl)
        ld (hl),a
        inc l
        dec b
        jr $+2
        jp nz,m_x208
        ret
m_g_colonnes:
m_x218:
        ld a,c
m_gi:
        add a,0
        ld l,a
        ld h,#AD
        ld a,(hl)
        inc h
        ld e,(hl)
        sub e
        dec h
        ld (hl),e
        jr nc,m_x219
        neg
        ld d,a
        ld a,e
        sub d
        ld l,a
        jr m_x220
m_x219:
        ld d,a
        ld l,e
        ds 6
m_x220:
        ld h,#52
        add hl,hl
        ds 1
        exx
m_h38:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld sp,hl
m_gc:
        ld e,0
        ld a,d
        cp 6
        jp c,m_x221
m_x222:
        pop hl
        add hl,bc
        ld a,(hl)
        xor e
        ld (hl),a
        pop hl
        add hl,bc
        ld a,(hl)
        xor e
        ld (hl),a
        pop hl
        add hl,bc
        ds 2
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(hl)
        xor e
        ld (hl),a
        pop hl
        add hl,bc
        ld a,(hl)
        xor e
        ld (hl),a
        pop hl
        add hl,bc
        ld a,(hl)
        xor e
        ld (hl),a
        pop hl
        add hl,bc
        ld a,(hl)
        xor e
        ld (hl),a
        dec iyl
        exx
m_h39:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,d
        sub 6
        ld d,a
        cp 6
        ds 1
        jp nc,m_x222
m_x221:
        ld a,d
        or a
        jp z,m_x223
        pop hl
        add hl,bc
        ld a,(hl)
        xor e
        ld (hl),a
        dec d
        jr nz,m_x224
        ld e,d
m_x224:
        pop hl
        add hl,bc
        ld a,(hl)
        xor e
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld (hl),a
        dec d
        jr nz,m_x225
        ld e,d
m_x225:
        pop hl
        add hl,bc
        ld a,(hl)
        xor e
        ld (hl),a
        dec d
        jr nz,m_x226
        ld e,d
m_x226:
        pop hl
        add hl,bc
        ld a,(hl)
        xor e
        ld (hl),a
        dec d
        jr nz,m_x227
        ld e,d
m_x227:
        pop hl
        exx
m_h40:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        add hl,bc
        ld a,(hl)
        xor e
        ld (hl),a
        dec d
        jr nz,m_x228
        ld e,d
m_x228:
        ds 3
m_x223:
        inc c
        ld a,c
m_gf2:
        cp 0
        jp z,m_g_finie
        dec iyl
        ds 15
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 4
        jp p,m_x218
        ld sp,#C000
        ld a,c
        ld (gr_x),a
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_g_finie:
        ld sp,#C000
        ld a,(gr_dir)
        or a
        jp z,m_x229
        xor a
        nop
        rst #20
        ld (gr_dir),a
        nop
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_suite
m_x229:
        nop
        nop
        rst #20
        ld hl,gr_2
        ld a,(hl)
        ld (hl),0
        or a
        jp z,m_x230
        ld hl,gr_fin
        add a,(hl)
        ld (hl),a
        inc hl
        ld (hl),#FF
        jp m_x231
m_x230:
        ld c,a
        nop
        nop
        ex (sp),hl
        ex (sp),hl
m_x231:
        ld a,c
        jr $+2
        rst #08
        ld (gr_x),a
        jr $+2
        push hl
        pop hl
        rst #38
        jp m_echange
m_g_releve:
m_x232:
        ld c,h
        ld a,(bc)
        add hl,sp
        add a,iyh
        ld e,a
        ld a,(de)
        ld (ix+0),a
        ld c,h
        ld a,(bc)
        add hl,sp
        add a,iyh
        ld e,a
        ld a,(de)
        ld (ix+1),a
        exx
m_h41:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld c,h
        ld a,(bc)
        add hl,sp
        add a,iyh
        ld e,a
        ld a,(de)
        ld (ix+2),a
        ld c,h
        ld a,(bc)
        add hl,sp
        add a,iyh
        ld e,a
        ld a,(de)
        ld (ix+3),a
        ld a,ixl
        add a,4
        ld ixl,a
        ds 1
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
m_gf:
        cp 0
        ds 2
        jp nz,m_x232
        ld sp,#C000
        ld bc,#7FC0
        out (c),c
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_pose
m_j_suite:
        ld a,(muet)
        neg
        and 16
        ld hl,gr_b
        or (hl)
        ld iyl,a
        ld a,(gr_mod)
        or a
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nz,m_g_direct
        ld a,(gr_x)
        or a
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_suivante
        ld c,a
        ld b,0
        ld a,(gr_d)
        ld (m_gi+1),a
        ld hl,(gr_fin)
        ld a,l
        ld (m_gf2+1),a
        ld a,h
        ld (m_gc+1),a
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_colonnes
m_g_suite:
        ld a,(gr_x)
        or a
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_suivante
        ld c,a
        ld b,0
        ld a,(gr_d)
        ld (m_gi+1),a
        ld hl,(gr_fin)
        ld a,l
        ld (m_gf2+1),a
        ld a,h
        ld (m_gc+1),a
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_colonnes
m_g_suivante:
        ld hl,(gr_l)
        ld a,(hl)
        inc a
        jr nz,m_x233
        ld a,10
        ld (gr_b),a
        ld hl,(gr_debut)
        jr m_x234
m_x233:
        ds 13
m_x234:
        ld a,(hl)
        inc l
        rst #08
        ld (gr_l),hl
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,m_g_fiches
        add hl,de
        ld (gr_f),hl
        ld a,(hl)
        nop
        rst #20
        inc hl
        ld c,(hl)
        add a,a
        ld l,a
        ld h,0
        ld de,m_g_releveurs
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        jr $+2
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        jp (hl)
m_g_pareille:
        ld a,(muet)
        neg
        cpl
        and iyl
        sub 4
        ld iyl,a
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nc,m_g_suivante
        nop
        push hl
        pop hl
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_g_pose:
        ld hl,(gr_f)
        inc hl
        inc hl
        ld de,gr_x
        ldi
        ldi
        ldi
        rst #08
        ldi
        ldi
        ld a,(muet)
        or a
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        jp nz,m_g_suite
        nop
        push hl
        pop hl
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_g_rien:
        nop
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_suivante
m_g_fin:
        nop
        push hl
        pop hl
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_g_lfo:
        ld a,(s_lfof)
        add a,#46
        ld d,a
        ld e,#C7
        ld hl,(aff_a)
        or a
        sbc hl,de
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_pareille
        ld (aff_a),de
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_image
m_g_filtre:
        ld a,(s_type)
        add a,a
        add a,a
        add a,a
        ld d,a
        ld hl,dcad
        ld a,(m_fl2+1)
        sub #40
        sub (hl)
        jr nc,m_x235
        xor a
m_x235:
        ld e,a
        ld a,(m_flq+1)
        rst #08
        and 15
        ld b,a
        srl a
        or d
        ld d,a
        ld a,b
        cp 15
        jr nz,m_x236
        ld de,#007F
        jr m_x237
m_x236:
        ds 5
m_x237:
        ld hl,(aff_f)
        or a
        sbc hl,de
        jr $+2
        rst #20
        nop
        jp z,m_g_pareille
        ld (aff_f),de
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_g_cadre
        ld a,c
        ld iyh,a
        ld c,b
        ld a,d
        ld d,0
        ld h,e
        rst #20
        ld l,d
        srl h
        rr l
        sbc hl,de
        ld b,a
        ex de,hl
        ld hl,7944
        or a
        sbc hl,de
        ld a,b
        and 3
        rrca
        rrca
        add a,h
        ld h,a
        ld a,b
        rrca
        rrca
        and 3
        rst #08
        add a,#A8
        ld b,a
        ld a,c
        cp 32
        ld de,259
        jr z,m_x238
        ld de,383
        jr m_x239
m_x238:
        ds 5
m_x239:
        ld a,(aff_f)
        inc a
        nop
        nop
        push hl
        pop hl
        rst #20
        jp p,m_x240
        ld h,d
        ld l,d
        ld de,0
        ld h,d
        ld l,d
        jr m_x241
m_x240:
        ds 10
m_x241:
        ex de,hl
        ld sp,hl
        ex de,hl
        ld d,#A6+1
        ds 16
        ex af,af'
        exx
m_h42:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 38
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 4
        jp m_g_releve
m_g_env:
        ld hl,s_att
        nop
        inc hl
        dec hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_g_reglee
        or a
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_pareille
        ld a,(gr_v)
        ld (m_ge3+1),a
        ld a,(s_att)
        add a,32
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,1
        ld a,#43
        rst #08
        ld (m_ge1+1),a
        ld a,64
        ld (m_ge2+1),a
        nop
        nop
        rst #38
        rst #20
        jr $+2
        call m_g_volume
        ld a,(s_rel)
        add a,32
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld a,(gr_v)
        add a,a
        add a,a
        rst #08
        ld h,a
        ld l,0
        ld a,64
        ld (m_ge2+1),a
        ld a,#44
        ld (m_ge1+1),a
        ld a,(m_gf+1)
        ld (m_ge3+1),a
        nop
        push hl
        pop hl
        rst #20
        jr $+2
        call m_g_volume
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_pose
m_g_env2:
        ld hl,s_att2
        nop
        inc hl
        dec hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_g_reglee
        or a
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_pareille
        ld a,(gr_v)
        ld (m_gd3+1),a
        ld a,(s_att2)
        add a,32
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,1
        ld a,-63
        rst #08
        ld (m_gd1+1),a
        ld a,126
        ld (m_gd2+1),a
        nop
        nop
        rst #38
        rst #20
        jr $+2
        call m_g_deux
        ld a,(s_rel2)
        add a,32
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld a,(gr_v)
        nop
        nop
        rst #08
        ld (m_gd1+1),a
        xor a
        ld (m_gd2+1),a
        ld h,a
        ld l,a
        ld a,(m_gf+1)
        ld (m_gd3+1),a
        ex (sp),hl
        ex (sp),hl
        rst #20
        jr $+2
        call m_g_deux
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_pose
m_g_voix:
        ld b,0
        ld hl,#3F00+17
        add hl,bc
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld hl,#3F00+22
        add hl,bc
        ld b,(hl)
        ex de,hl
        add hl,hl
        nop
        rst #08
        add hl,hl
        add hl,hl
        add hl,hl
        ld l,h
        ld h,0
        ld de,m_g_notes
        add hl,de
        ld e,(hl)
        ld d,b
        ld a,c
        rrca
        rrca
        rrca
        rrca
        ld c,a
        ld b,0
        nop
        nop
        rst #20
        ld hl,aff_v
        add hl,bc
        ld a,(hl)
        cp e
        ld (hl),e
        inc hl
        ld a,(hl)
        ld (hl),d
        jr nz,m_x250
        cp d
m_x250:
        inc hl
        dec hl
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_pareille
        ld a,1
        ld (aff_m),a
        ld a,(vue)
        cp 5
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_fin
        ld a,d
        inc a
        ld c,a
        add a,a
        add a,a
        add a,c
        srl a
        srl a
        srl a
        ld d,a
        ld hl,(gr_f)
        inc hl
        inc hl
        ld a,(hl)
        inc hl
        nop
        rst #08
        add a,(hl)
        ld bc,4
        add hl,bc
        ld c,(hl)
        ld l,a
        ld h,#AE
        ld a,c
        sub d
        ld c,a
        ld a,d
        or a
        jr nz,m_x251
        inc c
m_x251:
        push hl
        push de
        nop
        nop
        rst #20
        jr $+2
        call m_g_quarante
        pop de
        pop hl
        ld c,d
        sla c
        nop
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_g_carre
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_pose
m_g_melange:
        ld a,(aff_m)
        or a
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_g_pareille
        ld hl,(gr_l)
        dec l
        ld (gr_l),hl
        ld a,(gr_m)
        or a
        jp nz,m_x252
        ld a,(aff_v+1)
        inc a
        srl a
        nop
        rst #08
        srl a
        ld b,a
        ld a,(aff_v+3)
        inc a
        srl a
        srl a
        add a,b
        ld b,a
        ld a,(aff_v+5)
        inc a
        srl a
        srl a
        add a,b
        ld b,a
        cpl
        and 1
        sub b
        ld b,a
        nop
        rst #20
        ld hl,(gr_f)
        ld de,7
        add hl,de
        ld a,(hl)
        add a,b
        ld c,a
        ld hl,#AE00+138
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_g_quarante
        jr $+2
        push hl
        pop hl
m_x252:
        ld a,(gr_m)
        add a,a
        ld c,a
        ld b,0
        rst #08
        ld hl,aff_v
        add hl,bc
        ld e,(hl)
        inc hl
        ld a,(hl)
        inc a
        srl a
        srl a
        add a,a
        ld c,a
        ld hl,#AE00+138
        nop
        nop
        push hl
        pop hl
        rst #20
        jr $+2
        call m_g_carre
        ld hl,gr_m
        ld a,(hl)
        inc a
        ld (hl),a
        cp 3
        jr $+2
        jr $+2
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nz,m_g_fin
        xor a
        ld (hl),a
        ld (aff_m),a
        ld hl,(gr_l)
        inc l
        ld (gr_l),hl
        nop
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_g_pose
m_c_courbes:
        xor a
        ld (gr_x),a
        ld (gr_m),a
        ld (gr_k),a
        dec a
        ld l,a
        ld h,a
        ld (aff_a),hl
        ld (aff_b),hl
        nop
        rst #08
        ld (aff_f),hl
        ld (aff_e),hl
        ld (aff_e+2),hl
        ld (aff_v),hl
        ld (aff_v+2),hl
        ld (aff_v+4),hl
        nop
        rst #20
        ld (aff_m),hl
        ld (aff_s),hl
        ld a,(aff_poly)
        ld b,a
        add a,a
        add a,b
        add a,a
        ld hl,vue
        add a,(hl)
        add a,39
        ld l,a
        ld h,#B3
        ld l,(hl)
        nop
        rst #08
        ld (gr_debut),hl
        ld (gr_l),hl
        ld a,(aff_poly)
        add a,a
        add a,a
        add a,a
        ld hl,vue
        add a,(hl)
        sub 3
        cp 2
        sbc a,a
        ld (gr_mod),a
        rst #20
        ld a,24
        ld (gr_b),a
        jr $+2
        jr $+2
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_z_listes:
        ld hl,(gr_debut)
m_x253:
        push hl
        ld l,(hl)
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,m_g_fiches+2
        nop
        nop
        rst #08
        add hl,de
        ld a,(hl)
        inc hl
        add a,(hl)
        ld de,4
        add hl,de
        ld c,(hl)
        ld l,a
        ld h,#AD
        cp 138
        sbc a,a
        ld b,a
        ld a,(ef_tout)
        or b
        nop
        nop
        rst #20
        jp z,m_x254
        call m_g_quarante
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
m_x254:
        pop hl
        inc l
        ld a,(hl)
        inc a
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        jr $+2
        jp nz,m_x253
        xor a
        ld (ef_tout),a
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_zone
m_z_efface:
m_x403:
        ld a,(ef_n)
        ld de,#C0F0
        cp 19+1
        jr c,m_x404
        sub 19
        ld e,#D0
        jr m_x405
m_x404:
        ds 6
m_x405:
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        rst #08
        add hl,hl
        add hl,hl
        ld b,h
        ld c,l
        add hl,hl
        add hl,hl
        add hl,bc
        add hl,de
        ld de,0
        ld c,8
m_x406:
        ld sp,hl
        push de
        push de
        ds 1
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        push de
        push de
        push de
        push de
        push de
        push de
        push de
        push de
        push de
        push de
        exx
m_h51:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        push de
        push de
        push de
        push de
        ld a,h
        add a,8
        ld h,a
        dec c
        ds 5
        jp nz,m_x406
        ld sp,#C000
        ld hl,ef_n
        rst #20
        dec (hl)
        ld c,(hl)
        ld a,iyl
        sub 10
        ld iyl,a
        add a,a
        sbc a,a
        ld b,a
        ld a,#F5
        in a,(#FF)
        cpl
        and iyh
        or b
        ld b,a
        ld a,c
        or a
        nop
        inc hl
        dec hl
        rst #08
        jr nz,m_x407
        ld b,1
        jr m_x408
m_x407:
        ds 4
m_x408:
        ld a,b
        or a
        jr $+2
        rst #38
        rst #20
        nop
        jp z,m_x403
        ld a,(ef_n)
        or a
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp z,m_z_listes
        ld hl,sale
        set 0,(hl)
        nop
        rst #38
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_z_piano:
        ld a,(vue)
        or a
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nz,m_t_zone
        ld h,a
        ld l,a
        ld (aff_n),hl
        ld (aff_n+2),a
        ld hl,sale
        set 4,(hl)
        ld ix,#A504
        ld iy,#0E0F
        nop
        rst #08
        ld hl,#0E03
        ld (tx_u),hl
        ld bc,#080F
        ld de,#0803
        ld a,#A504+2*7&255
        ld (tmp_n),a
m_x409:
m_x410:
        ld l,(ix+0)
        ld h,(ix+1)
        nop
        rst #20
        inc ixl
        inc ixl
        ld a,l
        add a,4+72
        ld l,a
        ld a,5
        ld sp,hl
        ld hl,(tx_u)
        push iy
m_x411:
        push hl
        push de
        push de
        ds 1
        ex af,af'
        exx
m_h52:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        push bc
        push hl
        push de
        push bc
        dec a
        ds 21
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 22
        jp nz,m_x411
        ld sp,#C000
        ld a,(lien_ok)
        rrca
        rrca
        rst #08
        ld h,a
        ld a,#F5
        in a,(#FF)
        cpl
        and h
        jp z,m_x412
        ld hl,sale
        set 6,(hl)
        jr $+2
        ex (sp),hl
        ex (sp),hl
        jp m_echange
m_x412:
        ld a,(tmp_n)
        cp ixl
        jp nz,m_x410
        ld bc,#0E0F
        ld d,b
        ld e,c
        ld (tx_u),bc
        rst #20
        cp #1E
        ld a,#1E
        ld (tmp_n),a
        inc hl
        dec hl
        rst #38
        rst #08
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        jp nz,m_x409
        nop
        ex (sp),hl
        ex (sp),hl
        jp m_echange
m_z_onglets:
        ld a,(aff_poly)
        inc hl
        dec hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_chaine
m_z_midi:
        ld a,(lien_ok)
        add a,19
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_chaine
m_z_aide:
        ld a,(mode)
        add a,14
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_chaine
m_z_titres:
        ld a,(aff_poly)
        or a
        ld a,(vue)
        jr z,m_x413
        add a,6
        jr m_x414
m_x413:
        ds 4
m_x414:
        add a,2
        nop
        nop
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_chaine
m_z_son:
        ld hl,s_nom
        ld de,l_son+12
        ldi
        ldi
        ldi
        ldi
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #20
        ld a,(modif)
        or a
        jr z,m_x415
        ld a,65
        jr m_x416
m_x415:
        ds 4
m_x416:
        ld (l_son+23),a
        ld a,(son)
        and 15
        inc a
        ld d,1
        cp 10
        inc hl
        dec hl
        rst #08
        jr c,m_x417
        sub 10
        inc d
        jr m_x418
m_x417:
        ds 5
m_x418:
        add a,1
        ld e,a
        ld a,d
        ld d,e
        ld e,a
        ld (l_son+9),de
        ld ix,l_son
        push hl
        pop hl
        rst #20
        nop
        jp m_t_ecrit
m_fin_courbes:
        assert $ <= #BF00
