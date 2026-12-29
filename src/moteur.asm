; ============================================================================
; Fichier généré par tools/gen_moteur.py - ne pas modifier à la main.
; Le moteur sonore joué en direct : voir ce programme et docs/moteur.md.
;
;   jp moteur       interruptions coupées, tables prêtes, puce muette
; ============================================================================
POLICE    equ #531D
PRETS     equ #55CD
FICHES    equ #58CF
MOTS      equ #5B93
TEMPS     equ #5C6A
HERTZ     equ #5D87
SEGMENTS  equ #A740
ACTIONS   equ #A791
PAGES     equ #B100
FAMILLES  equ #B1C0
BCD       equ #B1EC
SORTES    equ #B1F3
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
        ld hl,m_flt
        ld a,(etape)
        dec a
        jr nz,m_x100
        ld hl,m_depart
        ld c,#01
        jr m_x101
m_x100:
        ds 7
m_x101:
        ld (m_suite+1),hl
        ld a,c
        ld (m_al2),a
        ds 6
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
        ds 39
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
        jr nz,m_x102
        ld a,1
        ld (muet),a
        jr m_x103
m_x102:
        ds 8
m_x103:
        ld a,(etape)
        or a
        jp nz,m_x104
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
        jp m_x105
m_x104:
        dec a
        jp nz,m_x106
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
        ld (m_h46),a
        ld (m_h47),a
        ld (m_h48),a
        ld (m_h49),a
        ld (m_h50),a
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
        ld (m_h51),a
        ld (m_h52),a
        ld (m_h53),a
        ld (m_h54),a
        ld (m_h55),a
        ld (m_h56),a
        ld (m_h57),a
        ld (m_h58),a
        ds 2
        rst #08
        ld (m_h59),a
        ld (m_h60),a
        ld (m_h61),a
        ld (m_h62),a
        ld (m_h63),a
        ld (m_h64),a
        ld (m_h65),a
        ld (m_h66),a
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
        ld (m_h67),a
        ld (m_h68),a
        ld (m_h69),a
        ld (m_h70),a
        ld (m_h71),a
        ld (m_h72),a
        ld bc,#7FC0
        out (c),c
        ds 3
        rst #08
        ld (m_h38),a
        ld (m_h39),a
        ld (m_h40),a
        ld (m_h41),a
        ld (m_h42),a
        ld (m_h43),a
        ld (m_h44),a
        ld (m_h45),a
        ld bc,#7FC7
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
        out (c),c
        jp m_x107
m_x106:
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
        jr c,m_x108
m_r3:
        sub 0
        jr m_x109
m_x108:
        ds 4
m_x109:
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
        ld (m_h46),a
        ld (m_h47),a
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
        ld (m_h48),a
        ld (m_h49),a
        ld (m_h50),a
        ld (m_h51),a
        ld (m_h52),a
        ld (m_h53),a
        ld (m_h54),a
        ld (m_h55),a
        ds 2
        rst #08
        ld (m_h56),a
        ld (m_h57),a
        ld (m_h58),a
        ld (m_h59),a
        ld (m_h60),a
        ld (m_h61),a
        ld (m_h62),a
        ld (m_h63),a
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
        ld (m_h64),a
        ld (m_h65),a
        ld (m_h66),a
        ld (m_h67),a
        ld (m_h68),a
        ld (m_h69),a
        ld (m_h70),a
        ld (m_h71),a
        ds 2
        rst #08
        ld (m_h72),a
        ld bc,#7FC0
        out (c),c
        ld (m_h38),a
        ld (m_h39),a
        ld (m_h40),a
        ld (m_h41),a
        ld (m_h42),a
        ld (m_h43),a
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
        ld (m_h44),a
        ld (m_h45),a
        ld bc,#7FC7
        out (c),c
        ds 19
        rst #08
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
        ds 7
m_x107:
        ds 8
m_x105:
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
        jp nz,m_x110
        ld a,d
        and 1
        dec a
        rst #08
        ld l,a
        nop
        nop
m_x111:
        ld a,(ix+0)
        xor e
        and l
        ld b,a
        ld a,(ix+1)
        dec a
        and 254
        or b
        jp nz,m_x112
        ld (ix+1),3
        nop
        nop
        rst #20
        ld (ix+5),64
        ld (ix+2),0
        ld a,(ix+6)
        ld b,63
        cp b
        jr c,m_x113
        ld a,b
m_x113:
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
        jr nc,m_x114
        ld a,b
m_x114:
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
m_x112:
        ld a,ixl
        add a,32
        ld ixl,a
        cp 96
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jp nz,m_x111
        jp m_x115
m_x110:
        ld c,0
        nop
        nop
        rst #08
        ld hl,0
m_x116:
        ld a,(ix+8)
        cp 63
        jr nc,m_x117
        inc a
m_x117:
        ld (ix+8),a
        ld b,a
        ld a,(ix+1)
        or h
        ld h,a
        ld a,(ix+1)
        rst #20
        or a
        jr nz,m_x118
        set 7,b
        jr m_x119
m_x118:
        ds 4
m_x119:
        cp 3
        jr nz,m_x120
        set 6,b
        jr m_x121
m_x120:
        ds 4
m_x121:
        ld a,(ix+0)
        cp e
        jr nz,m_x122
        ld b,255
        jr m_x123
m_x122:
        ds 4
m_x123:
        ld a,b
        rst #08
        cp c
        jr c,m_x124
        ld c,a
        ld a,ixl
        ld l,a
        jr m_x125
m_x124:
        ds 6
m_x125:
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
        jp nz,m_x116
        ld a,l
        ld ixl,a
        ld a,h
        or a
        jr nz,m_x126
        ld (f_ph),a
        ld (f_ph+1),a
        jr m_x127
m_x126:
        ds 10
m_x127:
        ld a,(s_lforet)
        or a
        nop
        inc hl
        dec hl
        rst #20
        jr z,m_x128
        xor a
        ld (l_ph),a
        ld (l_ph+1),a
        jr m_x129
m_x128:
        ds 11
m_x129:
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
        jr nc,m_x130
        add a,12
        jr m_x131
m_x130:
        ds 4
m_x131:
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
        jr nc,m_x132
        ld a,b
m_x132:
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
m_x115:
        ret
m_poly:
        ld a,(poly)
        or a
        jp nz,m_x133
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
m_x134:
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
        jp nz,m_x134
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
m_x133:
        ld a,(ev_tout)
        or a
        jp z,m_x135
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
m_x135:
        ld de,(ev_touche)
        ld a,d
        or a
        jp z,m_x136
        xor a
        rst #20
        ld (ev_touche+1),a
        jr $+2
        call m_touche
        nop
        nop
        rst #38
m_x136:
        nop
        rst #20
        ld de,(ev_midi)
        ld a,d
        or a
        jp z,m_x137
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
m_x137:
        ld a,(po_lu)
        or a
        jp z,m_x138
        xor a
        ld (po_lu),a
        ld hl,po_file
        inc (hl)
        nop
        rst #08
        ld a,(hl)
        cp 6
        jp nc,m_x139
        push hl
        pop hl
        rst #38
        jp m_echange
m_x139:
        nop
        inc hl
        dec hl
        rst #38
        rst #20
        rst #38
m_x138:
        xor a
        ld (po_file),a
        ld a,(po_ev)
        or a
        nop
        nop
        rst #08
        jp nz,m_x140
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
m_x140:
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
        jr z,m_x141
        srl a
        jr m_x142
m_x141:
        ds 4
m_x142:
        ld c,a
        jr $+2
        rst #20
        ld a,(po_ev)
        or a
        ld a,c
        jr z,m_x143
        or 32
        jr m_x144
m_x143:
        ds 4
m_x144:
        cp 32
        jp nc,m_x145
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
m_x145:
        ld a,b
        ld (po_t),a
        ld a,c
        srl a
        ld b,95
        jr $+2
        rst #08
        cp b
        jr c,m_x146
        ld a,b
m_x146:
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
        jr c,m_x147
        sub 8
        jr m_x148
m_x147:
        ds 4
m_x148:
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
m_x149:
        ld a,(ix+1)
        rst #08
        or a
        jp z,m_x150
        cp 2
        jr nz,m_x151
        ld a,(s_dec)
        ld (ix+4),a
        ld a,(s_sus)
        ld (ix+5),a
        jr m_x152
m_x151:
        ds 20
m_x152:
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
        jr z,m_x153
        ld hl,#FFFF
        jr m_x154
m_x153:
        ds 5
m_x154:
        ld a,(ix+5)
        cp 63
        ccf
        sbc a,a
        and b
        jp z,m_x155
        inc hl
        dec hl
        rst #20
        ld a,(ix+1)
        dec a
        ld b,0
        jr nz,m_x156
        ld b,2
        ld hl,0
        jr m_x157
m_x156:
        ds 7
m_x157:
        ld (ix+1),b
        nop
        push hl
        pop hl
        rst #08
        nop
        push hl
        pop hl
        rst #38
m_x155:
        inc hl
        dec hl
        rst #20
        ld (ix+2),l
        ld (ix+3),h
        ld l,h
        ld h,#44
        ld a,(ix+1)
        dec a
        jr nz,m_x158
        ld h,#43
        jr m_x159
m_x158:
        ds 4
m_x159:
        ld b,(hl)
        jr $+2
        rst #08
        ld a,(ix+5)
        cp b
        jr c,m_x160
        ld a,b
m_x160:
        ld (ix+6),a
        ld a,(s_abase)
        or a
        ld a,(ix+15)
        jp z,m_x161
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
m_x161:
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
        jp z,m_x162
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
        jr nc,m_x163
        ld hl,#FFFF
        jr m_x164
