; ============================================================================
; Fichier généré par tools/gen_moteur.py - ne pas modifier à la main.
; Le moteur sonore joué en direct : voir ce programme et docs/moteur.md.
;
;   jp moteur       interruptions coupées, tables prêtes, puce muette
; ============================================================================
POLICE    equ #532C
PRETS     equ #55DC
FICHES    equ #58DE
MOTS      equ #5BA2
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
        xor a
        ld (ctl+8),a
        ld (porte),a
        dec a
        ld (coup),a
        jr m_x2
m_x1:
        ds 16
m_x2:
        ld a,(ctl+1)
        srl a
        ld (mol),a
        ld d,a
        nop
        rst #08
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
        ld a,(s_vib)
        add a,b
        ld b,63
        jr $+2
        rst #20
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
        sub 64
        sra a
        sra a
        nop
        rst #08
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
        and 1
        add a,#4E
        ld h,a
        ld a,l
        nop
        rst #20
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
        srl a
        srl a
        nop
        nop
        rst #08
        ld (att_vol),a
        ret
m_vie:
        ld a,(veille)
        cp 11
        jr c,m_x42
        sub 8
        jr m_x43
m_x42:
        ds 4
m_x43:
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
        ld (veille),a
        ld a,(logt)
        ld c,a
        ld a,(e1_vit)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(e1_ph)
        add hl,de
        jp nc,m_x44
        ld a,(e1_et)
        dec a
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
        jp nz,m_x45
        ld a,2
        ld (e1_et),a
        ld a,#44
        ld (m_e1+1),a
        ld hl,(s_dec)
        ld a,l
        ld (e1_vit),a
        ld a,h
        ld (e1_max),a
        ld hl,0
        jp m_x46
m_x45:
        ld hl,#FFFF
        ld a,(e1_max)
        cp 63
        jr c,m_x47
        xor a
        ld (e1_et),a
        jr m_x48
m_x47:
        ds 7
m_x48:
        ds 14
m_x46:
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
        ds 33
m_x44:
        ld (e1_ph),hl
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
        ld l,h
m_e1:
        ld h,#43
        ld b,(hl)
        ld a,(e1_max)
        cp b
        jr c,m_x49
        ld a,b
m_x49:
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
        jp nc,m_x50
        ld a,(e2_et)
        dec a
        ld hl,#FFFF
        jp nz,m_x51
        ld a,2
        ld (e2_et),a
        ld a,(s_dec2)
        ld (e2_vit),a
        ld a,(s_sus2)
        ld (e2_cible),a
        ld b,a
        ds 2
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
        ld a,63
        sub b
        ld (e2_ecart),a
        ld hl,0
        ds 29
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
        ds 14
m_x51:
        ds 24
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
        ds 3
m_x50:
        ld (e2_ph),hl
        ld l,h
        ld h,#45
        ld d,(hl)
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
        srl a
        ld (e2),a
        ld a,(s_lfov)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(l_ph)
        add hl,de
        ld (l_ph),hl
        ld l,h
m_lfo:
        ld h,#46
        ld a,(hl)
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
        ld (tmp),a
        ld a,(s_fondu)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(f_ph)
        add hl,de
        jr nc,m_x52
        ld hl,#FFFF
        jr m_x53
m_x52:
        ds 5
m_x53:
        ld (f_ph),hl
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
        ld a,h
        srl a
        srl a
        ld d,a
        ld a,(tmp)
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
        ld hl,(cible)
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
        ld de,(haut)
        or a
        sbc hl,de
        jp z,m_x54
        ld (ecart),hl
        ld a,(s_gliss)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(ecart)
        ds 1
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
        bit 7,h
        jr nz,m_x55
        or a
        sbc hl,de
        ld a,h
        cpl
        jr m_x56
m_x55:
        add hl,de
        ld a,h
        ds 5
m_x56:
        add a,a
        jr c,m_x57
        ld hl,0
        jr m_x58
m_x57:
        ds 5
m_x58:
        ex de,hl
        ld hl,(cible)
        or a
        sbc hl,de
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
        ld (haut),hl
        ds 9
m_x54:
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
        add a,a
        sbc a,a
        ld h,a
        ld a,(ctl)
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
        srl h
        rr l
        ld a,l
        and #F0
        ld l,a
        ld de,(p_table)
        add hl,de
        ld a,(etape)
        cp 2
        jr nz,m_x59
        ld hl,(entree)
        jr m_x60
m_x59:
        ds 7
m_x60:
        ld (entree),hl
        ds 2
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
        ld a,(premiere)
        or l
        ld l,a
        ld a,(hl)
        inc l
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
        ld (m_pa+1),bc
        ld a,(hl)
        inc l
        ld (per),a
        ld a,(hl)
        inc l
        ld (per+1),a
        ld a,(hl)
        ld (logt),a
        ld a,(s_boct)
        rra
        ds 7
        ex af,af'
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
        ex af,af'
        jr nc,m_x61
        sla e
        rl d
        sla c
        rl b
        jr m_x62
m_x61:
        ds 10
m_x62:
        ld (m_sb+1),de
        ld (tmp_h),bc
        ld a,(logt)
        ld c,a
        ld a,(s_derive)
        add a,c
        ld l,a
        ld h,#41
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
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(derive)
        add hl,de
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
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld hl,tmp
        add a,(hl)
        ld hl,s_phase
        add a,(hl)
        ld h,a
        ld a,(derive)
        ld l,a
        ld bc,(tmp_h)
        add hl,bc
        ld (m_pb+2),hl
        ds 4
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
        ld a,(e2)
        ld d,a
        ld a,(s_cenv)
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
        ld a,(s_clfo)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ds 1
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
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        add a,c
        ld c,a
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
        ld hl,dcad
        add a,(hl)
        ld hl,coupe_m
        add a,(hl)
        jp po,m_x63
        add a,a
        sbc a,a
        and #7F
        jr m_x64
m_x63:
        ds 7
m_x64:
        add a,c
        jp po,m_x65
        add a,a
        sbc a,a
        and #7F
        jr m_x66
m_x65:
        ds 7
m_x66:
        jp p,m_x67
        xor a
        jr m_x68
m_x67:
        ds 4
m_x68:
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
        or #80
        ld l,a
        ld h,#4C
        ld b,(hl)
        ld a,b
        inc a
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
        ld (m_flq+1),a
        ld a,(e2)
        ld d,a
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
        ld a,(n_abase)
        add a,c
        jp po,m_x69
        add a,a
        sbc a,a
        and #7F
        jr m_x70
m_x69:
        ds 7
m_x70:
        jp p,m_x71
        xor a
        jr m_x72
m_x71:
        ds 4
m_x72:
        ld b,a
        ld a,(s_amax)
        cp b
        jr c,m_x73
        ld a,b
m_x73:
        srl a
        ld hl,s_apage
        add a,(hl)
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
        ld (m_fa1+1),a
        ld (m_fa2+1),a
        ld (m_fa3+1),a
        ld (m_fa4+1),a
        ld a,(s_bsuit)
        or a
        jr nz,m_x74
        ld c,a
m_x74:
        ld a,(n_bbase)
        add a,c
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
        jp po,m_x75
        add a,a
        sbc a,a
        and #7F
        jr m_x76
m_x75:
        ds 7
m_x76:
        jp p,m_x77
        xor a
        jr m_x78
m_x77:
        ds 4
m_x78:
        ld b,a
        ld a,(s_bmax)
        cp b
        jr c,m_x79
        ld a,b
m_x79:
        srl a
        ld hl,s_bpage
        add a,(hl)
        ld (m_fb1+1),a
        ds 1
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
        ld (m_fb2+1),a
        ld (m_fb3+1),a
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
        jr nc,m_x80
        ld hl,#FFFF
        jr m_x81
m_x80:
        ds 5
m_x81:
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
        ds 6
        ex af,af'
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
        ex af,af'
        jr nz,m_x82
        ld b,64
        jr m_x83
m_x82:
        ds 4
m_x83:
        ld a,(att_note)
        add a,b
        ld b,a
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
        ld a,b
        sub (hl)
        sra a
        ld b,a
        ld a,e
        sub b
        add a,c
        ld b,64
        cp b
        jr c,m_x84
        ld a,b
m_x84:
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
        ds 1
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
        add a,#20
        ld (m_so+1),a
        ld a,(s_sub)
        sub e
        jr nc,m_x85
        xor a
m_x85:
        ld c,a
        ld a,ixl
        add a,e
        ld b,a
        ld a,(s_bruit)
        sub b
        jr nc,m_x86
        xor a
m_x86:
        ld b,a
        ld hl,(per)
        ld a,(s_suboct)
        rra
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
        jr c,m_x87
        srl h
        rr l
        jr m_x88
m_x87:
        ds 6
m_x88:
        ld de,(e_ay)
        ld (e_ay),hl
        or a
        sbc hl,de
        ld a,h
        or l
        ld d,a
        ld hl,(e_ay+2)
        ds 5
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
        ld (e_ay+2),bc
        or a
        sbc hl,bc
        ld a,h
        or l
        or d
        jp z,m_x89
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
        ds 10
        call m_salve
        ds 13
m_x89:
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
        ld a,(m_fe+1)
        and #7F
        or b
        ld (m_deb),a
        ld (m_dep3+1),a
        ld a,c
        xor #80
        ld (m_dep1+1),a
        ld (m_dep2+1),a
        ld a,(lien_ok)
        ld b,a
        ld a,(rate)
        cpl
        and b
        ld a,#01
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
        jr z,m_x90
        ld a,#F2
        jr m_x91
m_x90:
        ds 4
m_x91:
        ld (m_al1),a
        ld c,a
        xor a
        ld (rate),a
        ld hl,m_flt
        ld a,(etape)
        dec a
        jr nz,m_x92
        ld hl,m_depart
        ld c,#01
        jr m_x93
m_x92:
        ds 7
m_x93:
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
        ld (m_suite+1),hl
        ld a,c
        ld (m_al2),a
        ds 29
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
        jr nz,m_x94
        ld a,1
        ld (muet),a
        jr m_x95
m_x94:
        ds 8
m_x95:
        ld a,(etape)
        or a
        jp nz,m_x96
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
        jp m_x97
m_x96:
        dec a
        jp nz,m_x98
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
        ld (m_h73),a
        ld (m_h74),a
        ds 2
        rst #08
        ld (m_h75),a
        ld (m_h76),a
        ld (m_h77),a
        ld (m_h78),a
        ld (m_h79),a
        ld (m_h80),a
        ld (m_h81),a
        ld (m_h82),a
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
        ld (m_h83),a
        ld bc,#7FC0
        out (c),c
        ld (m_h38),a
        ld (m_h39),a
        ld (m_h40),a
        ld (m_h41),a
        ld (m_h42),a
        ds 3
        rst #08
        ld (m_h43),a
        ld (m_h44),a
        ld (m_h45),a
        ld bc,#7FC7
        out (c),c
        jp m_x99
m_x98:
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
        jr c,m_x100
m_r3:
        sub 0
        jr m_x101
m_x100:
        ds 4
m_x101:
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
        ld (m_h73),a
        ld (m_h74),a
        ld (m_h75),a
        ld (m_h76),a
        ld (m_h77),a
        ld (m_h78),a
        ld (m_h79),a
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
        ld (m_h80),a
        ld (m_h81),a
        ld (m_h82),a
        ld (m_h83),a
        ld bc,#7FC0
        out (c),c
        ld (m_h38),a
        ld (m_h39),a
        ds 3
        rst #08
        ld (m_h40),a
        ld (m_h41),a
        ld (m_h42),a
        ld (m_h43),a
        ld (m_h44),a
        ld (m_h45),a
        ld bc,#7FC7
        out (c),c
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
        ds 34
        rst #08
        ds 22
m_x99:
        ds 13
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
m_x97:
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
        jr nc,m_x272
        ld (hl),e
        jr m_x273
m_x272:
        ds 4
m_x273:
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
        jr nc,m_x324
        ld (curseur),a
        jr m_x325
m_x324:
        ds 6
m_x325:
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
        jr z,m_x326
        dec a
m_x326:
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
        jp nz,m_x327
        ld a,c
        cp 37
        jr c,m_x328
        sub 26
        jr m_x329