m_x163:
        ds 5
m_x164:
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
m_x162:
        ld a,(s_phase)
        bit 0,(ix+23)
        nop
        rst #08
        jr z,m_x165
        xor a
m_x165:
        bit 1,(ix+23)
        jr nz,m_x166
        neg
        jr m_x167
m_x166:
        ds 4
m_x167:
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
        jp z,m_x168
        ld (ix+17),l
        ld (ix+18),h
        ld de,-16*24
        nop
        nop
        rst #08
        add hl,de
        bit 7,h
        jr z,m_x169
        ld hl,0
        jr m_x170
m_x169:
        ds 5
m_x170:
        ld a,h
        cp 6
        jr c,m_x171
        ld hl,1535
        jr m_x172
m_x171:
        ds 5
m_x172:
        ld b,0
        ld a,h
        cp 3
        nop
        nop
        rst #20
        jr c,m_x173
        sub 3
        ld h,a
        set 2,b
        jr m_x174
m_x173:
        ds 7
m_x174:
        ld de,-384
        add hl,de
        jr nc,m_x175
        set 1,b
        ds 1
        jr m_x176
m_x175:
        or a
        sbc hl,de
m_x176:
        ld de,-192
        add hl,de
        nop
        rst #08
        jr nc,m_x177
        set 0,b
        ds 1
        jr m_x178
m_x177:
        or a
        sbc hl,de
m_x178:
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
        jr z,m_x179
        srl h
        rr l
        srl h
        rr l
        srl h
        rr l
        srl h
        rr l
        jr m_x180
m_x179:
        ds 18
m_x180:
        bit 1,b
        nop
        push hl
        pop hl
        rst #08
        jr z,m_x181
        srl h
        rr l
        srl h
        rr l
        jr m_x182
m_x181:
        ds 10
m_x182:
        bit 0,b
        jr z,m_x183
        srl h
        rr l
        jr m_x184
m_x183:
        ds 6
m_x184:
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
        jp z,m_x185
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
m_x185:
        ld a,h
        cp (ix+20)
        rst #08
        jp z,m_x186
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
m_x186:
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
m_x168:
        ld a,(s_bruit)
        or a
        jp z,m_x187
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
        jr nc,m_x188
        ld hl,#FFFF
        jr m_x189
m_x188:
        ds 5
m_x189:
        ld (ix+13),l
        ld (ix+14),h
        ld a,h
        and l
        inc a
        jp z,m_x190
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
        jr nz,m_x191
        ld (hl),b
        jr m_x192
m_x191:
        ds 4
m_x192:
        jr $+2
        jr $+2
        rst #20
        nop
        inc hl
        dec hl
        rst #38
m_x190:
m_x187:
        push hl
        pop hl
        rst #08
        inc hl
        dec hl
m_x150:
        ld a,(ix+1)
        or a
        ld a,(ix+6)
        jr nz,m_x193
        ld a,64
        jr m_x194
m_x193:
        ds 4
m_x194:
        ld (ix+6),a
        inc hl
        dec hl
        rst #20
        add a,(ix+7)
        ld hl,po_base
        add a,(hl)
        ld b,63
        cp b
        jr c,m_x195
        ld a,b
m_x195:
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
        jp nz,m_x149
        ld a,(s_brp)
        nop
        rst #08
        ld hl,po_r6
        cp (hl)
        jp z,m_x196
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
m_x196:
        ld a,(po_mix)
        ld hl,po_r7
        cp (hl)
        jp z,m_x197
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
m_x197:
        ld ix,#3F00
m_x198:
        ld a,(ix+22)
        nop
        nop
        rst #20
        cp (ix+21)
        jp z,m_x199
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
m_x199:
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
        jp nz,m_x198
m_montre:
        ld a,(16128+6)
        jr $+2
        rst #20
        ld (e1_att),a
        ld b,63
        ld a,(16160+6)
        cp b
        jr c,m_x200
        ld a,b
m_x200:
        ld c,a
        ld a,b
        sub c
        ld (e2),a
        ld a,(16192+6)
        cp b
        jr c,m_x201
        ld a,b
m_x201:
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
        jr nz,m_x202
        xor a
m_x202:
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
        jr nz,m_x203
        xor a
m_x203:
        cp c
        jr nz,m_x204
        xor a
m_x204:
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
m_c_octave:
        ld a,b
        add a,a
        add a,b
        add a,a
        add a,a
        ld hl,octave
        add a,(hl)
        ld e,a
        add a,24
        cp 49
        jr nc,m_x377
        ld (hl),e
        jr m_x378
m_x377:
        ds 4
m_x378:
        ld a,1
        jr $+2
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
m_c_banque:
        ld a,c
        add a,a
        add a,a
        add a,a
        add a,a
        and #70
        ld hl,ctl+2
        xor (hl)
        and #70
        xor (hl)
        ld (hl),a
        nop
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
m_c_suivante:
        ld hl,ctl+2
        ld a,(hl)
        add a,16
        and 127
        ld (hl),a
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_c_regler:
        ld a,1
        ld (mode),a
        ld (sel),a
        dec a
        ld (ed_page),a
        ld (message),a
        ld hl,#FFFF
        ld (sale),hl
        rst #08
        ld hl,sale+2
        ld a,(hl)
        or #1E+#01
        ld (hl),a
        nop
        inc hl
        dec hl
        rst #38
        jp m_echange
m_c_finir:
        ld a,3
        ld (mode),a
        ld hl,sale+2
        ld a,(hl)
        or #1E
        ld (hl),a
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
        ld hl,sale+2
        ld a,(hl)
        or #1E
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
m_n_curseur:
        ld a,(curseur)
        add a,b
        cp 10
        jr nc,m_x429
        ld (curseur),a
        jr m_x430
m_x429:
        ds 6
m_x430:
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
        jr z,m_x431
        dec a
m_x431:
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
m_n_lettre:
        ld c,a
        ld a,(curseur)
        or a
        jp nz,m_x432
        ld a,c
        cp 37
        jr c,m_x433
        sub 26
        jr m_x434
m_x433:
        ds 4
m_x434:
        ld c,a
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        ex (sp),hl
        ex (sp),hl
m_x432:
        ld a,c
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
        jp m_n_ecrire
m_n_ecrire:
        ld c,a
        ld a,(vierge)
        or a
        jp z,m_x435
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
m_x435:
        ld a,(curseur)
        ld e,a
        ld d,0
        ld hl,s_nom
        add hl,de
        ld (hl),c
        cp 9
        nop
        rst #08
        jr nc,m_x436
        inc a
m_x436:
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
        ld hl,sale+2
        ld a,(hl)
        or #01
        ld (hl),a
        ld a,(sel)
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
        call m_marque
        nop
        inc hl
        dec hl
        jp m_echange
m_n_finir:
        ld a,1
        ld (mode),a
        ld hl,sale+2
        ld a,(hl)
        or #1E
        ld (hl),a
        ld a,(sel)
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
        nop
        inc hl
        dec hl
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
m_j_suite:
        ld hl,(tache)
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,(tache_f)
        cp l
        jr nz,m_x450
        ld hl,(tache_d)
        jr m_x451
m_x450:
        ds 7
m_x451:
        ds 3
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
        ld (tache),hl
        ex de,hl
        jp (hl)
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
vo_n:     db 0                  ; l'écran : quel morceau de quelle voix,
vo_m:     db 0                  ;   quelle voix s'ajoute au mélange

; --- l'écran et le clavier (tools/gen_ecran.py, tools/gen_fenetre.py) ------------------
rang:     db 0
touche:   db 0                  ; la note tenue sur le clavier du CPC
octave:   db 0
mod_x:    db 0                  ; colonne des modulations
cible_n:  db 0,0,0              ; les touches du piano à allumer,
aff_n:    db 0,0,0              ;   celles qui le sont
aff_lien: db 0                  ; le voyant MIDI affiché,
aff_a:    dw 0                  ;   les images des oscillateurs,
aff_b:    dw 0
aff_f:    dw 0                  ;   la courbe du filtre
ev_touche: dw 0                 ; accords : une touche du CPC (force, note),
ev_tout:  db 0                  ;   ou tout relâcher
tache:    dw taches
tache_d:  dw taches             ; la liste des courbes : son début, sa fin
tache_f:  db taches_fin&255
taches:   dw m_j_s0,m_j_s1,m_j_s2,m_j_s3,m_j_f0,m_j_f1,m_j_a0,m_j_a1,m_j_photo,m_j_s0,m_j_s1,m_j_s2,m_j_s3,m_j_f0,m_j_f1,m_j_b0,m_j_b1,m_j_photo
taches_fin:
          assert taches>>8 == taches_fin>>8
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
        jr z,m_x205
        add a,a
m_x205:
        bit 1,b
        jr z,m_x206
        add a,a
        add a,a
        jr m_x207
m_x206:
        ds 4
m_x207:
        bit 2,b
        nop
        rst #08
        jr z,m_x208
        rlca
        rlca
        rlca
        rlca
        jr m_x209
m_x208:
        ds 6
m_x209:
        ld hl,sale
        bit 3,c
        jr z,m_x210
        inc hl
        jr m_x211
m_x210:
        ds 4
m_x211:
        or (hl)
        ld (hl),a
        ret
m_fiche:
        ld c,a
        ld a,(ed_page)
        ld b,a
        ld a,(s_banque)
        or a
        ld a,b
        jr nz,m_x212
        add a,7
        jr m_x213
m_x212:
        ds 4