m_x328:
        ds 4
m_x329:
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
m_x327:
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
        jp z,m_x330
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
m_x330:
        ld a,(curseur)
        ld e,a
        ld d,0
        ld hl,s_nom
        add hl,de
        ld (hl),c
        cp 9
        nop
        rst #08
        jr nc,m_x331
        inc a
m_x331:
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
        ld a,l
        cp taches_fin&255
        jr nz,m_x343
        ld hl,taches
        jr m_x344
m_x343:
        ds 5
m_x344:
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
        jr z,m_x102
        add a,a
m_x102:
        bit 1,b
        jr z,m_x103
        add a,a
        add a,a
        jr m_x104
m_x103:
        ds 4
m_x104:
        bit 2,b
        nop
        rst #08
        jr z,m_x105
        rlca
        rlca
        rlca
        rlca
        jr m_x106
m_x105:
        ds 6
m_x106:
        ld hl,sale
        bit 3,c
        jr z,m_x107
        inc hl
        jr m_x108
m_x107:
        ds 4
m_x108:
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
        jr nz,m_x109
        add a,7
        jr m_x110
m_x109:
        ds 4
m_x110:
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
m_x111:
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
        jr nz,m_x112
        ld d,e
m_x112:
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
        jp nz,m_x111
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
        jr nc,m_x113
        ld ixl,a
        jr m_x114
m_x113:
        ds 4
m_x114:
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
m_x115:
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
        jp nz,m_x115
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
        jp z,m_x116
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
m_x116:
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
        jp z,m_x117
        dec a
        ld (rebond),a
        jp m_x118
m_x117:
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
        ld a,(lien_ok)
        or a
        jp nz,m_x119
        ld a,b
        add a,2
        cp #48
        jr c,m_x120
        sub 5
        jr m_x121
m_x120:
        ds 4
m_x121:
        ld ixh,a
        ld e,a
        nop
        push hl
        pop hl
        rst #08
        nop
        rst #38
        call m_touches
        ld (#B350+5),a
        nop
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        push hl
        pop hl
m_x119:
        ld a,(mode)
        cp 2
        ld b,#43
        jr nz,m_x122
        ld b,#49
        jr m_x123
m_x122:
        ds 4
m_x123:
        ld a,ixl
        inc a
        cp #48
        jr nz,m_x124
        ld a,b
m_x124:
        rst #08
        cp #4A
        jr nz,m_x125
        ld a,#43
        jr m_x126
m_x125:
        ds 4
m_x126:
        ld (m_tx+1),a
        ld de,#B350
        ld hl,#B340
        ld a,(de)
        xor (hl)
        nop
        push hl
        pop hl
        rst #20
        jr nz,m_x127
        inc e
        inc l
        ld a,(de)
        xor (hl)
        jr m_x128
m_x127:
        ds 8
m_x128:
        jr nz,m_x129
        inc e
        inc l
        ld a,(de)
        xor (hl)
        jr m_x130
m_x129:
        ds 8
m_x130:
        nop
        nop
        push hl
        pop hl
        rst #08
        jr nz,m_x131
        inc e
        ld l,#48
        ld a,(de)
        xor (hl)
        jr m_x132
m_x131:
        ds 9
m_x132:
        jr nz,m_x133
        inc e
        ld a,ixl
        ld l,a
        ld a,(de)
        xor (hl)
        jr m_x134
m_x133:
        ds 10
m_x134:
        jr $+2
        jr $+2
        rst #20
        jr nz,m_x135
        inc e
        ld a,ixh
        ld l,a
        ld a,(de)
        xor (hl)
        jr m_x136
m_x135:
        ds 10
m_x136:
        jp z,m_x137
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
        jr z,m_x138
        inc e
m_x138:
        ld a,b
        and #CC
        jr z,m_x139
        set 1,e
        jr m_x140
m_x139:
        ds 4
m_x140:
        ld a,b
        and #F0
        jr $+2
        jr $+2
        rst #20
        jr z,m_x141
        set 2,e
        jr m_x142
m_x141:
        ds 4
m_x142:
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
        jp nz,m_x143
        cp #80
        nop
        nop
        rst #08
        jp nc,m_x144
        ld a,c
        or a
        jr nz,m_x145
        ld a,l
        sub 127
        ld (frappe),a
        jr m_x146
m_x145:
        ds 9
m_x146:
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
m_x144:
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
m_x143:
        ld a,b
        cp #80
        nop
        rst #08
        jp c,m_x147
        ld a,c
        or a
        jp nz,m_x148
        ld a,b
        ld (cmd),a
        cp #85
        jr c,m_x149
        xor a
m_x149:
        ld (rep_c),a
        ld hl,1560
        ld (rep_t),hl
        xor a
        rst #20
        ld (rep_n),a
        jp m_x150
m_x148:
        ld hl,rep_c
        ld a,b
        cp (hl)
        jr nz,m_x151
        ld (hl),0
        jr m_x152
m_x151:
        ds 5
m_x152:
        nop
        nop
        push hl
        pop hl
        rst #20
        push hl
        pop hl
m_x150:
        jp m_x153
m_x147:
        or a
        jp z,m_x154
        ld a,(octave)
        add a,b
        ld e,a
        ld a,(s_banque)
        or a
        jp z,m_x155
        ld a,c
        or a
        ld hl,touche
        jp nz,m_x156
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
        jp m_x157
m_x156:
        ld a,b
        nop
        rst #20
        cp (hl)
        jr nz,m_x158
        xor a
        ld (hl),a
        ld (porte),a
        jr m_x159
m_x158:
        ds 9
m_x159:
        ex (sp),hl
        ex (sp),hl
m_x157:
        jp m_x160
m_x155:
        ld a,c
        or a
        ld d,25
        jr $+2
        jr $+2
        rst #20
        jr z,m_x161
        ld d,0
        jr m_x162
m_x161:
        ds 4
m_x162:
        ld (ev_touche),de
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x160:
        nop
        nop
        rst #08
        push hl
        pop hl
m_x154:
        nop
        inc hl
        dec hl
        rst #38
        rst #20
        jr $+2
        push hl
        pop hl
m_x153:
        jr $+2
        jr $+2
m_x137:
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        inc hl
        dec hl
        rst #38
m_x118:
m_fen2:
        ld a,(rep_c)
        or a
        jp z,m_x163
        rst #20
        ld a,(muet)
        or a
        ld e,10
        jp nz,m_x164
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
m_x164:
        ld d,0
        ld hl,(rep_t)
        or a
        sbc hl,de
        ld (rep_t),hl
        jp nc,m_x165
        nop
        rst #08
        ld hl,280
        ld (rep_t),hl
        ld a,(rep_c)
        ld (cmd),a
        ld hl,rep_n
        ld a,(hl)
        cp 20
        jr nc,m_x166
        inc (hl)
        jr m_x167
m_x166:
        ds 5
m_x167:
        rst #20
        inc hl
        dec hl
        push hl
        pop hl
        rst #38
m_x165:
        nop
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
m_x163:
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
        jp z,m_x168
        jp m_c_rentre
m_x168:
        ld a,(rang)
        cpl
        and 1
        ld hl,muet
        or (hl)
        jp nz,m_x169
        ld a,(mod_x)
        ld c,a
        inc a
        cp 24
        jr c,m_x170
        xor a
m_x170:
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
m_x169:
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
        jr z,m_x171
        ld a,e
        ld (cible_n),a
        jr m_x172
m_x171:
        ds 7
m_x172:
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
        jp z,m_x173
        ld de,m_j_lien
        ld a,(enreg)
        or a
        nop
        inc hl
        dec hl
        rst #08
        jr z,m_x174
        ld de,m_j_disque
        jr m_x175
m_x174:
        ds 5
m_x175:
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
        jr z,m_x176
        ld de,m_j_texte
        jr m_x177
m_x176:
        ds 5
m_x177:
        ld a,(son)
        ld hl,aff_son
        cp (hl)
        jr z,m_x178
        ld de,m_j_son
        jr m_x179
m_x178:
        ds 5
m_x179:
        ld a,(cmd)
        nop
        nop
        rst #08
        ld hl,frappe
        or (hl)
        jr z,m_x180
        ld de,m_j_cmd
        jr m_x181
m_x180:
        ds 5
m_x181:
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
        jr z,m_x182
        ld de,m_j_note
        jr m_x183
m_x182:
        ds 5
m_x183:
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
m_x173:
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        rst #08
        and e
        jp z,m_x184
        jr $+2
        push hl
        pop hl
        rst #38
        jp m_echange
m_x184:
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
        jr nz,m_x185
        inc hl
        inc de
        ld a,(de)
        cp (hl)
        jr m_x186
m_x185:
        ds 10
m_x186:
        inc hl
        dec hl
        rst #08
        jr nz,m_x187
        inc hl
        inc de
        jr m_x188
m_x187:
        ds 6
m_x188:
        ld a,(hl)
        or a
        jr nz,m_x189
        ld a,(de)
        ld (hl),a
        jr m_x190
m_x189:
        ld (hl),0
        ds 3
m_x190:
        cp 36
        jr nc,m_x191
        add a,12
        jr m_x192
m_x191:
        ds 4
m_x192:
        nop
        rst #20
        cp 36
        jr nc,m_x193
        add a,12
        jr m_x194
m_x193:
        ds 4
m_x194:
        cp 36
        jr nc,m_x195
        add a,12
        jr m_x196
m_x195:
        ds 4
m_x196:
        cp 97
        jr c,m_x197
        sub 12
        jr m_x198
m_x197:
        ds 4
m_x198:
        cp 97
        nop
        nop
        rst #08
        jr c,m_x199
        sub 12
        jr m_x200
m_x199:
        ds 4
m_x200:
        cp 97
        jr c,m_x201
        sub 12
        jr m_x202
m_x201:
        ds 4
m_x202:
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
m_x203:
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
        jp nz,m_x203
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
        jr z,m_x204
        ld a,#F0
        jr m_x205
m_x204:
        ds 4
m_x205:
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
        jp z,m_x206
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
        jr nz,m_x207
        ld a,1
        ld (mode),a
        jr m_x208
m_x207:
        ds 8
m_x208:
        ld hl,sale+2
        ld a,(hl)
        or #1E
        ld (hl),a
        nop
        rst #08
        jp m_x209
m_x206:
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
m_x209:
        ld a,(s_banque)
        or a
        ld a,0
        jr nz,m_x210
        inc a
m_x210:
        ld hl,aff_poly
        cp (hl)
        jp z,m_x211
        ld (hl),a
        ld hl,sale+2
        ld a,(hl)
        or #E0
        nop
        rst #20
        ld (hl),a
        inc hl
        ld (hl),7
        nop
        inc hl
        dec hl
        rst #38
        rst #08
        nop
        nop
        rst #38
m_x211:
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
        jr nz,m_x212
        inc hl
        ld a,b
        add a,8
        ld b,a
        ld a,(hl)
        jr m_x213
m_x212:
        ds 10
m_x213:
        or a
        jr $+2
        jr $+2
        rst #08
        jr nz,m_x214
        inc hl
        ld a,b
        add a,8
        ld b,a
        ld a,(hl)
        jr m_x215
m_x214:
        ds 10
m_x215:
        or a
        jr nz,m_x216
        inc hl
        ld a,b
        add a,8
        ld b,a
        ld a,(hl)
        jr m_x217
m_x216:
        ds 10
m_x217:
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
        jr z,m_x218
        inc b
m_x218:
        ld a,d
        and #CC
        jr z,m_x219
        inc b
        inc b
        jr m_x220
m_x219:
        ds 4
m_x220:
        ld a,d
        and #F0
        jr $+2
        jr $+2
        rst #08
        jr z,m_x221
        ld a,b
        add a,4
        ld b,a
        jr m_x222
m_x221:
        ds 6
m_x222:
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
        jp nc,m_x223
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
m_x223:
        sub 17
        jp nc,m_x224
        jr $+2
        rst #20
        ld a,(mode)
        dec a
        cp 2
        jp nc,m_x225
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
        jr z,m_x226
        ld a,65
        jr m_x227
m_x226:
        ds 4
m_x227:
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
m_x225:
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
m_x224:
        cp 4
        nop
        rst #20
        jp nc,m_x228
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
m_x228:
        add a,20
        ld c,a
        ld a,(aff_poly)
        or a
        ld a,c
        jr z,m_x229
        add a,6
        jr m_x230
m_x229:
        ds 4
m_x230:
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
        jr c,m_x231
        ld (hl),1+1
        sub 10
        jr m_x232
m_x231:
        ds 7
m_x232:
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
        jr nz,m_x233
        ld a,#20
        jr m_x234
m_x233:
        ds 4
m_x234:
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
        jr nz,m_x235
        ld b,1
        jr m_x236
m_x235:
        ds 4
m_x236:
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
        jp z,m_x237
        ld (hl),c
        ld a,l
        nop
        rst #08
        and #F0
        ld l,a
        ld a,(pa_large)
        ld b,a
        ld c,5
m_x238:
        ld (hl),255
        inc l
        dec b
        jr nz,m_x239
        dec l
        inc b
        jr m_x240
m_x239:
        ds 4
m_x240:
        ld (hl),255
        inc l
        dec b
        inc hl
        dec hl
        rst #20
        jr nz,m_x241
        dec l
        inc b
        jr m_x242
m_x241:
        ds 4
m_x242:
        ld (hl),255
        inc l
        dec b
        jr nz,m_x243
        dec l
        inc b
        jr m_x244
m_x243:
        ds 4
m_x244:
        dec c
        inc hl
        dec hl
        push hl
        pop hl
        rst #08
        push hl
        pop hl
        jp nz,m_x238
        nop
        nop
        rst #38
        rst #20
        nop
        push hl
        pop hl
        rst #38
m_x237:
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
        jr z,m_x245
        ld a,13
        jr m_x246
m_x245:
        ds 4
m_x246:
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
m_x247:
        ld hl,(pa_aff)
        ld de,#5E40
m_x248:
        ld a,(de)
        cp (hl)
        jr nz,m_x249
        inc e
        inc l
        jr m_x250
m_x249:
        ds 4
m_x250:
        ld a,(de)
        cp (hl)
        jr nz,m_x251
        inc e
        inc l
        jr m_x252
m_x251:
        ds 4
m_x252:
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
        jr nz,m_x253
        inc e
        inc l
        jr m_x254
m_x253:
        ds 4
m_x254:
        ld a,(de)
        cp (hl)
        jr nz,m_x255
        inc e
        inc l
        jr m_x256
m_x255:
        ds 4
m_x256:
        ld a,(de)
        cp (hl)
        jr nz,m_x257
        inc e
        inc l
        jr m_x258
m_x257:
        ds 4
m_x258:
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
        jp z,m_x248
        ld a,e
        and 15
        ld c,a
        ld a,(pa_large)
        cp c
        jp nz,m_x259
        xor a
        ld (pa_et),a
        ds 5
        jp m_echange
m_x259:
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
        jr z,m_x260
        ld b,0
        jr m_x261
m_x260:
        ds 4
m_x261:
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
        jp nz,m_x247
        ds 30
        jp m_echange
m_t_reglage:
        ld a,(ed_page)
        ld c,a
        ld a,(s_banque)
        or a
        ld a,c
        jr nz,m_x262
        add a,7
        jr m_x263
m_x262:
        ds 4
m_x263:
        ld c,a
        ld a,(pa_seg)
        or a
        jp nz,m_x264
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
m_x264:
        rst #08
        cp 15
        jp nz,m_x265
        ld a,(message)
        add a,48
        nop
        rst #38
        rst #20
        nop
        jp m_t_record
m_x265:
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
        jp nc,m_x266
        ld a,48
        jr $+2
        rst #20
        nop
        jp m_t_record
m_x266:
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
        jr nz,m_x267
        ld a,#20
        jr m_x268
m_x267:
        ds 4
m_x268:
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
        jp z,m_x269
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
m_x269:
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
        jr c,m_x270
        ld a,9
        jr m_x271
m_x270:
        ds 4
m_x271:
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
        jp z,m_x332
        ld c,63
        jp p,m_x333
        neg
        ld c,64
        jr m_x334
m_x333:
        ds 7
m_x334:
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
m_x332:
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
        jp nz,m_x335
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
m_x335:
        ld c,a
        add a,a
        add a,c
        add a,2
        srl a
        srl a
        ld c,0
        or a
        jr z,m_x336
        ld c,64
        jr m_x337
m_x336:
        ds 4
m_x337:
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
        jr z,m_x338
        add a,1
        ld (hl),a
        dec l
        jr m_x339
m_x338:
        ds 7
m_x339:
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
        jp nz,m_x340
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
        nop
        push hl
        pop hl
m_x340:
        jr $+2
        rst #38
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
        jr z,m_x341
        ld a,2
        ld (style),a
        jr m_x342
m_x341:
        ds 8
m_x342:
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
        jp m_t_pret
m_actions:
        dw m_c_son,m_c_son,m_c_octave,m_c_octave,m_c_rien,m_c_regler,m_c_finir,m_c_silence,m_c_suivante,m_c_banque,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien
        dw m_e_ligne,m_e_ligne,m_e_valeur,m_e_valeur,m_c_rien,m_e_action,m_e_fermer,m_c_silence,m_e_suivante,m_e_page,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien
        dw m_n_finir,m_n_finir,m_n_curseur,m_n_curseur,m_n_effacer,m_n_finir,m_n_finir,m_n_espace,m_n_finir,m_n_chiffre,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien
        dw m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_rester,m_c_quitter,m_c_rester,m_c_rester,m_c_rester,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien,m_c_rien
m_formats: dw m_v_nombre,m_v_nombre,m_v_baisse,m_v_phase,m_v_temps,m_v_temps,m_v_mot,m_v_famille,m_v_image,m_c_rien,m_v_place,m_c_rien,m_c_rien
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
        assert $ <= #532C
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
        ld a,c
        ld b,h
        add a,a
        jp nc,m_x7
        ld a,c
        and 15
        ld l,a
        ld h,ctl/256
        ld (hl),b
        ld bc,#7FC7
        out (c),c
        jr $+2
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        call m_reglages
        jp m_x8
m_x7:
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
        rst #20
        ld e,a
        ld a,b
        and 128
        ld (porte),a
        jp z,m_x9
        ld a,e
        or a
        jp z,m_x10
        ld a,c
        ld (note),a
        ld a,b
        and 31
        ld (velo),a
        ld a,1
        nop
        rst #08
        ld (neuve),a
        nop
        push hl
        pop hl
        rst #38
        rst #20
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x10:
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        inc hl
        dec hl
        push hl
        pop hl
m_x9:
        nop
        rst #38
        rst #08
        jr $+2
        push hl
        pop hl
m_x8:
        nop
        nop
        rst #38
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
        jp z,m_x11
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
        jr c,m_x12
        xor a
        ld (lien_ok),a
        ld (hl),a
        jr m_x13
m_x12:
        ds 9
m_x13:
        rst #38
        rst #08
        inc hl
        dec hl
m_x11:
        nop
        jp m_ctl
m_rien:
        ds 1
        jp m_ctl
m_ctl:
        ld hl,veille
        dec (hl)
        ld a,(hl)
        cp 2
        ld a,#40
        jr nc,m_x14
        xor a
m_x14:
        ld (m_masque+1),a
        ld bc,#7FC7
        nop
        rst #20
        out (c),c
        ld a,(ctl+2)
        and #7F
        ld hl,son
        cp (hl)
        jp z,m_x15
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
        inc a
        nop
        rst #20
        ld (maj),a
        ld bc,#7FC7
        out (c),c
        push hl
        pop hl
m_x15:
        ld a,(maj)
        or a
        jp z,m_x16
        xor a
        ld (maj),a
        rst #08
        ld a,(s_banque)
        ld (m_bk+1),a
        ld a,(s_forme)
        add a,#38
        ld (m_fo1+1),a
        ld (m_fo2+1),a
        ld (m_fo3+1),a
        ld (m_fo4+1),a
        nop
        rst #20
        ld a,(s_type)
        rrca
        rrca
        rrca
        xor #FD
        ld (m_type),a
        ld a,(s_lfof)
        add a,#46
        ld (m_lfo+1),a
        nop
        push hl
        pop hl
        rst #08
        jr $+2
        call m_reglages
        ld a,(s_brp)
        ld d,a
        ld c,6
        nop
        push hl
        pop hl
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
        jr c,m_x17
        ld a,b
m_x17:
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
        jp z,m_x18
        ld a,1
        ld (neuve),a
        nop
        rst #20
        ld a,(e1_et)
        cp 2
        jp nz,m_x19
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
m_x19:
        ld a,(e2_et)
        cp 2
        jp nz,m_x20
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
m_x20:
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        inc hl
        dec hl
        rst #38
m_x18:
        push hl
        pop hl
        rst #20
        push hl
        pop hl
        rst #38
m_x16:
        ld a,(neuve)
        or a
        rst #08
        jp z,m_x21
        xor a
        ld (neuve),a
        ld (muet),a
        ld (mod_x),a
        inc a
        ld (etape),a
        ld a,8
        ld (premiere),a
        ld a,10
        nop
        nop
        rst #20
        ld (dcad),a
        ld a,(note)
        ld (v_note),a
        ld hl,s_transp
        add a,(hl)
        ld l,a
        ld h,#4D
        ld a,(hl)
        ld (nf),a
        add a,a
        ld d,a
        ld e,0
        nop
        rst #08
        ld (cible),de
        cp 100
        ld hl,#4000
        ld bc,#8246
        ld a,1
        jr c,m_x22
        ld hl,#4C10
        ld bc,#C05E
        ld a,0
        jr m_x23
m_x22:
        ds 10
m_x23:
        nop
        nop
        rst #20
        ld (bornes),bc
        ld (p_table),hl
        ld (demi),a
        neg
        and #30
        ld b,a
        ld a,(reson_p+1)
        and #CF
        or b
        ld (reson_p+1),a
        rst #08
        ld bc,(bornes)
        ld a,(e1_et)
        dec a
        cp 2
        sbc a,a
        ld (liee),a
        ld hl,s_gliss
        and (hl)
        ld hl,(haut)
        jr $+2
        rst #20
        jr nz,m_x24
        ld h,d
        ld l,e
        jr m_x25
m_x24:
        ds 4
m_x25:
        ld a,h
        cp c
        jr nc,m_x26
        ld h,c
        ld l,0
        jr m_x27
m_x26:
        ds 5
m_x27:
        ld a,h
        cp b
        jr c,m_x28
        ld h,b
        ld l,0
        jr m_x29
m_x28:
        ds 5
m_x29:
        inc hl
        dec hl
        rst #08
        ld (haut),hl
        ld a,(velo)
        ld b,a
        ld a,31
        sub b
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
        nop
        rst #20
        sub (hl)
        ld hl,s_vol
        add a,(hl)
        ld (att_note),a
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
        rst #08
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld b,a
        ld hl,s_abase
        add a,(hl)
        ld (n_abase),a
        ld a,b
        ld hl,s_bbase
        add a,(hl)
        ld (n_bbase),a
        ld a,(nf)
        sub 60
        rst #20
        ld d,a
        ld a,(s_csuivi)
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
        ld a,(velo)
        sub 16
        ld d,a
        ld a,(s_cvel)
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
        add a,c
        ld hl,s_coupe
        add a,(hl)
        ld (coupe_n),a
        ld a,(s_legato)
        ld hl,edite
        rst #20
        or (hl)
        ld (hl),0
        ld hl,liee
        and (hl)
        jp nz,m_x30
        ld a,(e1_et)
        or a
        ld a,(e1_att)
        jr nz,m_x31
        ld a,64
        jr m_x32
m_x31:
        ds 4
m_x32:
        ld l,a
        nop
        rst #08
        ld h,#4C
        ld h,(hl)
        ld l,0
        ld (e1_ph),hl
        ld a,1
        ld (e1_et),a
        ld (e2_et),a
        ld a,#43
        ld (m_e1+1),a
        ld a,64
        nop
        nop
        rst #20
        ld (e1_max),a
        ld a,(ctl+6)
        srl a
        ld b,a
        ld a,(s_att)
        add a,32
        sub b
        ld b,33
        cp b
        jr nc,m_x33
        ld a,b
m_x33:
        ld (e1_vit),a
        jr $+2
        rst #08
        ld a,(s_att2)
        ld (e2_vit),a
        ld a,(e2)
        sub 63
        ld (e2_ecart),a
        ld a,63
        ld (e2_cible),a
        ld hl,0
        inc hl
        dec hl
        rst #20
        ld (e2_ph),hl
        ld (br_ph),hl
        ld (f_ph),hl
        ld a,(s_lforet)
        or a
        jr z,m_x34
        ld (l_ph),hl
        jr m_x35
m_x34:
        ds 7
m_x35:
        nop
        rst #08
        ld a,(s_derive)
        or a
        jr nz,m_x36
        ld (derive),hl
        jr m_x37
m_x36:
        ds 7
m_x37:
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        ex (sp),hl
        ex (sp),hl
m_x30:
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        jr $+2
m_x21:
        ld a,(porte)
        or a
        jp nz,m_x38
        ld a,(e1_et)
        dec a
        cp 2
        jp nc,m_x39
        ld a,3
        ld (e1_et),a
        ld a,#44
        nop
        nop
        rst #20
        ld (m_e1+1),a
        ld a,(e1_att)
        add a,a
        add a,a
        ld h,a
        ld l,0
        ld (e1_ph),hl
        ld a,64
        ld (e1_max),a
        ld a,(ctl+7)
        srl a
        ld b,a
        rst #08
        ld a,(s_rel)
        add a,32
        sub b
        ld b,33
        cp b
        jr nc,m_x40
        ld a,b
m_x40:
        ld (e1_vit),a
        ld a,(e2)
        ld (e2_ecart),a
        xor a
        ld (e2_cible),a
        ld l,a
        rst #20
        ld h,a
        ld (e2_ph),hl
        ld a,2
        ld (e2_et),a
        ld a,(s_rel2)
        ld (e2_vit),a
        inc hl
        dec hl
        push hl
        pop hl
        rst #08
        nop
        nop
        rst #38
m_x39:
        jr $+2
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        inc hl
        dec hl
        push hl
        pop hl
m_x38:
        ld a,(e1_et)
        or a
        jp nz,m_x41
        ld a,(muet)
        or a
        push hl
        pop hl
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
        push hl
        pop hl
m_x41:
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
        jr nz,m_x274
        add a,7
        jr m_x275
m_x274:
        ds 4
m_x275:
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
        jr nz,m_x276
        ld a,b
m_x276:
        ld c,a
        ld a,b
        cp c
        jr nc,m_x277
        ld c,1
        jr m_x278
m_x277:
        ds 4
m_x278:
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
        jr nz,m_x279
        ld d,5
        jr m_x280
m_x279:
        ds 4
m_x280:
        ld a,c
        sub 16
        cp d
        jp c,m_x281
        jr $+2
        jr $+2
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_x281:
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
        jr nz,m_x282
        ld d,5
        jr m_x283
m_x282:
        ds 4
m_x283:
        ld a,(ed_page)
        inc a
        cp d
        jr c,m_x284
        xor a
m_x284:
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
        jp nz,m_x285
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
m_x285:
        cp 12
        jp z,m_x286
        nop
        nop
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
m_x286:
        nop
        nop
        rst #08
        ld a,(ix+11)
        or a
        jp nz,m_x287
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
m_x287:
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
        jr c,m_x288
        add a,a
        add a,a
        jr m_x289
m_x288:
        ds 4
m_x289:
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
        jr nc,m_x290
        ld a,b
m_x290:
        ld b,(ix+9)
        nop
        nop
        rst #08
        cp b
        jr c,m_x291
        ld a,b
m_x291:
        sub 128
        ld (de),a
        ld a,(ix+10)
        cp 1
        ld a,(ix+11)
        jr z,m_x292
        xor a
m_x292:
        or a
        jp z,m_x293
        dec a
        ld hl,s_plfo
        rst #20
        jr z,m_x294
        ld hl,s_cenv
        jr m_x295
m_x294:
        ds 5
m_x295:
        ld b,0
        ld a,(hl)
        inc hl
        or a
        jp p,m_x296
        neg
        jr m_x297
m_x296:
        ds 5
m_x297:
        add a,b
        ld b,a
        ld a,(hl)
        inc hl
        or a
        nop
        rst #08
        jp p,m_x298
        neg
        jr m_x299
m_x298:
        ds 5
m_x299:
        add a,b
        ld b,a
        ld a,(hl)
        inc hl
        or a
        jp p,m_x300
        neg
        jr m_x301
m_x300:
        ds 5
m_x301:
        add a,b
        ld b,a
        cp 64
        inc hl
        dec hl
        rst #20
        jr c,m_x302
        ld a,(avant)
        ld (de),a
        jr m_x303
m_x302:
        ds 8
m_x303:
        nop
        rst #38
        rst #08
        nop
        push hl
        pop hl
        rst #38
m_x293:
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
        jr nz,m_x304
        ld a,(ix+9)
        sub c
        jr m_x305
m_x304:
        ld a,c
        sub (ix+8)
        ds 2
m_x305:
        ld b,a
        ld a,c
        or a
        nop
        rst #08
        jr nz,m_x306
        ld b,#FE
        jr m_x307
m_x306:
        ds 4
m_x307:
        ld a,(pas)
        add a,a
        add a,b
        jp p,m_x308
        xor a
        ld b,(ix+11)
        bit 7,b
        jp z,m_x309
        ld (de),a
        nop
        nop
        rst #20
        nop
        jp m_v_fait
m_x309:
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
m_x308:
        ld c,a
        ld a,(ix+9)
        sub (ix+8)
        ld b,a
        ld a,c
        nop
        nop
        rst #20
        cp b
        jr c,m_x310
        ld a,b
m_x310:
        ld c,a
        ld a,(ix+10)
        cp 4
        jr nz,m_x311
        ld a,(ix+9)
        sub c
        jr m_x312
m_x311:
        ld a,(ix+8)
        add a,c
        ds 2
m_x312:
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
        jp p,m_x313
        ld a,11-1
        jr m_x314
m_x313:
        ds 5
m_x314:
        cp 11
        jr c,m_x315
        xor a
m_x315:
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
        jp z,m_x316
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
m_x316:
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
        jp nz,m_x317
        ld a,b
        sub (hl)
        ld hl,s_transp
        add a,(hl)
        add a,128
        ld b,128-24
        cp b
        jr nc,m_x318
        ld a,b
m_x318:
        nop
        rst #20
        ld b,128+24
        cp b
        jr c,m_x319
        ld a,b
m_x319:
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
m_x317:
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
        jp p,m_x320
        xor a
        jr m_x321
m_x320:
        ds 4
m_x321:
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
        jr c,m_x322
        ld a,b
m_x322:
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
        ld a,(sel)
        inc a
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
        jr $+2
        rst #20
        ld a,(sel)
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
        jp z,m_x323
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
m_x323:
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
        ds 1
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
        ld c,h
        ld a,(bc)
        ld (ix+0),a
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
        ld (ix+1),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+2),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+3),a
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
        ld (ix+4),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+5),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+6),a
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
        ld a,(bc)
        ld (ix+10),a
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
        ld (ix+11),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+12),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+13),a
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
        ld (ix+14),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+15),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+16),a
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
        ld a,(bc)
        ld (ix+20),a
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
        ld (ix+21),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+22),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+23),a
        add hl,de
        ld c,h
        ds 1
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
        ld a,(bc)
        ld (ix+30),a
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
        ld (ix+33),a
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
        ld (ix+34),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+35),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+36),a
        add hl,de
        ld c,h
        ld a,(bc)
        ds 3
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
        ld a,(bc)
        ld (ix+40),a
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
        ld (ix+41),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+42),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+43),a
        add hl,de
        ld c,h
        ds 1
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
        ld (ix+47),a
        add hl,de
        ds 30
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
        add hl,bc
        inc bc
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
        ld l,(hl)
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
        set 3,h
        ld (hl),a
        pop hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld sp,#C000
        ds 18
        jp m_echange