m_x213:
        add a,a
        add a,a
        add a,a
        add a,a
        rst #08
        add a,c
        ld l,a
        ld h,0
        ld de,PAGES
        add hl,de
        ld l,(hl)
        ld h,0
        add hl,hl
        add hl,hl
        ld d,h
        ld e,l
        add hl,hl
        add hl,de
        ld de,FICHES
        rst #20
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
m_x214:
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
        jr nz,m_x215
        ld d,e
m_x215:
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
        jp nz,m_x214
        ld b,d
        pop de
        ret
m_lettre:
        ld a,(de)
        ld (hl),a
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,POLICE
        add hl,de
        ex de,hl
        ld a,(pa_c1)
        ld ixl,a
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
        ld a,(pa_place)
        ld b,a
        ld a,(pa_combien)
        ld l,a
        ld a,c
        sub b
        cp l
        ld a,(pa_c2)
        jr nc,m_x216
        ld ixl,a
        jr m_x217
m_x216:
        ds 4
m_x217:
        ld hl,(pa_ecran)
        ld b,0
        add hl,bc
        add hl,bc
        ld b,#A6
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
        ld ixh,4
        ds 3
m_x218:
        ld a,(de)
        rrca
        rrca
        rrca
        rrca
        and 15
        or ixl
        ld c,a
        ld a,(bc)
        ld (hl),a
        inc l
        ld a,(de)
        inc de
        and 15
        or ixl
        ld c,a
        ld a,(bc)
        ld (hl),a
        dec l
        ld a,h
        ds 1
        ex af,af'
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
        ex af,af'
        add a,8
        ld h,a
        ld a,(de)
        rrca
        rrca
        rrca
        rrca
        and 15
        or ixl
        ld c,a
        ld a,(bc)
        ld (hl),a
        inc l
        ld a,(de)
        inc de
        and 15
        or ixl
        ld c,a
        ld a,(bc)
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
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
        dec ixh
        ds 1
        jp nz,m_x218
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
        jp z,m_x219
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
m_x219:
m_fen1:
        ld hl,rang
        inc (hl)
        ld a,(rebond)
        rst #08
        ld b,a
        ld a,(muet)
        neg
        and b
        ld (rebond),a
        jp z,m_x220
        dec a
        ld (rebond),a
        jp m_x221
m_x220:
        ld e,#40
        jr $+2
        call m_touches
        ld (#B350),a
        ld e,#41
        call m_touches
        ld (#B350+1),a
        ld e,#42
        call m_touches
        ld (#B350+2),a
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
        jp nz,m_x222
        ld a,b
        add a,2
        cp #48
        jr c,m_x223
        sub 5
        jr m_x224
m_x223:
        ds 4
m_x224:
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
m_x222:
        ld a,(mode)
        cp 2
        ld b,#43
        jr nz,m_x225
        ld b,#49
        jr m_x226
m_x225:
        ds 4
m_x226:
        rst #08
        ld a,ixl
        inc a
        cp #48
        jr nz,m_x227
        ld a,b
m_x227:
        cp #4A
        jr nz,m_x228
        ld a,#43
        jr m_x229
m_x228:
        ds 4
m_x229:
        ld (m_tx+1),a
        ld de,#B350
        ld hl,#B340
        ld a,(de)
        xor (hl)
        rst #20
        jr nz,m_x230
        inc e
        inc l
        ld a,(de)
        xor (hl)
        jr m_x231
m_x230:
        ds 8
m_x231:
        jr nz,m_x232
        inc e
        inc l
        ld a,(de)
        xor (hl)
        jr m_x233
m_x232:
        ds 8
m_x233:
        nop
        nop
        push hl
        pop hl
        rst #08
        jr nz,m_x234
        inc e
        ld l,#48
        ld a,(de)
        xor (hl)
        jr m_x235
m_x234:
        ds 9
m_x235:
        jr nz,m_x236
        inc e
        ld a,ixl
        ld l,a
        ld a,(de)
        xor (hl)
        jr m_x237
m_x236:
        ds 10
m_x237:
        jr $+2
        jr $+2
        rst #20
        jr nz,m_x238
        inc e
        ld a,ixh
        ld l,a
        ld a,(de)
        xor (hl)
        jr m_x239
m_x238:
        ds 10
m_x239:
        jp z,m_x240
        ld c,a
        ld a,5
        ld (rebond),a
        ld a,c
        neg
        and c
        ld b,a
        ld a,(hl)
        xor b
        rst #08
        ld (hl),a
        and b
        ld c,a
        ld e,0
        ld a,b
        and #AA
        jr z,m_x241
        inc e
m_x241:
        ld a,b
        and #CC
        jr z,m_x242
        set 1,e
        jr m_x243
m_x242:
        ds 4
m_x243:
        ld a,b
        and #F0
        jr $+2
        jr $+2
        rst #20
        jr z,m_x244
        set 2,e
        jr m_x245
m_x244:
        ds 4
m_x245:
        ld a,l
        add a,a
        add a,a
        add a,a
        add a,e
        or #80
        ld l,a
        ld b,(hl)
        ld a,(mode)
        cp 2
        ld a,b
        jp nz,m_x246
        cp #80
        nop
        nop
        rst #08
        jp nc,m_x247
        ld a,c
        or a
        jr nz,m_x248
        ld a,l
        sub 127
        ld (frappe),a
        jr m_x249
m_x248:
        ds 9
m_x249:
        ld a,c
        or 1
        ld c,a
        ld b,0
        nop
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
m_x247:
        nop
        nop
        push hl
        pop hl
        rst #38
        rst #20
        nop
        push hl
        pop hl
        rst #38
m_x246:
        ld a,b
        cp #80
        nop
        rst #08
        jp c,m_x250
        ld a,c
        or a
        jp nz,m_x251
        ld a,b
        ld (cmd),a
        cp #85
        jr c,m_x252
        xor a
m_x252:
        ld (rep_c),a
        ld hl,1560
        ld (rep_t),hl
        xor a
        rst #20
        ld (rep_n),a
        jp m_x253
m_x251:
        ld hl,rep_c
        ld a,b
        cp (hl)
        jr nz,m_x254
        ld (hl),0
        jr m_x255
m_x254:
        ds 5
m_x255:
        nop
        nop
        push hl
        pop hl
        rst #20
        push hl
        pop hl
m_x253:
        jp m_x256
m_x250:
        or a
        jp z,m_x257
        ld a,(octave)
        add a,b
        ld e,a
        ld a,(s_banque)
        or a
        jp z,m_x258
        ld a,c
        or a
        ld hl,touche
        jp nz,m_x259
        ld (hl),b
        rst #20
        ld a,e
        ld (note),a
        ld a,25
        ld (velo),a
        ld a,128
        ld (porte),a
        ld a,1
        ld (neuve),a
        jp m_x260
m_x259:
        ld a,b
        nop
        rst #20
        cp (hl)
        jr nz,m_x261
        xor a
        ld (hl),a
        ld (porte),a
        jr m_x262
m_x261:
        ds 9
m_x262:
        ex (sp),hl
        ex (sp),hl
m_x260:
        jp m_x263
m_x258:
        ld a,c
        or a
        ld d,32+25
        jr $+2
        jr $+2
        rst #20
        jr z,m_x264
        ld d,64
        jr m_x265
m_x264:
        ds 4
m_x265:
        ld (ev_touche),de
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x263:
        nop
        nop
        rst #08
        push hl
        pop hl
m_x257:
        nop
        inc hl
        dec hl
        rst #38
        rst #20
        jr $+2
        push hl
        pop hl
m_x256:
        jr $+2
        jr $+2
m_x240:
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        inc hl
        dec hl
        rst #38
m_x221:
m_fen2:
        ld a,(rep_c)
        or a
        jp z,m_x266
        rst #20
        ld a,(muet)
        or a
        ld e,10
        jp nz,m_x267
        ld a,(m_fe+1)
        neg
        ld e,a
        srl a
        srl a
        ld d,a
        ld a,e
        sub d
        add a,19
        ld e,a
        inc hl
        dec hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        push hl
        pop hl
m_x267:
        ld d,0
        ld hl,(rep_t)
        or a
        sbc hl,de
        ld (rep_t),hl
        jp nc,m_x268
        nop
        rst #08
        ld hl,280
        ld (rep_t),hl
        ld a,(rep_c)
        ld (cmd),a
        ld hl,rep_n
        ld a,(hl)
        cp 20
        jr nc,m_x269
        inc (hl)
        jr m_x270
m_x269:
        ds 5
m_x270:
        rst #20
        inc hl
        dec hl
        push hl
        pop hl
        rst #38
m_x268:
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
m_x266:
m_fen3:
        ld a,(etape)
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
        or a
        jp z,m_x271
        jp m_c_rentre
m_x271:
        ld a,(rang)
        cpl
        and 1
        ld hl,muet
        or (hl)
        jp nz,m_x272
        ld a,(mod_x)
        ld c,a
        inc a
        cp 24
        jr c,m_x273
        xor a
m_x273:
        ld (mod_x),a
        ld a,c
        add a,a
        add a,c
        add a,a
        ld l,a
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
        ld h,#AE
        ld sp,hl
        ld b,0
        ld hl,#C2B7
        add hl,bc
        ld b,h
        ld c,l
        pop hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
        xor a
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
        ld (hl),a
        set 3,h
        ld (hl),a
        ld hl,lfo
        ld a,63
        sub (hl)
        srl a
        srl a
        srl a
        add a,32
        ld l,a
        ld h,#A6
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        push hl
        ds 2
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
        ld (hl),#FF
        set 3,h
        ld (hl),#FF
        ld hl,e2
        ld a,63
        sub (hl)
        srl a
        srl a
        add a,32
        ld l,a
        ld h,#A6
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        push hl
        ld (hl),#0F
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
        set 3,h
        ld (hl),#0F
        ld a,(e1_att)
        srl a
        srl a
        add a,32
        ld l,a
        ld h,#A6
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        push hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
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
        ld sp,#C000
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
        ds 19
m_x272:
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
        jr z,m_x274
        ld a,e
        ld (cible_n),a
        jr m_x275
m_x274:
        ds 7
m_x275:
m_fen5:
        ld hl,(cible_n)
        ld bc,(aff_n)
        or a
        sbc hl,bc
        rst #20
        ld a,h
        or l
        ld hl,(cible_n+1)
        ld bc,(aff_n+1)
        or a
        sbc hl,bc
        or h
        or l
        ld d,a
        ld a,(lien_ok)
        ld hl,aff_lien
        xor (hl)
        or d
        rst #08
        ld d,a
        ld a,(son)
        ld hl,aff_son
        xor (hl)
        or d
        ld hl,(sale)
        or h
        or l
        ld hl,(sale+2)
        or h
        or l
        ld hl,a_faire
        or (hl)
        nop
        rst #20
        inc hl
        or (hl)
        inc hl
        or (hl)
        inc hl
        or (hl)
        ld hl,m_j_suite
        jp z,m_x276
        ld de,m_j_lien
        ld a,(enreg)
        or a
        nop
        inc hl
        dec hl
        rst #08
        jr z,m_x277
        ld de,m_j_disque
        jr m_x278
m_x277:
        ds 5
m_x278:
        ld hl,(sale)
        ld a,h
        or l
        ld hl,(sale+2)
        or h
        or l
        ld hl,pa_et
        or (hl)
        inc hl
        dec hl
        rst #20
        jr z,m_x279
        ld de,m_j_texte
        jr m_x280
m_x279:
        ds 5
m_x280:
        ld a,(son)
        ld hl,aff_son
        cp (hl)
        jr z,m_x281
        ld de,m_j_son
        jr m_x282
m_x281:
        ds 5
m_x282:
        ld a,(cmd)
        nop
        nop
        rst #08
        ld hl,frappe
        or (hl)
        jr z,m_x283
        ld de,m_j_cmd
        jr m_x284
m_x283:
        ds 5
m_x284:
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
        jr z,m_x285
        ld de,m_j_note
        jr m_x286
m_x285:
        ds 5
m_x286:
        ex de,hl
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
m_x276:
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        rst #08
        and e
        jp z,m_x287
        jr $+2
        push hl
        pop hl
        rst #38
        jp m_echange
m_x287:
        nop
        push hl
        pop hl
        rst #38
        rst #20
        jr $+2
        jp (hl)
m_j_note:
        ld hl,aff_n
        ld de,cible_n
        ld a,(de)
        cp (hl)
        jr nz,m_x288
        inc hl
        inc de
        ld a,(de)
        cp (hl)
        jr m_x289
m_x288:
        ds 10
m_x289:
        inc hl
        dec hl
        rst #08
        jr nz,m_x290
        inc hl
        inc de
        jr m_x291
m_x290:
        ds 6
m_x291:
        ld a,(hl)
        or a
        jr nz,m_x292
        ld a,(de)
        ld (hl),a
        jr m_x293
m_x292:
        ld (hl),0
        ds 3
m_x293:
        cp 36
        jr nc,m_x294
        add a,12
        jr m_x295
m_x294:
        ds 4
m_x295:
        nop
        rst #20
        cp 36
        jr nc,m_x296
        add a,12
        jr m_x297
m_x296:
        ds 4
m_x297:
        cp 36
        jr nc,m_x298
        add a,12
        jr m_x299
m_x298:
        ds 4
m_x299:
        cp 97
        jr c,m_x300
        sub 12
        jr m_x301
m_x300:
        ds 4
m_x301:
        cp 97
        nop
        nop
        rst #08
        jr c,m_x302
        sub 12
        jr m_x303
m_x302:
        ds 4
m_x303:
        cp 97
        jr c,m_x304
        sub 12
        jr m_x305
m_x304:
        ds 4
m_x305:
        sub 36
        add a,a
        add a,a
        ld l,a
        ld h,#B2
        ld e,(hl)
        inc l
        ld d,(hl)
        inc l
        ld b,(hl)
        rst #20
        inc l
        ld c,(hl)
        ex de,hl
        ld ixl,2
m_x306:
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
        ld a,(hl)
        xor b
        ld (hl),a
        rst #08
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
        xor c
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
        ld a,(hl)
        xor b
        nop
        rst #20
        ld (hl),a
        inc l
        ld a,(hl)
        xor c
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
        ld de,#C050
        add hl,de
        dec ixl
        jr $+2
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        inc hl
        dec hl
        jp nz,m_x306
        ld de,#37B0
        add hl,de
        ld a,(hl)
        xor b
        ld (hl),a
        inc l
        ld a,(hl)
        xor c
        ld (hl),a
        push hl
        pop hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_j_lien:
        ld a,(lien_ok)
        ld (aff_lien),a
        or a
        jr z,m_x307
        ld a,#F0
        jr m_x308
m_x307:
        ds 4
m_x308:
        ld hl,#D04D
        ld (hl),a
        inc l
        ld (hl),a
        set 3,h
        nop
        rst #08
        ld (hl),a
        dec l
        ld (hl),a
        ld h,#E0
        ld (hl),a
        inc l
        ld (hl),a
        set 3,h
        ld (hl),a
        dec l
        ld (hl),a
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        jp m_echange
m_j_son:
        ld a,(son)
        ld hl,aff_son
        ld b,(hl)
        ld (hl),a
        ld c,a
        ld a,(mode)
        ld d,a
        ld a,b
        xor c
        and #F0
        or d
        jp z,m_x309
        nop
        nop
        rst #08
        ld hl,#FFFF
        ld (sale),hl
        ld hl,sale+2
        ld a,(hl)
        or #01
        ld (hl),a
        ld a,1
        ld (sel),a
        dec a
        ld (ed_page),a
        jr $+2
        rst #20
        ld (message),a
        ld a,(mode)
        cp 2
        jr nz,m_x310
        ld a,1
        ld (mode),a
        jr m_x311
m_x310:
        ds 8
m_x311:
        ld hl,sale+2
        ld a,(hl)
        or #1E
        ld (hl),a
        nop
        rst #08
        jp m_x312
m_x309:
        nop
        nop
        rst #08
        push bc
        ld a,b
        push hl
        pop hl
        rst #38
        rst #20
        jr $+2
        call m_marque
        pop bc
        rst #20
        ld a,c
        nop
        nop
        call m_marque
        jr $+2
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
m_x312:
        ld a,(s_banque)
        or a
        ld a,0
        jr nz,m_x313
        inc a
m_x313:
        ld hl,aff_poly
        cp (hl)
        jp z,m_x314
        ld (hl),a
        ld hl,sale+2
        ld a,(hl)
        or #E0
        nop
        rst #20
        ld (hl),a
        inc hl
        ld (hl),7
        ld a,(aff_poly)
        or a
        ld hl,taches
        ld a,taches_fin&255
        jr z,m_x315
        ld hl,vo_taches
        ld a,vo_fin&255
        jr m_x316
m_x315:
        ds 7
m_x316:
        inc hl
        dec hl
        rst #08
        ld (tache),hl
        ld (tache_d),hl
        ld (tache_f),a
        ld a,#FF
        ld (vo_n),a
        ld (vo_m),a
        inc a
        ld h,a
        ld l,a
        inc hl
        dec hl
        rst #20
        ld (aff_a),hl
        ld (aff_b),hl
        ld (aff_f),hl
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        rst #38
m_x314:
        ex (sp),hl
        ex (sp),hl
        jp m_echange
m_j_texte:
        ld a,(pa_et)
        or a
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp nz,m_t_dessin
        ld hl,sale
        ld b,a
        ld a,(hl)
        or a
        jr nz,m_x317
        inc hl
        ld a,b
        add a,8
        ld b,a
        ld a,(hl)
        jr m_x318
m_x317:
        ds 10
m_x318:
        or a
        jr $+2
        jr $+2
        rst #08
        jr nz,m_x319
        inc hl
        ld a,b
        add a,8
        ld b,a
        ld a,(hl)
        jr m_x320
m_x319:
        ds 10
m_x320:
        or a
        jr nz,m_x321
        inc hl
        ld a,b
        add a,8
        ld b,a
        ld a,(hl)
        jr m_x322
m_x321:
        ds 10
m_x322:
        or a
        ld c,a
        neg
        rst #20
        and c
        ld d,a
        xor (hl)
        ld (hl),a
        ld a,d
        and #AA
        jr z,m_x323
        inc b
m_x323:
        ld a,d
        and #CC
        jr z,m_x324
        inc b
        inc b
        jr m_x325
m_x324:
        ds 4
m_x325:
        ld a,d
        and #F0
        jr $+2
        jr $+2
        rst #08
        jr z,m_x326
        ld a,b
        add a,4
        ld b,a
        jr m_x327
m_x326:
        ds 6
m_x327:
        ld a,b
        ld (pa_seg),a
        ld l,a
        ld h,0
        ld d,h
        ld e,l
        add hl,hl
        add hl,de
        ld de,SEGMENTS
        add hl,de
        rst #20
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,(hl)
        ld (pa_ecran),de
        ld (pa_large),a
        ld l,b
        ld h,0
        add hl,hl
        add hl,hl
        nop
        nop
        rst #08
        add hl,hl
        add hl,hl
        ld de,#5E50
        add hl,de
        ld (pa_aff),hl
        ld a,b
        cp 16
        jp nc,m_x328
        ld a,(mode)
        dec a
        cp 2
        nop
        rst #20
        nop
        jp nc,m_t_liste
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
        jp m_t_reglage
m_x328:
        sub 17
        jp nc,m_x329
        jr $+2
        rst #20
        ld a,(mode)
        dec a
        cp 2
        jp nc,m_x330
        ld hl,s_nom
        ld de,#5E40
        ld a,(hl)
        inc hl
        ld (de),a
        inc e
        ld a,(hl)
        inc hl
        ld (de),a
        inc e
        nop
        rst #08
        ld a,(hl)
        inc hl
        ld (de),a
        inc e
        ld a,(hl)
        inc hl
        ld (de),a
        inc e
        ld a,(hl)
        inc hl
        ld (de),a
        inc e
        ld a,(hl)
        inc hl
        ld (de),a
        inc e
        ld a,(hl)
        nop
        rst #20
        inc hl
        ld (de),a
        inc e
        ld a,(hl)
        inc hl
        ld (de),a
        inc e
        ld a,(hl)
        inc hl
        ld (de),a
        inc e
        ld a,(hl)
        inc hl
        ld (de),a
        inc e
        xor a
        ld (de),a
        inc e
        nop
        rst #08
        ld (de),a
        ld a,(modif)
        or a
        jr z,m_x331
        ld a,65
        jr m_x332
m_x331:
        ds 4
m_x332:
        ld hl,#5E40+11
        ld (hl),a
        inc l
        ld (hl),0
        ld a,#30
        ld (style),a
        nop
        nop
        rst #20
        nop
        jp m_t_pret
m_x330:
        ld a,(son)
        rrca
        rrca
        rrca
        rrca
        and 7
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
        jp m_t_record
m_x329:
        cp 4
        nop
        rst #20
        jp nc,m_x333
        ld c,a
        ld a,(mode)
        add a,a
        add a,a
        add a,c
        add a,8
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_record
m_x333:
        add a,20
        ld c,a
        ld a,(aff_poly)
        or a
        ld a,c
        jr z,m_x334
        add a,6
        jr m_x335
m_x334:
        ds 4
m_x335:
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_record
m_t_record:
        ld l,a
        ld h,0
        add hl,hl
        ld d,h
        ld e,l
        add hl,hl
        add hl,hl
        add hl,hl
        or a
        sbc hl,de
        ld de,PRETS
        nop
        nop
        rst #08
        add hl,de
        ld de,#5E40
        ldi
        ldi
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
        ld a,(hl)
        ld (style),a
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        jp m_t_pret
m_t_liste:
        ld a,(pa_seg)
        inc a
        ld hl,#5E40
        ld (hl),0
        cp 10
        jr c,m_x336
        ld (hl),1+1
        sub 10
        jr m_x337
m_x336:
        ds 7
m_x337:
        inc l
        add a,1
        nop
        rst #08
        ld (hl),a
        inc l
        ld (hl),0
        inc l
        ex de,hl
        ld a,(son)
        and #70
        ld c,a
        ld a,(pa_seg)
        or c
        ld h,a
        ld l,0
        srl h
        rr l
        srl h
        rr l
        rst #20
        ld bc,#6000+51
        add hl,bc
        ldi
        ldi
        ldi
        ldi
        ldi
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ld a,(son)
        and 15
        rst #20
        ld hl,pa_seg
        cp (hl)
        ld a,3
        jr nz,m_x338
        ld a,#20
        jr m_x339
m_x338:
        ds 4
m_x339:
        ld (style),a
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_pret
m_t_pret:
        ld a,(pa_large)
        ld l,a
        ld h,#5E
        ld a,l
        or #40
        ld l,a
        ld (hl),255
        ld a,(style)
        ld c,a
        and 15
        ld (pa_place),a
        ld a,c
        nop
        rst #08
        ld b,16
        and #70
        cp #40
        jr nz,m_x340
        ld b,1
        jr m_x341
m_x340:
        ds 4
m_x341:
        rrca
        rrca
        rrca
        ld l,a
        ld h,0
        ld de,SORTES
        add hl,de
        ld a,b
        ld (pa_combien),a
        nop
        rst #20
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld (pa_c1),de
        ld hl,(pa_aff)
        ld a,l
        or 15
        ld l,a
        ld a,(hl)
        cp c
        jp z,m_x342
        ld (hl),c
        ld a,l
        nop
        rst #08
        and #F0
        ld l,a
        ld a,(pa_large)
        ld b,a
        ld c,5
m_x343:
        ld (hl),255
        inc l
        dec b
        jr nz,m_x344
        dec l
        inc b
        jr m_x345
m_x344:
        ds 4
m_x345:
        ld (hl),255
        inc l
        dec b
        inc hl
        dec hl
        rst #20
        jr nz,m_x346
        dec l
        inc b
        jr m_x347
m_x346:
        ds 4
m_x347:
        ld (hl),255
        inc l
        dec b
        jr nz,m_x348
        dec l
        inc b
        jr m_x349
m_x348:
        ds 4
m_x349:
        dec c
        inc hl
        dec hl
        push hl
        pop hl
        rst #08
        push hl
        pop hl
        jp nz,m_x343
        nop
        nop
        rst #38
        rst #20
        nop
        push hl
        pop hl
        rst #38
m_x342:
        ld a,1
        nop
        nop
        rst #08
        ld (pa_et),a
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        nop
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        jp z,m_t_dessin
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
m_t_dessin:
        ld a,(muet)
        or a
        ld a,8
        jr z,m_x350
        ld a,13
        jr m_x351
m_x350:
        ds 4
m_x351:
        ld (tmp_n),a
        xor a
        ld (rebond),a
        ds 8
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
        ds 6
m_x352:
        ld hl,(pa_aff)
        ld de,#5E40
m_x353:
        ld a,(de)
        cp (hl)
        jr nz,m_x354
        inc e
        inc l
        jr m_x355
m_x354:
        ds 4
m_x355:
        ld a,(de)
        cp (hl)
        jr nz,m_x356
        inc e
        inc l
        jr m_x357
m_x356:
        ds 4
m_x357:
        ld a,(de)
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
        cp (hl)
        jr nz,m_x358
        inc e
        inc l
        jr m_x359
m_x358:
        ds 4
m_x359:
        ld a,(de)
        cp (hl)
        jr nz,m_x360
        inc e
        inc l
        jr m_x361
m_x360:
        ds 4
m_x361:
        ld a,(de)
        cp (hl)
        jr nz,m_x362
        inc e
        inc l
        jr m_x363
m_x362:
        ds 4
m_x363:
        ld a,(de)
        cp (hl)
        ds 3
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
        ds 11
        jp z,m_x353
        ld a,e
        and 15
        ld c,a
        ld a,(pa_large)
        cp c
        jp nz,m_x364
        xor a
        ld (pa_et),a
        ds 5
        jp m_echange
m_x364:
        ds 12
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
        call m_lettre
        ld hl,tmp_n
        dec (hl)
        ld b,(hl)
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        jr z,m_x365
        ld b,0
        jr m_x366
m_x365:
        ds 4
m_x366:
        ds 1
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
        ld a,b
        or a
        ds 2
        jp nz,m_x352
        ds 30
        jp m_echange
m_t_reglage:
        ld a,(ed_page)
        ld c,a
        ld a,(s_banque)
        or a
        ld a,c
        jr nz,m_x367
        add a,7
        jr m_x368
m_x367:
        ds 4
m_x368:
        ld c,a
        ld a,(pa_seg)
        or a
        jp nz,m_x369
        rst #08
        ld a,c
        add a,36
        nop
        nop
        push hl
        pop hl
        rst #38
        rst #20
        nop
        jp m_t_record
m_x369:
        rst #08
        cp 15
        jp nz,m_x370
        ld a,(message)
        add a,48
        nop
        rst #38
        rst #20
        nop
        jp m_t_record
m_x370:
        ld b,a
        ld a,c
        add a,a
        add a,a
        add a,a
        add a,a
        ld l,a
        ld h,0
        ld de,PAGES
        add hl,de
        ld a,(hl)
        cp b
        jp nc,m_x371
        ld a,48
        jr $+2
        rst #20
        nop
        jp m_t_record
m_x371:
        ld a,b
        inc hl
        dec hl
        rst #20
        jr $+2
        call m_fiche
        push ix
        pop hl
        ld de,#5E40
        ldi
        nop
        rst #08
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        xor a
        rst #20
        ld (de),a
        inc e
        ld (de),a
        inc e
        ld (de),a
        inc e
        ld (de),a
        inc e
        ld (de),a
        inc e
        ld (de),a
        inc e
        ld a,(sel)
        ld hl,pa_seg
        cp (hl)
        ld a,#10+8
        nop
        nop
        rst #08
        jr nz,m_x372
        ld a,#20
        jr m_x373
m_x372:
        ds 4
m_x373:
        ld (style),a
        ld a,(ix+10)
        add a,a
        ld l,a
        ld h,0
        ld de,m_ecritures
        add hl,de
        ld a,(hl)
        inc hl
        nop
        rst #20
        ld h,(hl)
        ld l,a
        ld a,(ix+7)
        add a,s_banque&255
        ld e,a
        ld d,s_banque>>8
        ld a,(de)
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        jp (hl)
m_j_cmd:
        ld hl,frappe
        ld a,(hl)
        or a
        jp z,m_x374
        ld (hl),0
        dec a
        ld l,a
        ld h,0
        ld de,#A690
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
        jp nz,m_n_lettre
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
m_x374:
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
        jr c,m_x375
        ld a,9
        jr m_x376
m_x375:
        ds 4
m_x376:
        ld e,a
        ld a,(mode)
        rlca
        rlca
        rlca
        rlca
        or e
        add a,a
        ld l,a
        ld h,0
        ld de,m_actions
        add hl,de
        ld a,(hl)
        rst #20
        inc hl
        ld h,(hl)
        ld l,a
        push hl
        pop hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        jp (hl)
m_f_signe:
        ld c,0
        or a
        jp z,m_x437
        ld c,63
        jp p,m_x438
        neg
        ld c,64
        jr m_x439
m_x438:
        ds 7
m_x439:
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
m_x437:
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
        jp nz,m_x440
        ld a,0
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_cinq
m_x440:
        ld c,a
        add a,a
        add a,c
        add a,2
        srl a
        srl a
        ld c,0
        or a
        jr z,m_x441
        ld c,64
        jr m_x442
m_x441:
        ds 4
m_x442:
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
        ld l,a
        ld h,0
        ld de,BCD
        add hl,de
        ld d,(hl)
        ld a,b
        and 15
        or a
        daa
        add a,d
        daa
        ld b,a
        nop
        rst #08
        and 15
        add a,1
        ld hl,#5E40+12
        ld (hl),a
        dec l
        ld a,b
        rrca
        rrca
        rrca
        rrca
        and 15
        jr z,m_x443
        add a,1
        ld (hl),a
        dec l
        jr m_x444
m_x443:
        ds 7
m_x444:
        ld (hl),c
        nop
        nop
        rst #20
        nop
        jp m_t_pret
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
        ld a,(ix+11)
        and 127
        add a,c
        ld c,a
        ld a,144
        sub c
        srl a
        ld hl,TEMPS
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
        jp m_f_table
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
        srl a
        ld hl,HERTZ
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_table
m_f_rien:
        ld a,64
        ld (#5E40+12),a
        nop
        nop
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_pret
m_f_mot:
        add a,(ix+11)
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_cinq
m_f_cinq:
        ld hl,MOTS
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
        jp m_f_table
m_f_table:
        ld e,a
        ld d,0
        add hl,de
        ex de,hl
        add hl,hl
        add hl,hl
        add hl,de
        ld de,#5E40+8
        ldi
        jr $+2
        rst #08
        ldi
        ldi
        ldi
        ldi
        inc hl
        dec hl
        push hl
        pop hl
        rst #20
        nop
        jp m_t_pret
m_f_famille:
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
        ld a,b
        rst #08
        add a,29
        jr $+2
        push hl
        pop hl
        rst #38
        rst #20
        nop
        jp m_f_cinq
m_f_image:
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
        add a,192+1
        ld l,a
        ld h,177
        ld a,(de)
        sub (hl)
        ld c,a
        inc e
        ld a,(de)
        srl a
        add a,c
        nop
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        jp m_f_nombre
m_f_place:
        ld a,(place)
        inc a
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_nombre
m_f_nom:
        ld hl,s_nom
        ld de,#5E40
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
        ld a,(mode)
        cp 2
        jp nz,m_x445
        ld a,(curseur)
        or #40
        ld (style),a
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_pret
m_x445:
        jr $+2
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_blanc
m_f_blanc:
        ld a,(style)
        cp #20
        jr z,m_x446
        ld a,#10+13
        ld (style),a
        jr m_x447
m_x446:
        ds 8
m_x447:
        jr $+2
        push hl
        pop hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_t_pret
m_f_contenu:
        ld a,(place)
        ld h,a
        ld l,0
        srl h
        rr l
        srl h
        rr l
        ld de,#7C00+51
        add hl,de
        ld de,#5E40
        ld a,76
        nop
        rst #08
        ld (de),a
        inc e
        xor a
        ld (de),a
        inc e
        ldi
        ldi
        ldi
        ldi
        inc hl
        dec hl
        rst #20
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        nop
        rst #08
        ld a,(sel)
        ld hl,pa_seg
        cp (hl)
        jr z,m_x448
        ld a,2
        ld (style),a
        jr m_x449
m_x448:
        ds 8
m_x449:
        inc hl
        dec hl
        push hl
        pop hl
        rst #20
        nop
        jp m_t_pret
m_f_action:
        ld a,(ix+11)
        add a,a
        add a,a
        ld c,a
        add a,a
        add a,c
        ld l,a
        ld h,0
        ld de,ACTIONS
        add hl,de
        ld de,#5E40
        ldi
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
        jr $+2
        jr $+2
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        nop
        jp m_f_blanc
m_actions:
        dw m_c_son,m_c_son,m_c_octave,m_c_octave,m_c_rien,m_c_regler,m_c_finir,m_c_silence,m_c_suivante,m_c_banque,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien
        dw m_e_ligne,m_e_ligne,m_e_valeur,m_e_valeur,m_c_rien,m_e_action,m_e_fermer,m_c_silence,m_e_suivante,m_e_page,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien
        dw m_n_finir,m_n_finir,m_n_curseur,m_n_curseur,m_n_effacer,m_n_finir,m_n_finir,m_n_espace,m_n_finir,m_n_chiffre,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien
        dw m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_quitter,m_c_rester,m_c_rester,m_c_rester,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien
m_formats: dw m_v_nombre,m_v_nombre,m_v_baisse,m_v_phase,m_v_temps,m_v_temps,m_v_mot,m_v_famille,m_v_image,m_c_rien,m_v_place,m_v_place,m_c_rien
m_ecritures: dw m_f_nombre,m_f_signe,m_f_baisse,m_f_phase,m_f_temps,m_f_hertz,m_f_mot,m_f_famille,m_f_image,m_f_nom,m_f_place,m_f_contenu,m_f_action

; --- les variables de cette partie ------------------------------------------------------
mode:     db 0                  ; 0 : jouer ; 1 : régler ; 2 : écrire un nom ; 3 : quitter ?
ed_page:  db 0                  ; la page de réglages,
sel:      db 1                  ;   et la ligne choisie
curseur:  db 0                  ; dans le nom
vierge:   db 0                  ; pas encore touché
place:    db 0                  ; dans la banque de l'utilisateur
message:  db 0
modif:    db 0                  ; 1 : le son a changé depuis qu'il a été lu
a_faire:
enreg:    db 0                  ; 1 : à enregistrer
cmd:      db 0                  ; la commande à faire
frappe:   db 0                  ; la touche (+ 1) d'une lettre
pa_et:    db 0                  ; 1 : une ligne est en cours de dessin
rebond:   db 0
rep_c:    db 0                  ; la commande qui se répète, combien de fois, et quand
rep_n:    db 0
rep_t:    dw 0
sens:     db 0
pas:      db 0
avant:    db 0
tmp_n:    db 0
sale:     db 0,0,#FE,#07        ; les 27 lignes à refaire (la liste, quand le son sera connu)
pa_seg:   db 0
pa_large: db 0
pa_aff:   dw 0
pa_ecran: dw 0
pa_place: db 0                  ; la seconde couleur : à partir d'ici, sur tant de lettres
pa_combien: db 0
pa_c1:    db 0
pa_c2:    db 0
style:    db 0
aff_poly: db 0
aff_son:  db #FF

m_fin_fen:
        assert $ <= #531D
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
        ld (mod_x),a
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
m_e_ligne:
        ld a,(sel)
        ld e,a
        add a,b
        ld d,a
        push de
        ld a,e
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_marque
        jr $+2
        rst #20
        ld a,(ed_page)
        ld c,a
        ld a,(s_banque)
        or a
        ld a,c
        jr nz,m_x379
        add a,7
        jr m_x380
m_x379:
        ds 4
m_x380:
        add a,a
        add a,a
        add a,a
        add a,a
        ld l,a
        ld h,0
        ld de,PAGES
        add hl,de
        rst #08
        ld b,(hl)
        pop de
        ld a,d
        or a
        jr nz,m_x381
        ld a,b
m_x381:
        ld c,a
        ld a,b
        cp c
        jr nc,m_x382
        ld c,1
        jr m_x383
m_x382:
        ds 4
m_x383:
        ld a,c
        ld (sel),a
        jr $+2
        jr $+2
        rst #20
        jr $+2
        call m_marque
        nop
        inc hl
        dec hl
        jp m_echange
m_e_page:
        ld a,(s_banque)
        or a
        ld d,7
        jr nz,m_x384
        ld d,5
        jr m_x385
m_x384:
        ds 4
m_x385:
        ld a,c
        sub 16
        cp d
        jp c,m_x386
        jr $+2
        jr $+2
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_x386:
        ld (ed_page),a
        ld a,1
        rst #08
        ld (sel),a
        ld hl,#FFFF
        ld (sale),hl
        nop
        nop
        rst #38
        jp m_echange
m_e_suivante:
        ld a,(s_banque)
        or a
        ld d,7
        jr nz,m_x387
        ld d,5
        jr m_x388
m_x387:
        ds 4
m_x388:
        ld a,(ed_page)
        inc a
        cp d
        jr c,m_x389
        xor a
m_x389:
        ld (ed_page),a
        rst #08
        ld a,1
        ld (sel),a
        ld hl,#FFFF
        ld (sale),hl
        rst #38
        jp m_echange
m_e_fermer:
        xor a
        ld (mode),a
        ld hl,#FFFF
        ld (sale),hl
        ld hl,sale+2
        ld a,(hl)
        or #1E+#01
        ld (hl),a
        nop
        inc hl
        dec hl
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_e_action:
        ld a,(sel)
        inc hl
        dec hl
        rst #38
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_fiche
        ld a,(ix+10)
        cp 9
        jp nz,m_x390
        ld a,2
        ld (mode),a
        nop
        rst #08
        ld (vierge),a
        xor a
        ld (curseur),a
        ld a,(sel)
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #20
        jr $+2
        call m_marque
        ld hl,sale+2
        rst #20
        ld a,(hl)
        or #1E
        ld (hl),a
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
m_x390:
        cp 12
        jp z,m_x391
        nop
        nop
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_x391:
        nop
        nop
        rst #08
        ld a,(ix+11)
        or a
        jp nz,m_x392
        inc a
        ld (enreg),a
        ld (message),a
        ld a,15
        inc hl
        dec hl
        push hl
        pop hl
        rst #20
        jr $+2
        call m_marque
        nop
        inc hl
        dec hl
        jp m_echange
m_x392:
        ld a,255
        ld (son),a
        xor a
        ld (message),a
        ld hl,#FFFF
        ld (sale),hl
        ld hl,sale+2
        rst #20
        ld a,(hl)
        or #1E+#01
        ld (hl),a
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
m_e_valeur:
        ld a,b
        ld (sens),a
        ld a,(rep_n)
        cp 12
        ld a,b
        jr c,m_x393
        add a,a
        add a,a
        jr m_x394
m_x393:
        ds 4
m_x394:
        ld (pas),a
        ld a,(sel)
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_fiche
        ld a,(ix+10)
        add a,a
        ld l,a
        ld h,0
        ld de,m_formats
        add hl,de
        ld a,(hl)
        rst #08
        inc hl
        ld h,(hl)
        ld l,a
        ld a,(ix+7)
        add a,s_banque&255
        ld e,a
        ld d,s_banque>>8
        ld a,(de)
        ld (avant),a
        jr $+2
        push hl
        pop hl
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
        ld b,(ix+8)
        cp b
        jr nc,m_x395
        ld a,b
m_x395:
        ld b,(ix+9)
        nop
        nop
        rst #08
        cp b
        jr c,m_x396
        ld a,b
m_x396:
        sub 128
        ld (de),a
        ld a,(ix+10)
        cp 1
        ld a,(ix+11)
        jr z,m_x397
        xor a
m_x397:
        or a
        jp z,m_x398
        dec a
        ld hl,s_plfo
        rst #20
        jr z,m_x399
        ld hl,s_cenv
        jr m_x400
m_x399:
        ds 5
m_x400:
        ld b,0
        ld a,(hl)
        inc hl
        or a
        jp p,m_x401
        neg
        jr m_x402
m_x401:
        ds 5
m_x402:
        add a,b
        ld b,a
        ld a,(hl)
        inc hl
        or a
        nop
        rst #08
        jp p,m_x403
        neg
        jr m_x404
m_x403:
        ds 5
m_x404:
        add a,b
        ld b,a
        ld a,(hl)
        inc hl
        or a
        jp p,m_x405
        neg
        jr m_x406
m_x405:
        ds 5
m_x406:
        add a,b
        ld b,a
        cp 64
        inc hl
        dec hl
        rst #20
        jr c,m_x407
        ld a,(avant)
        ld (de),a
        jr m_x408
m_x407:
        ds 8
m_x408:
        nop
        rst #38
        rst #08
        nop
        push hl
        pop hl
        rst #38
m_x398:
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
        ld a,(ix+10)
        cp 4
        jr nz,m_x409
        ld a,(ix+9)
        sub c
        jr m_x410
m_x409:
        ld a,c
        sub (ix+8)
        ds 2
m_x410:
        ld b,a
        ld a,c
        or a
        nop
        rst #08
        jr nz,m_x411
        ld b,#FE
        jr m_x412
m_x411:
        ds 4
m_x412:
        ld a,(pas)
        add a,a
        add a,b
        jp p,m_x413
        xor a
        ld b,(ix+11)
        bit 7,b
        jp z,m_x414
        ld (de),a
        nop
        nop
        rst #20
        nop
        jp m_v_fait
m_x414:
        inc hl
        dec hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x413:
        ld c,a
        ld a,(ix+9)
        sub (ix+8)
        ld b,a
        ld a,c
        nop
        nop
        rst #20
        cp b
        jr c,m_x415
        ld a,b
m_x415:
        ld c,a
        ld a,(ix+10)
        cp 4
        jr nz,m_x416
        ld a,(ix+9)
        sub c
        jr m_x417
m_x416:
        ld a,(ix+8)
        add a,c
        ds 2
m_x417:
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
        jp p,m_x418
        ld a,11-1
        jr m_x419
m_x418:
        ds 5
m_x419:
        cp 11
        jr c,m_x420
        xor a
m_x420:
        ld c,a
        ld a,b
        add a,a
        add a,a
        add a,192+3
        ld l,a
        ld h,177
        ld b,(hl)
        ld a,c
        add a,a
        rst #20
        add a,a
        add a,192
        ld l,a
        ld a,(hl)
        inc l
        ld c,a
        ld a,(s_banque)
        cp c
        ld a,c
        ld (s_banque),a
        jp z,m_x421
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
m_x421:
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
        ld a,(ix+11)
        or a
        jp nz,m_x422
        ld a,b
        sub (hl)
        ld hl,s_transp
        add a,(hl)
        add a,128
        ld b,128-24
        cp b
        jr nc,m_x423
        ld a,b
m_x423:
        nop
        rst #20
        ld b,128+24
        cp b
        jr c,m_x424
        ld a,b
m_x424:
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
m_x422:
        ld hl,(sale)
        ld a,l
        or #1E
        ld l,a
        ld (sale),hl
        jr $+2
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
        add a,192+1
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
        jp p,m_x425
        xor a
        jr m_x426
m_x425:
        ds 4
m_x426:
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
        jr c,m_x427
        ld a,b
m_x427:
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
m_v_place:
        ld a,(sens)
        ld hl,place
        add a,(hl)
        and 15
        ld (hl),a
        ld a,3
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_marque
        ld a,2
        nop
        rst #20
        jr $+2
        call m_marque
        nop
        inc hl
        dec hl
        jp m_echange
m_v_fait:
        ld a,1
        ld (maj),a
        ld (edite),a
        ld hl,modif
        cp (hl)
        jp z,m_x428
        ld (hl),a
        ld hl,sale+2
        ld a,(hl)
        or #01
        rst #08
        ld (hl),a
        jr $+2
        push hl
        pop hl
        rst #38
        rst #20
        jr $+2
        rst #38
m_x428:
        ld a,(sel)
        nop
        inc hl
        dec hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        jr $+2
        call m_marque
        nop
        inc hl
        dec hl
        jp m_echange
m_c_quitter:
        jp m_quitter
m_j_disque:
        jp m_disque
m_j_photo:
        ld a,(m_debj)
        ld h,a
        ld l,0
        ld b,a
        ld a,(m_fin)
        sub b
        ld e,a
        ld d,#AC
        ld a,(de)
        ld c,a
        set 7,e
        ld a,(de)
        ld d,a
        ld e,c
        ld b,#3D
        ld ix,#AE90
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
        ld c,h
        ld a,(bc)
        ld (ix+0),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+1),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+2),a
        add hl,de
        ld c,h
        ld a,(bc)
        ds 2
        ex af,af'
        exx
m_h54:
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
        ld (ix+3),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+4),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+5),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+6),a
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
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+7),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+8),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+9),a
        add hl,de
        ld c,h
        ds 1
        ex af,af'
        exx