m_j_s0:
        ex af,af'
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
        ex af,af'
        ld de,#AE90
        ld bc,#C42E
        ld sp,#ADA0
        ld ix,#A601
        jp m_trace
m_j_s1:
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
        ld de,#AE9C
        ld bc,#C43A
        ld sp,#ADB8
        ld ix,#A601
        jp m_trace
m_j_s2:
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
        ld de,#AEA8
        ld bc,#C446
        ld sp,#ADD0
        ld ix,#A601
        jp m_trace
m_j_s3:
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
        ld de,#AEB4
        ld bc,#C452
        ld sp,#ADE8
        ld ix,#A601
        jp m_trace
m_j_f0:
        ds 1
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
        ld hl,dcad
        ld a,(m_fl2+1)
        sub #40
        sub (hl)
        jr nc,m_x345
        xor a
m_x345:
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
        and 15
        cp 15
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
        jr nz,m_x346
        xor a
        ld e,a
        jr m_x347
m_x346:
        ds 4
m_x347:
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
        jp nz,m_x348
        ld hl,tache
        ds 1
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
        jp z,m_x349
        ds 14
        jp m_echange
m_x349:
        ds 16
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
m_x348:
        ds 3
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
        ld (aff_f),de
        ld bc,#C29D
        ld sp,#AD60
        ld ix,#A602
        ds 22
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
        ds 13
        jp m_trace