m_h55:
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
        ld a,(bc)
        ld (ix+10),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+11),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+12),a
        add hl,de
        ld c,h
        ld a,(bc)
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
        ld (ix+13),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+14),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+15),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+16),a
        ex af,af'
        exx
m_h56:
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
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+17),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+18),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+19),a
        add hl,de
        ld c,h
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
        ld a,(bc)
        ld (ix+20),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+21),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+22),a
        add hl,de
        ld c,h
        ld a,(bc)
        ds 3
        ex af,af'
        exx
m_h57:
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
        ld (ix+23),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+24),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+25),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+26),a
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
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+27),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+28),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+29),a
        add hl,de
        ld c,h
        ds 1
        ex af,af'
        exx
m_h58:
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
        ld a,(bc)
        ld (ix+30),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+31),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+32),a
        add hl,de
        ld c,h
        ld a,(bc)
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
        ld (ix+33),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+34),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+35),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+36),a
        ex af,af'
        exx
m_h59:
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
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+37),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+38),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+39),a
        add hl,de
        ld c,h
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
        ld a,(bc)
        ld (ix+40),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+41),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+42),a
        add hl,de
        ld c,h
        ld a,(bc)
        ds 3
        ex af,af'
        exx
m_h60:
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
        ld (ix+43),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+44),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+45),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+46),a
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
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+47),a
        add hl,de
        ds 24
        ex af,af'
        exx