m_j_f1:
        ds 1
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
        ld de,(aff_f)
        ld a,e
        add a,24
        ld e,a
        ld bc,#C2A9
        ld sp,#AD78
        ld ix,#A602
        ds 19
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
        ds 13
        jp m_trace
m_j_a0:
        ds 1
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
        ld a,(m_fa1+1)
        ld d,a
        ld a,(m_bk+1)
        ld e,a
        ld hl,(aff_a)
        or a
        sbc hl,de
        jp nz,m_x350
        ld hl,tache
        inc (hl)
        inc (hl)
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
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
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        jp z,m_x351
        ds 28
        ex af,af'
        exx
m_h73:
        ld l,(hl)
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
m_x351:
        ds 28
        ex af,af'
        exx
m_h74:
        ld l,(hl)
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
m_x350:
        ld (aff_a),de
        ld b,#7F
        ld c,e
        out (c),c
        ld e,0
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
        ld bc,#C10D
        ld sp,#AD00
        ld ix,#A40B
        ds 28
        ex af,af'
        exx
m_h75:
        ld l,(hl)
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
        ds 13
        jp m_trace
m_j_a1:
        ex af,af'
        exx
m_h76:
        ld l,(hl)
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
        ld de,(aff_a)
        ld b,#7F
        ld c,e
        out (c),c
        ld e,132
        ld bc,#C119
        ld sp,#AD18
        ld ix,#A40B
        ds 13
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
m_h77:
        ld l,(hl)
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
        ds 13
        jp m_trace