m_h61:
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
DQ_TITRE  equ 1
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
;   DQ_GRAINE début de la somme          DQ_TITRE   la ligne du titre, dans sale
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
        ld hl,sale              ; lignes à refaire : 1 à 5 et 15, le titre
        ld a,(hl)
        or #3E
        ld (hl),a
        inc hl
        set 7,(hl)
        inc hl
        ld a,(hl)
        or DQ_TITRE
        ld (hl),a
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
m_trace:
        ld a,(de)
        ld l,a
        ld a,e
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ld a,(hl)
        inc h
        ld h,(hl)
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
        add hl,bc
        inc bc
        ex (sp),hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ds 1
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
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        inc bc
        ex (sp),hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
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
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        inc bc
        ex (sp),hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
        ds 1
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
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        inc bc
        ex (sp),hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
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
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        inc bc
        ex (sp),hl
        xor a
        ld (hl),a
        ds 1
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
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        inc bc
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
        ex (sp),hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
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
        add hl,bc
        inc bc
        ex (sp),hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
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
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        inc bc
        ex (sp),hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
        ex af,af'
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
        ex af,af'
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        inc bc
        ex (sp),hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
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
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        inc bc
        ex (sp),hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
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
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        inc bc
        ex (sp),hl
        xor a
        ld (hl),a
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
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld a,(de)
        ld l,a
        ld a,e
        add a,ixl
        ld e,a
        ld a,ixh
        ld h,a
        ld a,(hl)
        inc h
        ld h,(hl)
        ld l,a
        add hl,bc
        inc bc
        ds 3
        exx