m_j_b0:
        ds 1
        exx
m_h78:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(m_fb1+1)
        ld d,a
        ld a,(m_bk+1)
        ld e,a
        ld hl,(aff_b)
        or a
        sbc hl,de
        jp nz,m_x352
        ld hl,tache
        inc (hl)
        inc (hl)
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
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
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        jp z,m_x353
        ds 28
        ex af,af'
        exx
m_h79:
        ld l,(hl)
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
m_x353:
        ds 28
        ex af,af'
        exx
m_h80:
        ld l,(hl)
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
m_x352:
        ld (aff_b),de
        ld b,#7F
        ld c,e
        out (c),c
        ld e,0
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
        ld bc,#C127
        ld sp,#AD30
        ld ix,#A40B
        ds 28
        ex af,af'
        exx
m_h81:
        ld l,(hl)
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
        ds 13
        jp m_trace
m_j_b1:
        ex af,af'
        exx
m_h82:
        ld l,(hl)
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
        ld de,(aff_b)
        ld b,#7F
        ld c,e
        out (c),c
        ld e,132
        ld bc,#C133
        ld sp,#AD48
        ld ix,#A40B
        ds 13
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
m_h83:
        ld l,(hl)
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
        ds 13
        jp m_trace
m_fin_courbes:
        assert $ <= #BF00