m_h53:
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
        ex (sp),hl
        xor a
        ld (hl),a
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld sp,#C000
        ds 10
        jp m_echange
m_j_s0:
        ld de,#AE90
        ld bc,#C42E
        ld sp,#ADA0
        ld ix,#A601
        jp m_trace
m_j_s1:
        ld de,#AE9C
        ld bc,#C43A
        ld sp,#ADB8
        ld ix,#A601
        jp m_trace
m_j_s2:
        ld de,#AEA8
        ld bc,#C446
        ld sp,#ADD0
        ld ix,#A601
        jp m_trace
m_j_s3:
        ld de,#AEB4
        ld bc,#C452
        ld sp,#ADE8
        ld ix,#A601
        jp m_trace
m_j_f0:
        ld hl,dcad
        ld a,(m_fl2+1)
        sub #40
        sub (hl)
        jr nc,m_x452
        xor a
m_x452:
        ld c,a
        srl a
        srl a
        ld b,a
        ld a,c
        sub b
        ld b,a
        ld a,64
        sub b
        ld e,a
        ld a,(m_flq+1)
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
        and 15
        cp 15
        jr nz,m_x453
        xor a
        ld e,a
        jr m_x454
m_x453:
        ds 4
m_x454:
        ld d,a
        and 2
        rrca
        rrca
        or e
        ld e,a
        ld a,d
        rrca
        rrca
        and 3
        add a,#A8
        ld d,a
        ld hl,(aff_f)
        or a
        sbc hl,de
        ds 2
        ex af,af'
        exx
m_h62:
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
        jp nz,m_x455
        ld hl,tache
        inc (hl)
        inc (hl)
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        jp z,m_x456
        ds 7
        jp m_echange
m_x456:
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
        ds 4
        jp m_j_suite
m_x455:
        ld (aff_f),de
        ld bc,#C29D
        ld sp,#AD60
        ld ix,#A602
        ds 1
        jp m_trace
m_j_f1:
        ld de,(aff_f)
        ld a,e
        add a,24
        ld e,a
        ld bc,#C2A9
        ld sp,#AD78
        ld ix,#A602
        ds 11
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
m_h63:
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
        ds 20
        jp m_trace
m_j_a0:
        ld a,(m_fa1+1)
        ld d,a
        ld a,(m_bk+1)
        ld e,a
        ld hl,(aff_a)
        or a
        sbc hl,de
        jp nz,m_x457
        ld hl,tache
        inc (hl)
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
        inc (hl)
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        jp z,m_x458
        ds 19
        ex af,af'
        exx
m_h64:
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
m_x458:
        ds 19
        ex af,af'
        exx
m_h65:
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
        jp m_j_suite
m_x457:
        ld (aff_a),de
        ld b,#7F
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
        ld c,e
        out (c),c
        ld e,0
        ld bc,#C10D
        ld sp,#AD00
        ld ix,#A40B
        ds 21
        ex af,af'
        exx
m_h66:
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
        ds 20
        jp m_trace
m_j_a1:
        ld de,(aff_a)
        ld b,#7F
        ld c,e
        out (c),c
        ld e,132
        ld bc,#C119
        ld sp,#AD18
        ld ix,#A40B
        ds 6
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
m_h67:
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
        ds 20
        jp m_trace
m_j_b0:
        ld a,(m_fb1+1)
        ld d,a
        ld a,(m_bk+1)
        ld e,a
        ld hl,(aff_b)
        or a
        sbc hl,de
        jp nz,m_x459
        ld hl,tache
        inc (hl)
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
        inc (hl)
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        jp z,m_x460
        ds 19
        ex af,af'
        exx
m_h68:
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
m_x460:
        ds 19
        ex af,af'
        exx
m_h69:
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
        jp m_j_suite
m_x459:
        ld (aff_b),de
        ld b,#7F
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
        ld c,e
        out (c),c
        ld e,0
        ld bc,#C127
        ld sp,#AD30
        ld ix,#A40B
        ds 21
        ex af,af'
        exx
m_h70:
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
        ds 20
        jp m_trace
m_j_b1:
        ld de,(aff_b)
        ld b,#7F
        ld c,e
        out (c),c
        ld e,132
        ld bc,#C133
        ld sp,#AD48
        ld ix,#A40B
        ds 6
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
m_h71:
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
        ds 20
        jp m_trace
m_onde_v:
        add a,a
        add a,a
        add a,a
        add a,a
        add a,17
        ld l,a
        ld h,#3F
        ld e,(hl)
        inc l
        ld d,(hl)
        ld a,l
        add a,22-18
        ld l,a
        ld c,(hl)
        ld h,d
        ld l,e
        nop
        rst #08
        add hl,hl
        add hl,hl
        add hl,de
        add hl,hl
        add hl,hl
        ld a,h
        sub 34
        jr nc,m_x461
        xor a
m_x461:
        ld b,5
        cp b
        jr nc,m_x462
        ld a,b
m_x462:
        ld e,a
        ld a,c
        inc a
        ld b,a
        rst #20
        add a,a
        add a,b
        srl a
        srl a
        srl a
        ld c,a
        ld d,0
        ret
m_j_voix:
        ld hl,vo_n
        ld a,(hl)
        inc a
        cp 6
        jr c,m_x463
        xor a
m_x463:
        ld (hl),a
        bit 0,a
        jp nz,m_x464
        and 6
        push hl
        pop hl
        rst #20
        jr $+2
        call m_onde_v
        ld a,22
        sub c
        ld b,a
        sla c
        ld hl,#3F80
m_x465:
        ld a,d
        add a,e
        ld d,a
        rla
        sbc a,a
        and c
        add a,b
        nop
        rst #08
        ld (hl),a
        inc l
        ld a,d
        add a,e
        ld d,a
        rla
        sbc a,a
        and c
        add a,b
        ld (hl),a
        inc l
        ld a,d
        add a,e
        ld d,a
        rla
        sbc a,a
        and c
        add a,b
        ld (hl),a
        inc l
        ld a,d
        add a,e
        ld d,a
        rla
        sbc a,a
        and c
        add a,b
        nop
        rst #20
        ld (hl),a
        inc l
        ld a,l
        cp #98
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        jp nz,m_x465
        nop
        push hl
        pop hl
        rst #08
        jr $+2
        rst #38
m_x464:
        ld a,(vo_n)
        ld b,a
        and 6
        add a,a
        nop
        rst #20
        add a,vo_cadres&255
        ld l,a
        ld h,vo_cadres>>8
        ld e,(hl)
        inc l
        ld d,(hl)
        inc l
        ld a,(hl)
        inc l
        ld h,(hl)
        ld l,a
        ld a,b
        rrca
        sbc a,a
        and 12
        ld c,a
        ld b,0
        add hl,bc
        add hl,bc
        rst #08
        ex de,hl
        add hl,bc
        add a,#80
        ld b,h
        ld c,l
        ex de,hl
        ld e,a
        ld d,#3F
        ld ix,#A601
        ld sp,hl
        ds 17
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
m_h72:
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
        ds 20
        jp m_trace
m_j_melange:
        ld hl,vo_m
        ld a,(hl)
        inc a
        cp 3
        jr c,m_x466
        xor a
m_x466:
        ld (hl),a
        or a
        jp nz,m_x467
        ld hl,#AE90
        ld a,#E0
m_x468:
        ld (hl),a
        inc l
        ld (hl),a
        rst #20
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
        bit 6,l
        jr $+2
        push hl
        pop hl
        rst #08
        inc hl
        dec hl
        rst #38
        jp z,m_x468
        nop
        inc hl
        dec hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        rst #38
m_x467:
        ld a,(vo_m)
        add a,a
        nop
        inc hl
        dec hl
        rst #20
        jr $+2
        call m_onde_v
        ld a,c
        ld b,5
        cp b
        jr c,m_x469
        ld a,b
m_x469:
        ld c,a
        ld hl,#AE90
m_x470:
        ld a,d
        add a,e
        ld d,a
        rla
        sbc a,a
        and c
        rst #08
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
        add a,(hl)
        ld (hl),a
        inc l
        ld a,d
        add a,e
        ld d,a
        rla
        rst #20
        sbc a,a
        and c
        add a,(hl)
        ld (hl),a
        inc l
        ld a,l
        cp #C0
        ex (sp),hl
        ex (sp),hl
        jp nz,m_x470
        jr $+2
        jr $+2
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
        if ($ & #FF) > 216
        ds 256-($ & #FF)
        endif
vo_cadres: dw #C10D,#AD00,#C127,#AD30,#C29D,#AD60
vo_taches: dw m_j_voix,m_j_voix,m_j_voix,m_j_voix,m_j_voix,m_j_voix,m_j_melange,m_j_melange,m_j_melange,m_j_s0,m_j_s1,m_j_s2,m_j_s3
vo_fin:
m_fin_courbes:
        assert $ <= #BF00
