; ============================================================================
; Fichier généré par tools/gen_moteur.py - ne pas modifier à la main.
; Le moteur sonore joué en direct : voir ce programme et docs/moteur.md.
;
;   jp moteur       interruptions coupées, tables prêtes, puce muette
; ============================================================================
; --- durée des morceaux facultatifs, en paires de tranches (128 µs) ---
q_0      equ 2
q_1      equ 1
q_2      equ 1
q_3      equ 0
q_4      equ 1
q_recu   equ 15
q_rate   equ 14
q_7      equ 3
q_8      equ 11
q_9      equ 3
q_10     equ 5
q_11     equ 2
q_12     equ 1
q_13     equ 2
q_14     equ 0
q_15     equ 0
q_16     equ 1
q_17     equ 1
q_18     equ 1
q_19     equ 1
q_20     equ 5
q_21     equ 1
q_22     equ 1
q_depart equ 1
q_24     equ 0
q_25     equ 0
q_26     equ 2
q_27     equ 8
q_28     equ 2
q_29     equ 1
q_30     equ 1
q_31     equ 3
q_32     equ 2
q_33     equ 2
q_34     equ 4
q_35     equ 2
q_36     equ 3
q_37     equ 0
q_38     equ 2
q_39     equ 2
q_40     equ 2
q_41     equ 3
q_42     equ 2
q_43     equ 0
q_44     equ 1
q_45     equ 2
q_46     equ 1
q_47     equ 0
q_48     equ 1
q_49     equ 0
q_50     equ 2
q_51     equ 2
q_52     equ 1
q_53     equ 1
q_54     equ 1
q_55     equ 2
q_56     equ 1
q_57     equ 1
q_58     equ 1
q_d_temps equ 6
q_d_voix equ 4
q_61     equ 5
q_62     equ 5
q_63     equ 3
q_64     equ 2
q_65     equ 1
q_j_clavier equ 5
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
m_vie:
        ld a,(veille)
        cp 11
        jr c,m_x41
        sub 8
        jr m_x42
m_x41:
        ds 4
m_x42:
        ld (veille),a
        ld a,(logt)
        ld c,a
        ld a,(e1_vit)
        add a,c
        ld l,a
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
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(e1_ph)
        add hl,de
        jp nc,m_x43
        ld a,(e1_et)
        dec a
        jp nz,m_x44
        ld a,2
        ld (e1_et),a
        ld a,#44
        ld (m_e1+1),a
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
        ld hl,(s_dec)
        ld a,l
        ld (e1_vit),a
        ld a,h
        ld (e1_max),a
        ld hl,0
        ex af,af'
        exx
        ld a,e
        add a,q_14
        ld e,a
        exx
        ex af,af'
        jp m_x45
m_x44:
        ld hl,#FFFF
        ld a,(e1_max)
        cp 63
        ds 3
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
        jr c,m_x46
        xor a
        ld (e1_et),a
        jr m_x47
m_x46:
        ds 7
m_x47:
        ex af,af'
        exx
        ld a,e
        add a,q_15
        ld e,a
        exx
        ex af,af'
        ds 11
m_x45:
        ex af,af'
        exx
        ld a,e
        add a,q_16
        ld e,a
        exx
        ex af,af'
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
        ds 18
m_x43:
        ld (e1_ph),hl
        ld l,h
m_e1:
        ld h,#43
        ld b,(hl)
        ld a,(e1_max)
        cp b
        jr c,m_x48
        ld a,b
m_x48:
        ds 2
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
        jp nc,m_x49
        ld a,(e2_et)
        dec a
        ld hl,#FFFF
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
        jp nz,m_x50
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
        ex af,af'
        ex af,af'
        exx
        ld a,e
        add a,q_17
        ld e,a
        exx
        ex af,af'
        ds 30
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
        ex af,af'
        exx
        ld a,e
        add a,q_18
        ld e,a
        exx
        ex af,af'
        ds 27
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
        ds 28
m_x49:
        ld (e2_ph),hl
        ld l,h
        ld h,#45
        ld d,(hl)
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
        ld a,(s_lfov)
        add a,c
        ld l,a
        ld h,#41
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
        ld (tmp),a
        ld a,(s_fondu)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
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
        ld d,(hl)
        ld hl,(f_ph)
        add hl,de
        jr nc,m_x51
        ld hl,#FFFF
        jr m_x52
m_x51:
        ds 5
m_x52:
        ld (f_ph),hl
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
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        sra a
        ld (lfo),a
        ld hl,(cible)
        ld de,(haut)
        or a
        sbc hl,de
        jp z,m_x53
        ld (ecart),hl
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
        ld a,(s_gliss)
        add a,c
        ld l,a
        ld h,#41
        ld e,(hl)
        inc h
        ld d,(hl)
        ld hl,(ecart)
        bit 7,h
        jr nz,m_x54
        or a
        sbc hl,de
        ld a,h
        cpl
        jr m_x55
m_x54:
        add hl,de
        ld a,h
        ds 5
m_x55:
        add a,a
        ds 6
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
        jr c,m_x56
        ld hl,0
        jr m_x57
m_x56:
        ds 5
m_x57:
        ex de,hl
        ld hl,(cible)
        or a
        sbc hl,de
        ld (haut),hl
        ex af,af'
        exx
        ld a,e
        add a,q_19
        ld e,a
        exx
        ex af,af'
m_x53:
        ld a,(lfo)
        ld d,a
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
        sub 128
        ld e,a
        add a,a
        sbc a,a
        ld d,a
        add hl,de
        add hl,de
        ds 2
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
        ld de,(p_table)
        add hl,de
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
        ld a,(etape)
        cp 2
        jr nz,m_x58
        ld hl,(entree)
        jr m_x59
m_x58:
        ds 7
m_x59:
        ld (entree),hl
        ld a,(premiere)
        or l
        ld l,a
        ld a,(hl)
        inc l
        ld (m_fe+1),a
        and #FC
        ld (m_bx+2),a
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
        ld (per),a
        ld a,(hl)
        inc l
        ld (per+1),a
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
m_lent:
        add a,0
        ld (logt),a
        ld a,(s_boct)
        rra
        jr nc,m_x60
        sla e
        rl d
        sla c
        rl b
        jr m_x61
m_x60:
        ds 10
m_x61:
        ld (m_sb+1),de
        ld (tmp_h),bc
        ds 2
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
        ld (derive),hl
        ld a,h
        ld (tmp),a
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
        ld hl,s_phase
        add a,(hl)
        ld h,a
        ld a,(derive)
        ld l,a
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
        ld h,#40
        ld b,(hl)
        ld a,d
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld c,a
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
        ld a,(mol)
        ld d,a
        ld a,(s_cmol)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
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
        jp po,m_x62
        add a,a
        sbc a,a
        and #7F
        jr m_x63
m_x62:
        ds 7
m_x63:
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
        jp po,m_x64
        add a,a
        sbc a,a
        and #7F
        jr m_x65
m_x64:
        ds 7
m_x65:
        jp p,m_x66
        xor a
        jr m_x67
m_x66:
        ds 4
m_x67:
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
        ld a,(s_penv)
        ld e,a
        ld a,d
        add a,e
        ld l,a
        ld h,#40
        ld b,(hl)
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
        ld a,b
        sub (hl)
        add a,c
        ld c,a
        ld a,(mol)
        ld d,a
        ds 3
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
        jp po,m_x68
        add a,a
        sbc a,a
        and #7F
        jr m_x69
m_x68:
        ds 7
m_x69:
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
        jp p,m_x70
        xor a
        jr m_x71
m_x70:
        ds 4
m_x71:
        ld b,a
        ld a,(s_amax)
        cp b
        jr c,m_x72
        ld a,b
m_x72:
        srl a
        ld hl,s_apage
        add a,(hl)
        ld (m_fa1+1),a
        ld (m_fa2+1),a
        ld (m_fa3+1),a
        ld (m_fa4+1),a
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
        ld a,(s_bsuit)
        or a
        jr nz,m_x73
        ld c,a
m_x73:
        ld a,(n_bbase)
        add a,c
        jp po,m_x74
        add a,a
        sbc a,a
        and #7F
        jr m_x75
m_x74:
        ds 7
m_x75:
        jp p,m_x76
        xor a
        jr m_x77
m_x76:
        ds 4
m_x77:
        ld b,a
        ld a,(s_bmax)
        cp b
        jr c,m_x78
        ld a,b
m_x78:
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
        srl a
        ld hl,s_bpage
        add a,(hl)
        ld (m_fb1+1),a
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
        inc h
        ld d,(hl)
        ld hl,(br_ph)
        add hl,de
        jr nc,m_x79
        ld hl,#FFFF
        jr m_x80
m_x79:
        ds 5
m_x80:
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
        ld a,(e1_et)
        or a
        jr nz,m_x81
        ld b,64
        jr m_x82
m_x81:
        ds 4
m_x82:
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
        ds 1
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
        cp b
        jr c,m_x83
        ld a,b
m_x83:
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
        add a,a
        add a,a
        add a,a
        add a,b
        add a,#20
        ld (m_so+1),a
        ld a,(s_sub)
        sub e
        jr nc,m_x84
        xor a
m_x84:
        ld c,a
        ld a,ixl
        add a,e
        ld b,a
        ld a,(s_bruit)
        sub b
        jr nc,m_x85
        xor a
m_x85:
        ld b,a
        ld hl,(per)
        ds 1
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
        ld a,(s_suboct)
        rra
        jr c,m_x86
        srl h
        rr l
        jr m_x87
m_x86:
        ds 6
m_x87:
        ld de,(e_ay)
        ld (e_ay),hl
        or a
        sbc hl,de
        ld a,h
        or l
        ld d,a
        ld hl,(e_ay+2)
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
        ld (e_ay+2),bc
        or a
        sbc hl,bc
        ld a,h
        or l
m_puce:
        or d
        jp z,m_x88
        ds 21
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
        ds 10
        call m_salve
        ex af,af'
        exx
        ld a,e
        add a,q_20
        ld e,a
        exx
        ex af,af'
        ds 26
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
        ds 17
m_x88:
        ld a,(noel)
        or a
        jp z,m_x89
        ld a,(m_fe+1)
        ld (chemin),a
        ld l,a
        ld h,0
        and #FC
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
        rrca
        ld e,a
        ld d,h
        add hl,de
        ld de,(marge)
        add hl,de
        bit 7,h
        jp z,m_x90
        ld a,(etape)
        dec a
        jp z,m_x91
        ld a,1
        ld (chemin),a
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
        ds 8
        jp m_ecran
m_x91:
        ex af,af'
        exx
        ld a,e
        add a,q_21
        ld e,a
        exx
        ex af,af'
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
        ds 20
m_x90:
        ex af,af'
        exx
        ld a,e
        add a,q_22
        ld e,a
        exx
        ex af,af'
        ds 10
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
        ds 25
m_x89:
        ld a,(m_fin)
        ld c,a
        and #80
        rrca
        xor #FB
        ld (m_moitie+1),a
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
        xor #80
        ld (m_dep1+1),a
        ld (m_dep2+1),a
        ld a,(lien_ok)
        ld b,a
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
        ld a,(rate)
        cpl
        and b
        ld a,#01
        jr z,m_x92
        ld a,#F2
        jr m_x93
m_x92:
        ds 4
m_x93:
        ld (m_al1),a
        ld c,a
        xor a
        ld (rate),a
        ld hl,m_flt
        ld a,(etape)
        dec a
        ds 6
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
        jr nz,m_x94
        ld hl,m_depart
        ld c,#01
        jr m_x95
m_x94:
        ds 7
m_x95:
        ld (m_suite+1),hl
        ld a,c
        ld (m_al2),a
        ds 18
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
m_mil:
        ld sp,#C000
        ld ix,(m_sx)
        ld iy,(m_sy)
m_reprise:
        ld bc,#7FC5
        out (c),c
        ld a,(m_err)
        ex af,af'
        ds 13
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
        jr nz,m_x96
        ld a,1
        ld (muet),a
        jr m_x97
m_x96:
        ds 8
m_x97:
        ld a,(etape)
        or a
        jp nz,m_x98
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
        ex af,af'
        exx
        ld a,e
        add a,q_24
        ld e,a
        exx
        ex af,af'
        jp m_x99
m_x98:
        dec a
        jp nz,m_x100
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
        ex af,af'
        exx
        ld a,e
        add a,q_depart
        ld e,a
        exx
        ex af,af'
        ld a,#7E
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
        ld (m_h45),a
        ld (m_h46),a
        ld (m_h47),a
        ds 2
        rst #08
        ld (m_h48),a
        ld (m_h49),a
        ld (m_h50),a
        ld (m_h51),a
        ld (m_h52),a
        ld (m_h53),a
        ld (m_h54),a
        ld (m_h55),a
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
        ld (m_h56),a
        ld (m_h57),a
        ld (m_h58),a
        ld (m_h59),a
        ld (m_h60),a
        ld (m_h61),a
        ld (m_h62),a
        ld (m_h63),a
        ds 2
        rst #08
        ld (m_h64),a
        ld (m_h65),a
        ld (m_h66),a
        ld (m_h67),a
        ld (m_h68),a
        ld (m_h69),a
        ld (m_h70),a
        ld (m_h72),a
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
        ld (m_h73),a
        ld (m_h74),a
        ld (m_h75),a
        ld (m_h76),a
        ld (m_h77),a
        ld (m_h78),a
        ld (m_h79),a
        ld (m_h80),a
        ds 2
        rst #08
        ld (m_h81),a
        ld (m_h82),a
        ld (m_h83),a
        ld (m_h84),a
        ld (m_h85),a
        ld (m_h86),a
        ld (m_h87),a
        ld (m_h88),a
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
        ld (m_h89),a
        ld (m_h90),a
        ld (m_h91),a
        ld (m_h92),a
        ld (m_h93),a
        ld (m_h94),a
        ld (m_h95),a
        ld (m_h96),a
        ds 2
        rst #08
        ld (m_h97),a
        ld (m_h98),a
        ld (m_h99),a
        ld (m_h100),a
        ld (m_h101),a
        ld (m_h102),a
        ld (m_h103),a
        ld (m_h104),a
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
        ld (m_h105),a
        ld (m_h106),a
        ld (m_h107),a
        ld (m_h108),a
        ld (m_h109),a
        ld (m_h110),a
        ld (m_h111),a
        ld (m_h112),a
        ds 2
        rst #08
        ld (m_h113),a
        ld (m_h114),a
        ld (m_h115),a
        ld (m_h116),a
        ld (m_h117),a
        ld (m_h118),a
        ld (m_h119),a
        ld (m_h120),a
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
        ld (m_h121),a
        ex af,af'
        exx
        ld a,e
        add a,q_25
        ld e,a
        exx
        ex af,af'
        jp m_x101
m_x100:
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
        jr c,m_x102
m_r3:
        sub 0
        jr m_x103
m_x102:
        ds 4
m_x103:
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
        ld (m_h45),a
        ld (m_h46),a
        ld (m_h47),a
        ds 2
        rst #08
        ld (m_h48),a
        ld (m_h49),a
        ld (m_h50),a
        ld (m_h51),a
        ld (m_h52),a
        ld (m_h53),a
        ld (m_h54),a
        ld (m_h55),a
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
        ld (m_h56),a
        ld (m_h57),a
        ld (m_h58),a
        ld (m_h59),a
        ld (m_h60),a
        ld (m_h61),a
        ld (m_h62),a
        ld (m_h63),a
        ds 2
        rst #08
        ld (m_h64),a
        ld (m_h65),a
        ld (m_h66),a
        ld (m_h67),a
        ld (m_h68),a
        ld (m_h69),a
        ld (m_h70),a
        ld (m_h71),a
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
        ld (m_h72),a
        ld (m_h73),a
        ld (m_h74),a
        ld (m_h75),a
        ld (m_h76),a
        ld (m_h77),a
        ld (m_h78),a
        ld (m_h79),a
        ds 2
        rst #08
        ld (m_h80),a
        ld (m_h81),a
        ld (m_h82),a
        ld (m_h83),a
        ld (m_h84),a
        ld (m_h85),a
        ld (m_h86),a
        ld (m_h87),a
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
        ld (m_h88),a
        ld (m_h89),a
        ld (m_h90),a
        ld (m_h91),a
        ld (m_h92),a
        ld (m_h93),a
        ld (m_h94),a
        ld (m_h95),a
        ds 2
        rst #08
        ld (m_h96),a
        ld (m_h97),a
        ld (m_h98),a
        ld (m_h99),a
        ld (m_h100),a
        ld (m_h101),a
        ld (m_h102),a
        ld (m_h103),a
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
        ld (m_h104),a
        ld (m_h105),a
        ld (m_h106),a
        ld (m_h107),a
        ld (m_h108),a
        ld (m_h109),a
        ld (m_h110),a
        ld (m_h111),a
        ds 2
        rst #08
        ld (m_h112),a
        ld (m_h113),a
        ld (m_h114),a
        ld (m_h115),a
        ld (m_h116),a
        ld (m_h117),a
        ld (m_h118),a
        ld (m_h119),a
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
        ld (m_h120),a
        ld (m_h121),a
        ex af,af'
        exx
        ld a,e
        add a,q_26
        ld e,a
        exx
        ex af,af'
        ds 18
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
        ds 15
m_x101:
        ex af,af'
        exx
        ld a,e
        add a,q_27
        ld e,a
        exx
        ex af,af'
m_x99:
        ds 11
        rst #08
        ds 5
        jp m_ecran
m_alarme1:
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
        ld (m_h71),a
        ld (m_h73),a
        ds 26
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
m_porte:
        ld a,(etape)
        or a
        jp z,m_x104
        ds 17
        jp m_echange
m_x104:
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        jp z,m_x105
        jp m_echange
m_x105:
        ld hl,rang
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
        and (hl)
        jp nz,m_x106
        ld a,(ligne)
        ld ixl,a
        ld e,a
        ds 20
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
        ds 23
        call m_touches
        ld iyh,a
        inc ixl
        ld e,ixl
        call m_touches
        ld iyl,a
        inc ixl
        ld e,ixl
        call m_touches
        ld d,a
        ld a,(ligne)
        ld l,a
        ld h,#B3
        add a,3
        cp #49
        jr c,m_x107
        ld a,#40
        jr m_x108
m_x107:
        ds 4
m_x108:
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
        ld (ligne),a
        ld a,iyh
        xor (hl)
        ld b,a
        inc l
        ld a,iyl
        xor (hl)
        or b
        ld b,a
        inc l
        ld a,d
        xor (hl)
        or b
        jp z,m_x109
        dec l
        dec l
        ld a,iyh
        xor (hl)
        ds 8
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
        jr nz,m_x110
        inc l
        ld a,iyl
        xor (hl)
        jr m_x111
m_x110:
        ds 7
m_x111:
        jr nz,m_x112
        inc l
        ld a,d
        xor (hl)
        jr m_x113
m_x112:
        ds 6
m_x113:
        ld b,a
        neg
        and b
        ld b,a
        ld a,(hl)
        xor b
        ld (hl),a
        and b
        ld c,a
        ld e,0
        ld a,b
        and #AA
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
        jr z,m_x114
        inc e
m_x114:
        ld a,b
        and #CC
        jr z,m_x115
        set 1,e
        jr m_x116
m_x115:
        ds 4
m_x116:
        ld a,b
        and #F0
        jr z,m_x117
        set 2,e
        jr m_x118
m_x117:
        ds 4
m_x118:
        ld a,l
        add a,a
        add a,a
        add a,a
        add a,e
        or #80
        ld l,a
        ld a,(hl)
        ld b,a
        or a
        jp z,m_x119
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
        ld a,b
        rla
        jp c,m_x120
        ld a,c
        or a
        ld hl,touche
        jp nz,m_x121
        ld (hl),b
        ld a,(octave)
        add a,b
        ld (note),a
        ld a,25
        ld (velo),a
        ld a,128
        ld (porte),a
        ld a,1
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
        ld (neuve),a
        jp m_x122
m_x121:
        ld a,b
        cp (hl)
        jr nz,m_x123
        xor a
        ld (hl),a
        ld (porte),a
        jr m_x124
m_x123:
        ds 9
m_x124:
        ds 10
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
m_x122:
        jp m_x125
m_x120:
        ld a,c
        or a
        jp nz,m_x126
        ld a,b
        cp #85
        jp z,m_quitter
        cp #84
        jr nz,m_x127
        xor a
        ld (porte),a
        ld (touche),a
        jr m_x128
m_x127:
        ds 11
m_x128:
        ld a,b
        cp #82
        jp nc,m_x129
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
        add a,a
        dec a
        ld hl,ctl+2
        add a,(hl)
        and 15
        ld (hl),a
        ds 27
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
        ds 38
m_x129:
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
        ld a,b
        cp #82
        ld a,(octave)
        ld e,a
        jr nz,m_x130
        sub 12
        ld e,a
        jr m_x131
m_x130:
        ds 5
m_x131:
        ld a,b
        cp #83
        ld a,e
        jr nz,m_x132
        add a,12
        jr m_x133
m_x132:
        ds 4
m_x133:
        ld e,a
        add a,24
        cp 49
        ds 7
        ex af,af'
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
        ex af,af'
        jr nc,m_x134
        ld a,e
        ld (octave),a
        jr m_x135
m_x134:
        ds 7
m_x135:
m_x126:
        ds 28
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
m_x125:
        ds 28
m_x119:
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
        ds 24
m_x109:
        ds 14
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
        ds 11
m_x106:
        ld a,(rang)
        cpl
        and 1
        ld hl,muet
        or (hl)
        jp nz,m_x136
        ld a,(mod_x)
        ld c,a
        inc a
        cp 24
        jr c,m_x137
        xor a
m_x137:
        ds 1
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
        ld (mod_x),a
        ld a,c
        add a,a
        add a,c
        add a,a
        ld l,a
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
        pop hl
        xor a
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
        ds 1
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
        ld h,(hl)
        ld l,a
        add hl,bc
        push hl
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
        ld h,(hl)
        ld l,a
        add hl,bc
        push hl
        ld (hl),#0F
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
        ds 1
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
        add hl,bc
        push hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld sp,#C000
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
        ds 26
m_x136:
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        ex af,af'
        exx
m_h84:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        cpl
        and e
        jp z,m_x138
        ds 31
        jp m_echange
m_x138:
        ld de,m_j_suite
        ld a,(lien_ok)
        ld hl,aff_lien
        cp (hl)
        jr z,m_x139
        ld de,m_j_lien
        jr m_x140
m_x139:
        ds 5
m_x140:
        ld a,(son)
        ld hl,aff_son
        sub (hl)
        inc hl
        or (hl)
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
        jr z,m_x141
        ld de,m_j_liste
        jr m_x142
m_x141:
        ds 5
m_x142:
        ld a,(porte)
        or a
        ld a,(v_note)
        jr nz,m_x143
        xor a
m_x143:
        ld hl,aff_note
        cp (hl)
        jr z,m_x144
        ld de,m_j_note
        jr m_x145
m_x144:
        ds 5
m_x145:
        ex de,hl
        jp (hl)
m_j_suite:
        ds 4
        exx
m_h85:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld hl,(tache)
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,l
        cp taches_fin&255
        jr nz,m_x146
        ld hl,taches
        jr m_x147
m_x146:
        ds 5
m_x147:
        ld (tache),hl
        ex de,hl
        jp (hl)
m_j_note:
        ex de,hl
        ld b,a
        ds 2
        exx
m_h111:
        ld l,(hl)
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
        or a
        jr nz,m_x157
        ld a,b
        ld (hl),a
        jr m_x158
m_x157:
        ld (hl),0
        ds 2
m_x158:
        cp 36
        jr nc,m_x159
        add a,12
        jr m_x160
m_x159:
        ds 4
m_x160:
        cp 36
        jr nc,m_x161
        add a,12
        jr m_x162
m_x161:
        ds 4
m_x162:
        cp 36
        jr nc,m_x163
        add a,12
        jr m_x164
m_x163:
        ds 4
m_x164:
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
        cp 97
        jr c,m_x165
        sub 12
        jr m_x166
m_x165:
        ds 4
m_x166:
        cp 97
        jr c,m_x167
        sub 12
        jr m_x168
m_x167:
        ds 4
m_x168:
        cp 97
        jr c,m_x169
        sub 12
        jr m_x170
m_x169:
        ds 4
m_x170:
        sub 36
        add a,a
        add a,a
        ld l,a
        ld h,#B2
        ld e,(hl)
        inc l
        ds 1
        ex af,af'
        exx
m_h112:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld d,(hl)
        inc l
        ld b,(hl)
        inc l
        ld c,(hl)
        ex de,hl
        ld ixl,2
m_x171:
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
        xor c
        ld (hl),a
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
        xor c
        ld (hl),a
        dec l
        ld a,h
        add a,8
        ld h,a
        ld a,(hl)
        ex af,af'
        exx
m_h113:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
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
        ld de,#C050
        add hl,de
        dec ixl
        ds 6
        ex af,af'
        exx
m_h114:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ds 9
        jp nz,m_x171
        ds 24
        jp m_echange
m_j_liste:
        ds 4
        exx
m_h115:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(liste_n)
        or a
        jr nz,m_x172
        ld a,(son)
        ld (liste_vers),a
        jr m_x173
m_x172:
        ds 10
m_x173:
        ld a,(liste_n)
        ld c,a
        inc a
        and 7
        ld (liste_n),a
        ld a,(aff_son)
        ld ix,#B1B0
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
        bit 2,c
        jr z,m_x174
        ld a,(liste_vers)
        ld ix,#AFAF
        jr m_x175
m_x174:
        ds 10
m_x175:
        add a,a
        ld l,a
        ld h,#B3
        ld e,(hl)
        inc l
        ld d,(hl)
        ld a,c
        and 3
        rlca
        rlca
        rlca
        rlca
        add a,d
        ld h,a
        ld l,e
        ld a,c
        cp 7
        ds 1
        ex af,af'
        exx
m_h116:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        jr nz,m_x176
        ld a,(liste_vers)
        ld (aff_son),a
        jr m_x177
m_x176:
        ds 10
m_x177:
        ld iyl,2
m_x178:
        ld d,ixh
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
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
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld d,ixl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ex af,af'
        exx
m_h117:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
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
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ex af,af'
        exx
m_h118:
        ld l,(hl)
        inc h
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
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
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
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ld e,(hl)
        ld a,(de)
        ld (hl),a
        inc hl
        ds 1
        ex af,af'
        exx
m_h119:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld bc,#07E6
        add hl,bc
        dec iyl
        ds 5
        jp nz,m_x178
        ds 20
        jp m_echange
m_j_lien:
        ds 4
        exx
m_h120:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(lien_ok)
        ld (aff_lien),a
        or a
        jr z,m_x179
        ld a,#F0
        jr m_x180
m_x179:
        ds 4
m_x180:
        ld hl,#D04D
        ld (hl),a
        inc l
        ld (hl),a
        set 3,h
        ld (hl),a
        dec l
        ld (hl),a
        ld h,#E0
        ld (hl),a
        inc l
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
        dec l
        ld (hl),a
        ds 31
        ex af,af'
        exx
m_h121:
        ld l,(hl)
        inc h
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

; --- l'écran et le clavier (tools/gen_ecran.py) -------------------------------------
rang:     db 0
ligne:    db #40                ; prochaines lignes de touches
touche:   db 0                  ; la note tenue sur le clavier du CPC
octave:   db 0
mod_x:    db 0                  ; colonne des modulations
aff_note: db 0                  ; ce qui est affiché : la touche du piano,
aff_son:  db 0                  ;   le son en vidéo inverse,
liste_n:  db 0                  ;   (étape du changement)
liste_vers: db 0
aff_lien: db 0                  ;   le voyant MIDI,
aff_a:    dw 0                  ;   les images des oscillateurs,
aff_b:    dw 0
aff_f:    dw 0                  ;   la courbe du filtre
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

; --- la démo de Noël (tools/gen_noel.py) ----------------------------------------------
noel:     db 0                  ; 1 : elle joue
chemin:   db 0                  ; la dernière ligne : 0 silence ; 1 abandonnée ; sinon 256 - ses points
marge:    dw 0                  ; le temps disponible, moins la durée fixe d'une ligne
regles:   db 0                  ; 1 : des réglages à recalculer
n_velo:   db 22                 ; force des notes
n_porte:  db 0                  ; leur durée, par pas de 2 ms ; 0 : jusqu'à la suivante
n_basse:  db 0                  ; l'enveloppe de la basse
n_accord: db 0                  ; et celle des accords
n_ou:     db 0                  ; une rampe : le bouton qui tourne tout seul (son adresse dans cette page),
n_pas:    dw 0                  ;   de combien à chaque fois (en 1/256), 0 : arrêté,
n_fin:    db 0                  ;   et jusqu'où
        assert $ <= #2000
        org #4000
; --- la démo de Noël : tables, programme, partition (tools/gen_noel.py) ---
d_ligne   equ 28
d_saute   equ 22
d_silence equ 7
d_debut   equ 22
        org #4000
        db 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0     ; muette
        db 13,12,12,11,10,9,8,7,6,6,5,4,3,2,2,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0     ; pizz
        db 12,12,12,12,12,11,11,11,11,11,7,4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0     ; courte
        db 12,12,12,12,11,11,11,11,11,11,11,11,11,10,10,10,10,10,10,10,10,10,10,10,10,9,9,9,9,9,9,9     ; tenue
        db 13,13,12,12,12,12,12,11,11,11,11,11,11,11,10,10,10,10,10,10,10,9,9,9,9,9,9,9,8,8,8,8     ; chant
        db 10,10,9,8,8,8,7,6,6,6,5,4,4,3,3,2,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0     ; plaque
        db 9,9,9,9,9,9,8,8,8,8,8,8,8,8,8,8,7,7,7,7,7,7,7,7,7,7,6,6,6,6,6,6     ; nappe
        db 9,9,8,8,8,7,7,7,7,6,6,6,6,5,5,5,5,4,4,4,4,3,3,3,3,2,2,2,2,1,1,1     ; harpe
        org #4100
        db 0,0
        dw 1911,1804,1703,1607,1517,1432,1351,1276,1204,1136,1073,1012,956,902,851,804,758,716,676,638,602,568,536,506,478,451,426,402,379,358,338,319,301,284,268,253,239,225,213,201,190,179,169,159,150,142,134,127,119,113,106,100,95,89,84,80,75,71,67,63,60,56,53,50,47,45,42,40,38,36,34,32,30,28,27,25,24,22,21,20
        db 0,8,14,24,0,6,14,24,0,8,14,20,0,6,14,20,0,10,14,24,0,14,24,14,0,0,0,0,48,48,48,48
        dw f_0,f_1,f_2,f_3,f_4,f_5,f_6,f_7,f_8,f_9,f_10
f_0: db 10,15,145,6,47,152,0,47,161,0,46,171,0,45,181,0,44,190,0,43,197,0,41,203,0,39,206,0,36,209,0     ; K
f_1: db 14,15,145,12,14,149,9,77,0,8,76,0,7,75,0,6,74,0,6,73,0,6,72,0,6,71,0,6,69,0,6,68,0,6,67,0,6,66,0,6,65,0,6     ; S
f_2: db 4,73,0,1,70,0,1,67,0,1,65,0,1     ; h
f_3: db 13,74,0,1,73,0,2,73,0,2,72,0,2,72,0,2,71,0,2,70,0,2,70,0,2,69,0,2,68,0,2,67,0,2,66,0,2,65,0,2     ; o
f_4: db 8,72,0,2,69,0,1,73,0,1,71,0,1,69,0,1,68,0,1,66,0,1,65,0,1     ; g
f_5: db 13,77,0,5,69,0,5,76,0,5,68,0,5,77,0,5,75,0,5,73,0,5,72,0,5,70,0,5,69,0,5,67,0,5,66,0,5,65,0,5     ; c
f_6: db 10,14,140,9,46,142,0,45,145,0,44,149,0,43,152,0,42,154,0,40,156,0,38,158,0,36,158,0,34,158,0     ; T
f_7: db 10,15,147,9,46,151,0,45,156,0,45,161,0,44,166,0,43,170,0,41,174,0,39,177,0,37,177,0,35,177,0     ; t
f_8: db 152,78,0,3,77,0,4,76,0,5,75,0,5,75,0,5,74,0,5,73,0,5,73,0,5,72,0,5,72,0,5,71,0,5,71,0,5,70,0,5,70,0,5,69,0,5,69,0,5,68,0,5,68,0,5,67,0,5,67,0,5,66,0,5,66,0,5,65,0,5,65,0,5     ; C
f_9: db 9,69,0,7,72,0,6,74,0,5,74,0,5,73,0,5,71,0,5,69,0,5,67,0,5,65,0,5     ; H
f_10: db 148,66,0,24,67,0,22,68,0,20,69,0,18,70,0,17,71,0,16,71,0,17,72,0,18,72,0,20,71,0,22,71,0,24,70,0,24,69,0,24,69,0,24,68,0,24,67,0,24,67,0,24,66,0,24,66,0,24,65,0,24     ; V
m_noel_code:
v_voix:
        ld hl,(instant)
        ld de,70
        add hl,de
        ld (fait),hl
        ld hl,(n_pas)
        ld a,h
        or l
        jp z,m_x181
        rst #08
        ld b,h
        ld c,l
        ld a,(n_ou)
        ld e,a
        ld d,#1F
        ld a,(de)
        ld h,a
        ld a,(n_reste)
        ld l,a
        add hl,bc
        sbc a,a
        xor b
        ld c,a
        ld a,l
        ld (n_reste),a
        jr $+2
        rst #20
        ld a,(n_fin)
        ld l,a
        ld a,h
        cp l
        sbc a,a
        xor b
        cpl
        or c
        and 128
        jr z,m_x182
        ld h,l
        ld bc,0
        ld (n_pas),bc
        jr m_x183
m_x182:
        ds 12
m_x183:
        ld a,h
        ld (de),a
        rst #08
        ld a,1
        ld (regles),a
        ex af,af'
        exx
        ld a,e
        add a,q_28
        ld e,a
        exx
        ex af,af'
        push hl
        pop hl
        push hl
        pop hl
        jr $+2
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
m_x181:
        rst #08
        ld a,(fin_oui)
        or a
        jp z,m_x184
        ld hl,(instant)
        ld de,(fin_porte)
        or a
        sbc hl,de
        jp m,m_x185
        xor a
        jr $+2
        rst #20
        ld (fin_oui),a
        ld a,(coup)
        ld hl,coup_vu
        cp (hl)
        jr nz,m_x186
        xor a
        ld (porte),a
        jr m_x187
m_x186:
        ds 7
m_x187:
        ex af,af'
        exx
        ld a,e
        add a,q_29
        ld e,a
        exx
        ex af,af'
        rst #08
        rst #38
        push hl
        pop hl
        ds 1
m_x185:
        jr $+2
        ds 1
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_30
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        ds 1
        rst #08
        push hl
        pop hl
        ds 1
m_x184:
        ld a,(b_neuve)
        or a
        jp z,m_x188
        xor a
        ld (b_neuve),a
        ld hl,(b_per)
        ld d,l
        ld c,a
        jr $+2
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        rst #38
        jr $+2
        call m_ay
        ld d,h
        inc c
        rst #38
        call m_ay
        ex af,af'
        exx
        ld a,e
        add a,q_31
        ld e,a
        exx
        ex af,af'
        push hl
        pop hl
m_x188:
        ld hl,(instant)
        ld de,(b_deb)
        or a
        jr $+2
        rst #20
        sbc hl,de
        add hl,hl
        sbc a,a
        or h
        ld b,31
        cp b
        jr c,m_x189
        ld a,b
m_x189:
        ld hl,b_env
        or (hl)
        ld l,a
        ld h,#40
        ld a,(hl)
        ld hl,b_vol
        cp (hl)
        ds 1
        rst #08
        jp z,m_x190
        ld (hl),a
        ld d,a
        ld c,8
        push hl
        pop hl
        push hl
        pop hl
        call m_ay
        ex af,af'
        exx
        ld a,e
        add a,q_32
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        jr $+2
m_x190:
        ld a,(c_oui)
        or a
        jp z,m_x191
        ld hl,(instant)
        ld de,(c_deb)
        or a
        sbc hl,de
        jr $+2
        ds 1
        rst #20
        ld de,(c_env)
        ld a,(de)
        inc de
        ld b,a
        rla
        jr c,m_x192
        add hl,hl
        add hl,hl
        jr m_x193
m_x192:
        ds 8
m_x193:
        ld a,b
        and 127
        ld c,a
        ld a,(c_pas)
        rst #08
        inc a
        ld a,h
        jr nz,m_x194
        xor a
m_x194:
        cp c
        jp nc,m_x195
        ld hl,c_pas
        cp (hl)
        jp z,m_x196
        ld (hl),a
        ld c,a
        add a,a
        add a,c
        ld l,a
        ld h,0
        add hl,de
        ld a,(hl)
        ds 1
        rst #20
        inc hl
        ld ixl,a
        ld a,(hl)
        inc hl
        ld ixh,a
        ld d,(hl)
        ld a,ixl
        and 32
        jp nz,m_x197
        ld c,6
        push hl
        pop hl
        jr $+2
        rst #08
        rst #38
        jr $+2
        call m_ay
        ex af,af'
        exx
        ld a,e
        add a,q_33
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        rst #20
        rst #38
m_x197:
        ld a,ixl
        and 64
        jp nz,m_x198
        ld a,ixh
        ld l,a
        ld h,0
        rst #08
        rla
        jr nc,m_x199
        res 7,l
        add hl,hl
        add hl,hl
        add hl,hl
        add hl,hl
        jr m_x200
m_x199:
        ds 16
m_x200:
        ld d,l
        ld c,4
        push hl
        pop hl
        ds 1
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        rst #38
        jr $+2
        call m_ay
        ld d,h
        inc c
        rst #38
        call m_ay
        ex af,af'
        exx
        ld a,e
        add a,q_34
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        rst #20
        rst #38
        push hl
        pop hl
m_x198:
        ld a,ixl
        and 32
        ds 1
        rst #08
        or #1A
        ld d,a
        ld a,ixl
        and 64
        jr z,m_x201
        set 2,d
        jr m_x202
m_x201:
        ds 4
m_x202:
        ld a,(c_mel)
        cp d
        jp z,m_x203
        ld a,d
        ld (c_mel),a
        ld c,7
        ds 2
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        rst #38
        jr $+2
        call m_ay
        ex af,af'
        exx
        ld a,e
        add a,q_35
        ld e,a
        exx
        ex af,af'
        push hl
        pop hl
        jr $+2
        jr $+2
m_x203:
        ld a,ixl
        and 15
        ld d,a
        ld (a_vol),a
        rst #20
        ld c,10
        rst #38
        push hl
        pop hl
        jr $+2
        rst #08
        rst #38
        jr $+2
        call m_ay
        ex af,af'
        exx
        ld a,e
        add a,q_36
        ld e,a
        exx
        ex af,af'
        push hl
        pop hl
        ds 1
m_x196:
        ex af,af'
        exx
        ld a,e
        add a,q_37
        ld e,a
        exx
        ex af,af'
        jp m_x204
m_x195:
        xor a
        ld (c_oui),a
        ld d,#3A
        ld a,d
        ld (c_mel),a
        ld c,7
        push hl
        pop hl
        ds 1
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        rst #38
        jr $+2
        call m_ay
        ex af,af'
        exx
        ld a,e
        add a,q_38
        ld e,a
        exx
        ex af,af'
        rst #38
m_x204:
        jr $+2
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_39
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        ds 1
        rst #08
        push hl
        pop hl
        jr $+2
        ds 1
m_x191:
        ld a,(c_oui)
        or a
        jp nz,m_x205
        ld hl,(instant)
        ld de,(a_deb)
        or a
        rst #20
        sbc hl,de
        add hl,hl
        sbc a,a
        or h
        ld b,31
        cp b
        jr c,m_x206
        ld a,b
m_x206:
        ld hl,a_env
        or (hl)
        ld l,a
        ld h,#40
        ld a,(hl)
        ld hl,a_vol
        cp (hl)
        ds 1
        rst #08
        jp z,m_x207
        ld (hl),a
        ld d,a
        ld c,10
        push hl
        pop hl
        push hl
        pop hl
        call m_ay
        ex af,af'
        exx
        ld a,e
        add a,q_40
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        jr $+2
m_x207:
        ld hl,(instant)
        ld de,(a_der)
        or a
        sbc hl,de
        ld de,116
        or a
        sbc hl,de
        jp c,m_x208
        ds 1
        rst #20
        ld hl,(instant)
        ld (a_der),hl
        ld a,(a_rang)
        inc a
        and 3
        ld (a_rang),a
        ld hl,a_sorte
        add a,(hl)
        ld l,a
        ld h,#41
        ld a,(hl)
        rst #08
        ld hl,a_racine
        add a,(hl)
        ld l,a
        ld h,#41
        ld d,(hl)
        inc l
        ld h,(hl)
        ld c,4
        push hl
        pop hl
        call m_ay
        ld d,h
        inc c
        rst #38
        call m_ay
        ex af,af'
        exx
        ld a,e
        add a,q_41
        ld e,a
        exx
        ex af,af'
        rst #38
        ds 2
m_x208:
        ds 1
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_42
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        ds 1
        rst #08
        rst #38
m_x205:
        ret
v_temps:
        ld hl,0
        ld (besoin),hl
        xor a
        ld (quota),a
        ld hl,(horloge)
        dec hl
        ld (fait),hl
        ds 1
        rst #08
        ld ix,(piste)
        ld l,(ix+2)
        ld h,(ix+3)
        ld a,(hl)
        cp 192
        jp c,m_x209
        inc hl
        ld e,(hl)
        and 63
        ds 2
        rst #20
        jp z,m_x210
        inc hl
        ld d,(hl)
        inc hl
        ld (ix+4),a
        ld (ix+5),l
        ld (ix+6),h
        ex de,hl
        jr $+2
        jr $+2
        rst #08
        ex af,af'
        exx
        ld a,e
        add a,q_43
        ld e,a
        exx
        ex af,af'
        jp m_x211
m_x210:
        ld (porte),a
        ld (b_env),a
        ld (a_env),a
        ld (pistes+4),a
        ld (pistes+11),a
        ld (pistes+18),a
        ld (fin_oui),a
        rst #08
        ld a,e
        ld (air),a
        ld hl,d_defauts
        ld b,11
        ld d,#1F
m_x212:
        ld e,(hl)
        inc hl
        ld a,(hl)
        inc hl
        ld (de),a
        dec b
        ex af,af'
        exx
        ld a,e
        add a,q_44
        ld e,a
        exx
        ex af,af'
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        push hl
        pop hl
        ds 2
        jp nz,m_x212
        ld a,(air)
        add a,a
        add a,a
        add a,a
        ld e,a
        ld d,0
        ld hl,airs
        add hl,de
        ld e,(hl)
        ds 1
        rst #20
        inc hl
        ld d,(hl)
        inc hl
        ld (durees),de
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push de
        ld e,(hl)
        inc hl
        ld d,(hl)
        ds 1
        rst #08
        inc hl
        ld (pistes+9),de
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld (pistes+16),de
        ld hl,(prochain)
        ld (pistes),hl
        ds 1
        rst #20
        ld de,52
        add hl,de
        ld (pistes+7),hl
        ld (pistes+14),hl
        pop hl
        ex af,af'
        exx
        ld a,e
        add a,q_45
        ld e,a
        exx
        ex af,af'
        jr $+2
        ds 1
        rst #08
        push hl
        pop hl
        jr $+2
        ds 1
m_x211:
        ex af,af'
        exx
        ld a,e
        add a,q_46
        ld e,a
        exx
        ex af,af'
        jr $+2
        ds 1
m_x209:
        ld a,(hl)
        inc hl
        ld iyl,a
        rla
        ds 1
        rst #20
        jp nc,m_x213
        ld c,(hl)
        inc hl
        ex de,hl
        ld a,(coup)
        ld hl,coup_vu
        cp (hl)
        ld (hl),a
        ex de,hl
        jr z,m_x214
        ld a,24
        ld (jam),a
        jr m_x215
m_x214:
        ds 8
m_x215:
        rst #08
        ld a,(jam)
        or a
        jp z,m_x216
        dec a
        ld (jam),a
        ex af,af'
        exx
        ld a,e
        add a,q_47
        ld e,a
        exx
        ex af,af'
        jp m_x217
m_x216:
        ld (fin_oui),a
        ld a,c
        and 127
        jp z,m_x218
        ld b,a
        ld a,(note)
        cp b
        push hl
        pop hl
        rst #20
        jr nz,m_x219
        ld a,3
        ld (e1_et),a
        jr m_x220
m_x219:
        ds 8
m_x220:
        ld a,b
        ld (note),a
        ld a,c
        rla
        ld a,(n_velo)
        jr nc,m_x221
        ld a,31
        jr m_x222
m_x221:
        ds 4
m_x222:
        ds 2
        rst #08
        ld (velo),a
        ld a,128
        ld (porte),a
        ld a,1
        ld (neuve),a
        push hl
        ld a,(n_porte)
        ld l,a
        ld h,0
        add hl,hl
        ds 1
        rst #20
        add hl,hl
        add hl,hl
        add hl,hl
        ld de,(prochain)
        add hl,de
        ld (fin_porte),hl
        pop hl
        bit 7,c
        jr $+2
        rst #08
        ld a,(n_porte)
        jr z,m_x223
        xor a
m_x223:
        ld (fin_oui),a
        ex af,af'
        exx
        ld a,e
        add a,q_48
        ld e,a
        exx
        ex af,af'
        jp m_x224
m_x218:
        ld (porte),a
        ex af,af'
        exx
        ld a,e
        add a,q_49
        ld e,a
        exx
        ex af,af'
        ds 1
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        rst #38
        jr $+2
m_x224:
        ex af,af'
        exx
        ld a,e
        add a,q_50
        ld e,a
        exx
        ex af,af'
        ds 1
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        rst #38
        jr $+2
        ds 2
m_x217:
        push hl
        pop hl
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_51
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        ds 1
        rst #08
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #20
        jr $+2
m_x213:
        ld a,iyl
        and 64
        jp z,m_x225
        ld a,(hl)
        inc hl
        ex de,hl
        ld b,0
        or a
        jp z,m_x226
        ld l,a
        ld h,#41
        ld c,(hl)
        inc l
        ld b,(hl)
        ds 2
        rst #08
        ld (b_per),bc
        ld a,1
        ld (b_neuve),a
        ld a,(n_basse)
        ld b,a
        ex af,af'
        exx
        ld a,e
        add a,q_52
        ld e,a
        exx
        ex af,af'
        jr $+2
        jr $+2
        rst #20
        rst #38
        ds 2
m_x226:
        ld a,b
        ld (b_env),a
        ld hl,(prochain)
        rst #08
        ld (b_deb),hl
        ex de,hl
        ex af,af'
        exx
        ld a,e
        add a,q_53
        ld e,a
        exx
        ex af,af'
        push hl
        pop hl
        push hl
        pop hl
        jr $+2
        rst #20
        push hl
        pop hl
        jr $+2
m_x225:
        ld a,iyl
        and 32
        jp z,m_x227
        ld a,(hl)
        inc hl
        ex de,hl
        ld l,a
        ld h,#41
        ld c,(hl)
        inc l
        ld b,(hl)
        ds 1
        rst #08
        ld (c_env),bc
        ld hl,(prochain)
        ld (c_deb),hl
        ex de,hl
        ld a,1
        ld (c_oui),a
        ld a,255
        ld (c_pas),a
        ds 2
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_54
        ld e,a
        exx
        ex af,af'
        push hl
        pop hl
        ds 2
m_x227:
        ld a,iyl
        and 16
        jp z,m_x228
        ld a,(hl)
        inc hl
        ld b,a
        and 7
        rst #08
        add a,a
        add a,a
        add a,162
        ld (a_sorte),a
        ld a,b
        and #F8
        rrca
        rrca
        add a,48
        ld (a_racine),a
        ld a,3
        ld (a_rang),a
        ld a,b
        or a
        ld a,(n_accord)
        rst #20
        jr nz,m_x229
        xor a
m_x229:
        ld (a_env),a
        ex de,hl
        ld hl,(prochain)
        ld (a_deb),hl
        dec h
        dec h
        ld (a_der),hl
        ex de,hl
        jr $+2
        ds 2
        rst #08
        ex af,af'
        exx
        ld a,e
        add a,q_55
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        ds 1
        rst #20
        rst #38
        jr $+2
        ds 2
m_x228:
        ld a,iyl
        and 8
        jp z,m_x230
        rst #08
        ld b,(hl)
        inc hl
        ld d,#1F
m_x231:
        ld e,(hl)
        inc hl
        ld a,(hl)
        inc hl
        ld (de),a
        dec b
        ex af,af'
        exx
        ld a,e
        add a,q_56
        ld e,a
        exx
        ex af,af'
        jr $+2
        jr $+2
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        jr $+2
        jp nz,m_x231
        ex af,af'
        exx
        ld a,e
        add a,q_57
        ld e,a
        exx
        ex af,af'
        push hl
        pop hl
        push hl
        pop hl
        jr $+2
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
m_x230:
        rst #08
        ld a,(ix+4)
        or a
        jp z,m_x232
        dec a
        ld (ix+4),a
        jr nz,m_x233
        ld l,(ix+5)
        ld h,(ix+6)
        jr m_x234
m_x233:
        ds 12
m_x234:
        ds 1
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_58
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        ds 1
        rst #08
        push hl
        pop hl
        ds 2
m_x232:
        ld (ix+2),l
        ld (ix+3),h
        ld a,iyl
        and 7
        add a,a
        ld e,a
        ld d,0
        jr $+2
        ds 1
        rst #20
        ld hl,(durees)
        add hl,de
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld l,(ix+0)
        ld h,(ix+1)
        add hl,de
        jr $+2
        ds 1
        rst #08
        ld (ix+0),l
        ld (ix+1),h
        ld ix,pistes
        ld hl,(pistes)
        ld de,(pistes+7)
        or a
        sbc hl,de
        ds 1
        rst #20
        add hl,de
        jp m,m_x235
        ex de,hl
        ld ix,pistes+7
        jr m_x236
m_x235:
        ds 8
m_x236:
        ld de,(pistes+14)
        or a
        sbc hl,de
        add hl,de
        jr $+2
        rst #08
        jp m,m_x237
        ex de,hl
        ld ix,pistes+14
        jr m_x238
m_x237:
        ds 8
m_x238:
        ld (prochain),hl
        ld (piste),ix
        ret
d_ecran:
        ld a,(chemin)
        ld c,a
        ld l,a
        ld h,0
        and #FC
        rst #20
        rrca
        ld e,a
        ld d,h
        add hl,de
        ex de,hl
        ld hl,d_ligne+384
        or a
        sbc hl,de
        ld a,c
        or a
        jr nz,m_x239
        ld hl,d_silence
        jr m_x240
m_x239:
        ds 5
m_x240:
        dec a
        jr $+2
        ds 2
        rst #08
        jr nz,m_x241
        ld hl,d_saute
        jr m_x242
m_x241:
        ds 5
m_x242:
        ld de,(horloge)
        ex de,hl
        add hl,de
        ld (horloge),hl
        ld hl,5
        add hl,de
        ld a,c
        dec a
        rst #20
        jr nz,m_x243
        ld hl,12288
        jr m_x244
m_x243:
        ds 5
m_x244:
        ld (besoin),hl
        xor a
        ld (chemin),a
        ld a,(etape)
        or a
        ld a,5
        jr z,m_x245
        xor a
m_x245:
        jr $+2
        rst #08
        ld (quota),a
d_boucle:
        exx
        ld a,e
        ld e,0
        exx
        ld e,a
        ld d,0
        ld hl,(horloge)
        add hl,de
        ld (horloge),hl
        ex de,hl
        ld hl,(prochain)
        rst #20
        or a
        sbc hl,de
        jp m,d_temps
        ld b,h
        ld c,l
        ld hl,(fait)
        or a
        sbc hl,de
        jp m,d_voix
        ld h,b
        ld l,c
        ld de,(besoin)
        rst #08
        or a
        sbc hl,de
        ld a,(quota)
        jp p,m_x246
        ld a,1
        jr m_x247
m_x246:
        ds 5
m_x247:
        or a
        jp z,d_sortie
        dec a
        ld (quota),a
        ld hl,(a_faire)
        rst #20
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld (a_faire),hl
        ex de,hl
        jp (hl)
d_temps:
        rst #38
        jr $+2
        ds 1
        rst #08
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #20
        call v_temps
        jr $+2
        jr $+2
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_d_temps
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        ds 1
        rst #08
        ds 1
        jp d_boucle
d_voix:
        ld hl,(horloge)
        jr $+2
        rst #08
        ld (instant),hl
        rst #38
        push hl
        pop hl
        rst #20
        call v_voix
        ex af,af'
        exx
        ld a,e
        add a,q_d_voix
        ld e,a
        exx
        ex af,af'
        ds 1
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        ds 1
        jp d_boucle
d_milieu:
        ld a,(m_fe+1)
        and #FC
        cpl
        srl a
        ld e,a
        ld d,0
        ld hl,(horloge)
        ds 2
        rst #08
        add hl,de
        exx
        ld a,e
        exx
        ld e,a
        add hl,de
        ld de,d_debut
        add hl,de
        ld (instant),hl
        ld hl,(instant)
        jr $+2
        ds 2
        rst #20
        ld de,(prochain)
        or a
        sbc hl,de
        jp m,m_x248
        push hl
        pop hl
        push hl
        pop hl
        jr $+2
        rst #08
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #20
        call v_temps
        jr $+2
        jr $+2
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_61
        ld e,a
        exx
        ex af,af'
        jr $+2
        jr $+2
m_x248:
        ld hl,(instant)
        ld de,(prochain)
        or a
        sbc hl,de
        ds 1
        rst #08
        jp m,m_x249
        rst #38
        push hl
        pop hl
        ds 2
        rst #20
        call v_temps
        jr $+2
        jr $+2
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_62
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        ds 1
        rst #08
        jr $+2
m_x249:
        ld hl,(instant)
        ld de,(fait)
        or a
        sbc hl,de
        jp m,m_x250
        push hl
        pop hl
        ds 2
        rst #20
        call v_voix
        ex af,af'
        exx
        ld a,e
        add a,q_63
        ld e,a
        exx
        ex af,af'
        ds 1
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        rst #38
        jr $+2
m_x250:
        ld ix,(m_sx)
        jr $+2
        rst #20
        ld iy,(m_sy)
        ds 2
        jp m_reprise
d_sortie:
        ld hl,(prochain)
        jr $+2
        ds 2
        rst #20
        ld de,(horloge)
        or a
        sbc hl,de
        ld de,d_ligne+384+5
        or a
        sbc hl,de
        ld (marge),hl
        push hl
        pop hl
        rst #08
        rst #38
        push hl
        pop hl
        push hl
        pop hl
        jp m_echange
j_clavier:
        ld e,#48
        push hl
        pop hl
        push hl
        pop hl
        rst #08
        rst #38
        ds 1
        call m_touches
        ld ixl,a
        ld e,#45
        ds 2
        call m_touches
        and 128
        ld hl,espace
        cp (hl)
        ld (hl),a
        jp z,m_x251
        or a
        jp nz,m_x252
        ds 1
        rst #20
        ld a,(air)
        inc a
        cp 8
        jr nz,m_x253
        xor a
m_x253:
        ld (vers_air+1),a
        ld hl,vers_air
        ld (pistes+2),hl
        xor a
        ld (pistes+4),a
        jr $+2
        ds 1
        rst #08
        ld hl,(horloge)
        ld (prochain),hl
        ld (pistes),hl
        ld hl,pistes
        ld (piste),hl
        ex af,af'
        exx
        ld a,e
        add a,q_64
        ld e,a
        exx
        ex af,af'
        rst #20
        rst #38
        push hl
        pop hl
        jr $+2
        ds 2
        rst #08
        rst #38
        push hl
        pop hl
        jr $+2
        ds 1
m_x252:
        ds 1
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_65
        ld e,a
        exx
        ex af,af'
        rst #38
        jr $+2
        ds 1
        rst #08
        rst #38
        push hl
        pop hl
m_x251:
        ld hl,travaux
        ds 2
        rst #20
        ld (a_faire),hl
        ex af,af'
        exx
        ld a,e
        add a,q_j_clavier
        ld e,a
        exx
        ex af,af'
        push hl
        pop hl
        push hl
        pop hl
        jr $+2
        ds 1
        rst #08
        ds 1
        jp d_boucle

; --- l'état de la démo -----------------------------------------------------------------
horloge:  dw 0                  ; le temps, par pas de 128 µs
prochain: dw 0                  ; l'instant de la prochaine étape
piste:    dw pistes             ; la piste qui la contient
pistes:   dw 0,vers_air         ; mélodie, basse, batterie et accords : l'instant, la lecture, un renvoi
          db 0,0,0, 0,0,0,0,0,0,0, 0,0,0,0,0,0,0
fin_oui:  db 0                  ; 1 : la note en cours s'arrêtera
fin_porte: dw 0                 ;   à cet instant
besoin:   dw 0                  ; ce que durera la prochaine ligne
quota:    db 0                  ; travaux permis avant elle
instant:  dw 0                  ; l'heure, pour les voix
fait:     dw 0                  ; quand s'occuper d'elles à nouveau
durees:   dw 0
air:      db 0
vers_air: db 192,0
jam:      db 0
coup_vu:  db 0
espace:   db 128
a_faire:  dw travaux
n_reste:  db 0
b_per:    dw 0
b_neuve:  db 0
b_deb:    dw 0
b_env:    db 0
b_vol:    db #FF
c_oui:    db 0
c_env:    dw 0
c_deb:    dw 0
c_pas:    db 0
c_mel:    db 0                  ; le mélangeur, tel que la puce l'a reçu
a_deb:    dw 0
a_env:    db 0
a_vol:    db #FF
a_sorte:  db 0
a_racine: db 0
a_rang:   db 0
a_der:    dw 0

travaux:  dw j_clavier
m_noel_part:
air_0_0:                      ; DANSE DE LA FEE DRAGEE, mélodie
        db 15,4,lo(ctl+2),13,lo(n_basse),32,lo(n_accord),160,lo(n_velo),26
p_1:
        db 130,79
        db 130,76
        db 132,79
        db 132,78
        db 132,75
        db 132,76
        db 130,74
        db 130,74
        db 132,74
        db 130,73
        db 130,73
        db 132,73
        db 130,72
        db 130,72
        db 132,72
        db 130,71
        db 130,76
        db 130,72
        db 130,76
        db 132,71
        db 134,0
        db 213,lo(p_1),hi(p_1)
        db 4
p_44:
        db 8,2,lo(ctl+2),8,lo(n_porte),0
        db 9,8,lo(s_abase),46,lo(s_bbase),46,lo(s_penv),0,lo(s_vib),0,lo(s_att),120,lo(s_rel),92,lo(s_legato),0,lo(s_gliss),0
        db 140,178,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),61,lo(n_pas+1),254,lo(n_fin),100
        db 130,0
        db 140,176,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),61,lo(n_pas+1),254,lo(n_fin),100
        db 130,0
        db 142,171,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),124,lo(n_pas+1),254,lo(n_fin),70
        db 129,0
        db 192,1
air_0_1:                      ; DANSE DE LA FEE DRAGEE, basse
        db 70,34
        db 70,48
        db 70,34
        db 70,48
p_57:
        db 70,34
        db 70,48
        db 70,40
        db 70,44
        db 70,50
        db 70,48
        db 68,58
        db 66,72
        db 66,68
        db 66,64
        db 66,62
        db 68,58
        db 198,lo(p_57),hi(p_57)
        db 70,58
        db 71,34
        db 3
air_0_2:                      ; DANSE DE LA FEE DRAGEE, batterie et accords
        db 36,214
        db 22,41
        db 22,41
        db 22,41
        db 22,41
p_84:
        db 22,41
        db 22,98
        db 22,64
        db 22,82
        db 22,8
        db 22,41
        db 22,41
        db 6
        db 198,lo(p_84),hi(p_84)
        db 52,202,41
        db 36,202
        db 34,202
        db 51,202,0
        db 37,212
        db 37,212
        db 38,212
        db 2
air_1_0:                      ; VIVE LE VENT, mélodie
        db 15,5,lo(ctl+2),7,lo(n_basse),64,lo(n_accord),160,lo(n_velo),24,lo(n_porte),112
p_108:
        db 130,62
        db 130,71
        db 130,69
        db 130,67
        db 134,190
        db 129,62
        db 129,62
        db 196,lo(p_108),hi(p_108)
        db 135,192
        db 130,64
        db 130,72
        db 130,71
        db 130,69
        db 135,194
        db 130,74
        db 130,74
        db 130,72
        db 130,69
        db 132,195
        db 130,199
        db 130,202
        db 138,71,1,lo(ctl+2),5
        db 130,71
        db 132,199
        db 130,71
        db 130,71
        db 132,199
        db 130,71
        db 130,74
        db 131,195
        db 129,69
        db 142,199,5,lo(ctl+1),0,lo(n_ou),lo(ctl+1),lo(n_pas),58,lo(n_pas+1),1,lo(n_fin),80
        db 130,0
        db 138,72,2,lo(ctl+1),0,lo(regles),1
        db 130,72
        db 131,200
        db 129,72
        db 130,72
        db 130,71
        db 130,71
        db 129,71
        db 129,71
        db 130,71
        db 130,69
        db 130,69
        db 130,71
        db 132,199
        db 132,204
        db 138,73,1,lo(ctl+2),4
        db 130,73
        db 132,201
        db 130,73
        db 130,73
        db 132,201
        db 130,73
        db 130,76
        db 131,197
        db 129,71
        db 142,201,4,lo(n_ou),lo(ctl+1),lo(n_pas),58,lo(n_pas+1),1,lo(n_fin),80
        db 130,0
        db 138,74,2,lo(ctl+1),0,lo(regles),1
        db 130,74
        db 131,202
        db 129,74
        db 130,74
        db 130,73
        db 130,73
        db 129,73
        db 129,73
        db 130,204
        db 130,204
        db 130,202
        db 130,199
        db 134,197
        db 130,0
        db 192,2
air_1_1:                      ; VIVE LE VENT, basse
        db 68,30
        db 65,30
        db 65,30
        db 65,30
        db 65,30
p_192:
        db 66,40
        db 66,54
        db 66,40
        db 66,54
        db 196,lo(p_192),hi(p_192)
        db 196,lo(p_192),hi(p_192)
p_204:
        db 66,50
        db 66,40
        db 66,50
        db 66,40
p_208:
        db 66,44
        db 66,58
        db 66,44
        db 66,58
p_212:
        db 66,54
        db 66,44
        db 66,54
        db 66,44
        db 196,lo(p_212),hi(p_212)
        db 66,40
        db 66,54
p_222:
        db 65,40
        db 65,40
        db 65,40
        db 65,40
        db 196,lo(p_192),hi(p_192)
        db 196,lo(p_192),hi(p_192)
        db 196,lo(p_192),hi(p_192)
        db 196,lo(p_192),hi(p_192)
        db 196,lo(p_204),hi(p_204)
        db 196,lo(p_192),hi(p_192)
        db 196,lo(p_208),hi(p_208)
p_254:
        db 66,34
        db 66,48
        db 66,58
        db 66,48
        db 196,lo(p_208),hi(p_208)
        db 196,lo(p_208),hi(p_208)
        db 196,lo(p_208),hi(p_208)
        db 200,lo(p_208),hi(p_208)
        db 196,lo(p_208),hi(p_208)
        db 196,lo(p_254),hi(p_254)
        db 66,44
        db 66,58
        db 68,44
air_1_2:                      ; VIVE LE VENT, batterie et accords
        db 32,210
        db 32,202
p_292:
        db 32,206
        db 32,206
        db 32,208
        db 32,208
        db 32,208
        db 37,208
p_298:
        db 33,194
p_299:
        db 49,202,64
        db 33,196
        db 49,202,64
        db 196,lo(p_298),hi(p_298)
        db 196,lo(p_298),hi(p_298)
        db 196,lo(p_298),hi(p_298)
        db 196,lo(p_298),hi(p_298)
        db 196,lo(p_298),hi(p_298)
p_322:
        db 33,194
p_323:
        db 49,202,8
        db 33,196
        db 49,202,8
        db 33,194
        db 17,8
        db 33,196
        db 49,196,8
p_330:
        db 33,194
        db 49,202,81
        db 33,196
        db 49,202,81
        db 196,lo(p_330),hi(p_330)
p_338:
        db 33,194
        db 49,202,26
        db 33,196
        db 49,202,26
        db 196,lo(p_338),hi(p_338)
        db 196,lo(p_338),hi(p_338)
        db 196,lo(p_338),hi(p_338)
        db 196,lo(p_298),hi(p_298)
        db 196,lo(p_292),hi(p_292)
p_362:
        db 32,196
        db 32,196
        db 32,196
        db 32,196
        db 33,210
        db 195,lo(p_299),hi(p_299)
        db 196,lo(p_298),hi(p_298)
        db 196,lo(p_298),hi(p_298)
        db 196,lo(p_298),hi(p_298)
        db 196,lo(p_298),hi(p_298)
        db 196,lo(p_298),hi(p_298)
        db 196,lo(p_298),hi(p_298)
        db 33,194
        db 17,64
        db 33,196
        db 49,196,64
        db 197,lo(p_322),hi(p_322)
        db 196,lo(p_323),hi(p_323)
        db 195,lo(p_299),hi(p_299)
        db 196,lo(p_298),hi(p_298)
p_414:
        db 33,194
        db 49,202,82
        db 33,196
        db 49,202,82
        db 196,lo(p_414),hi(p_414)
        db 33,194
        db 49,202,42
        db 33,196
        db 49,202,42
        db 33,206
        db 49,206,42
        db 33,208
        db 49,208,42
        db 33,210
p_431:
        db 49,202,80
        db 33,196
        db 49,202,80
        db 33,194
        db 196,lo(p_431),hi(p_431)
        db 196,lo(p_431),hi(p_431)
        db 196,lo(p_431),hi(p_431)
        db 196,lo(p_431),hi(p_431)
        db 196,lo(p_431),hi(p_431)
        db 196,lo(p_431),hi(p_431)
        db 17,80
        db 33,196
        db 49,196,80
p_462:
        db 33,194
        db 49,202,24
        db 33,196
        db 49,202,24
        db 196,lo(p_462),hi(p_462)
        db 33,194
        db 196,lo(p_431),hi(p_431)
        db 196,lo(p_431),hi(p_431)
p_479:
        db 17,42
        db 33,196
        db 17,42
        db 33,194
        db 196,lo(p_479),hi(p_479)
        db 195,lo(p_431),hi(p_431)
        db 36,210
air_2_0:                      ; CAROL OF THE BELLS, mélodie
        db 139,82,4,lo(ctl+2),13,lo(n_basse),96,lo(n_accord),192,lo(n_velo),26
p_493:
        db 129,81
        db 129,82
        db 131,79
        db 131,82
        db 196,lo(p_493),hi(p_493)
        db 196,lo(p_493),hi(p_493)
        db 196,lo(p_493),hi(p_493)
        db 196,lo(p_493),hi(p_493)
        db 196,lo(p_493),hi(p_493)
        db 196,lo(p_493),hi(p_493)
        db 129,81
        db 129,82
        db 131,79
        db 139,82,1,lo(n_basse),64
        db 196,lo(p_493),hi(p_493)
        db 196,lo(p_493),hi(p_493)
        db 196,lo(p_493),hi(p_493)
        db 129,81
        db 129,82
        db 131,79
        db 141,43,4,lo(ctl+2),2,lo(n_basse),32,lo(n_velo),31,lo(s_lfov),77
        db 11,1,lo(s_lfov),77
        db 141,43,1,lo(s_lfov),85
        db 11,1,lo(s_lfov),90
        db 141,51,1,lo(s_lfov),77
        db 11,1,lo(s_lfov),82
        db 141,51,1,lo(s_lfov),85
        db 11,1,lo(s_lfov),69
        db 141,48,1,lo(s_lfov),77
        db 11,1,lo(s_lfov),77
        db 141,48,1,lo(s_lfov),90
        db 11,1,lo(s_lfov),85
        db 141,50,1,lo(s_lfov),82
        db 11,1,lo(s_lfov),82
        db 141,50,1,lo(s_lfov),85
        db 11,1,lo(s_lfov),93
        db 139,62,4,lo(ctl+2),1,lo(n_basse),32,lo(n_accord),160,lo(n_velo),26
p_557:
        db 129,60
        db 129,62
        db 131,58
        db 131,62
        db 196,lo(p_557),hi(p_557)
        db 196,lo(p_557),hi(p_557)
        db 129,60
        db 129,62
        db 129,58
        db 129,57
        db 139,207,2,lo(ctl+2),4,lo(n_porte),66
        db 129,79
        db 129,79
        db 129,77
        db 129,75
        db 131,202
        db 129,74
        db 129,74
        db 129,72
        db 129,70
        db 131,200
        db 129,72
        db 129,72
        db 129,74
        db 129,72
        db 131,195
        db 129,67
        db 129,67
        db 131,195
p_592:
        db 129,62
        db 129,64
        db 129,66
        db 129,67
        db 129,69
        db 129,70
        db 129,200
        db 129,74
        db 131,200
        db 131,198
        db 202,lo(p_592),hi(p_592)
        db 139,82,3,lo(ctl+2),13,lo(n_velo),31,lo(n_porte),0
        db 196,lo(p_493),hi(p_493)
        db 129,81
        db 129,82
        db 131,79
        db 134,79
        db 192,3
air_2_1:                      ; CAROL OF THE BELLS, basse
        db 7
        db 7
        db 70,64
        db 70,60
        db 70,56
        db 70,54
        db 65,64
        db 65,64
        db 65,64
        db 65,64
        db 65,64
        db 65,64
        db 65,60
        db 65,60
        db 65,60
        db 65,60
        db 65,60
        db 65,60
p_640:
        db 65,56
        db 65,56
        db 65,56
        db 65,56
        db 65,56
        db 65,56
p_646:
        db 65,54
        db 65,54
        db 65,54
        db 65,54
        db 65,54
        db 65,54
p_652:
        db 67,118
        db 65,116
        db 65,118
        db 67,112
        db 196,lo(p_652),hi(p_652)
        db 196,lo(p_652),hi(p_652)
        db 196,lo(p_652),hi(p_652)
        db 196,lo(p_652),hi(p_652)
        db 196,lo(p_652),hi(p_652)
        db 196,lo(p_652),hi(p_652)
        db 196,lo(p_652),hi(p_652)
        db 196,lo(p_222),hi(p_222)
p_688:
        db 65,40
        db 65,40
        db 65,50
        db 65,50
        db 65,50
        db 65,50
        db 65,50
        db 65,50
        db 204,lo(p_640),hi(p_640)
        db 198,lo(p_640),hi(p_640)
        db 196,lo(p_222),hi(p_222)
        db 200,lo(p_688),hi(p_688)
        db 196,lo(p_222),hi(p_222)
        db 65,40
        db 65,40
        db 198,lo(p_646),hi(p_646)
        db 198,lo(p_646),hi(p_646)
        db 198,lo(p_646),hi(p_646)
        db 198,lo(p_646),hi(p_646)
        db 70,40
        db 70,40
        db 70,40
air_2_2:                      ; CAROL OF THE BELLS, batterie et accords
        db 39,214
        db 7
        db 22,69
        db 22,69
        db 22,69
        db 22,69
p_766:
        db 51,194,69
        db 35,198
        db 35,198
        db 195,lo(p_766),hi(p_766)
        db 195,lo(p_766),hi(p_766)
        db 48,196,69
        db 196,lo(p_362),hi(p_362)
        db 196,lo(p_362),hi(p_362)
        db 32,196
        db 32,196
        db 32,196
        db 50,194,0
p_788:
        db 36,198
        db 33,198
        db 33,194
        db 34,196
        db 34,198
        db 33,198
        db 33,202
        db 32,198
        db 32,198
        db 34,194
        db 202,lo(p_788),hi(p_788)
        db 202,lo(p_788),hi(p_788)
        db 196,lo(p_788),hi(p_788)
        db 32,198
        db 33,196
        db 33,196
        db 196,lo(p_362),hi(p_362)
p_829:
        db 33,194
        db 48,198,65
        db 32,198
        db 33,196
        db 48,198,65
        db 32,198
        db 195,lo(p_829),hi(p_829)
p_838:
        db 33,194
        db 48,198,9
        db 32,198
        db 33,196
        db 48,198,9
        db 32,198
        db 195,lo(p_838),hi(p_838)
p_847:
        db 33,194
        db 48,198,32
        db 32,198
        db 33,196
        db 48,198,32
        db 32,198
        db 195,lo(p_847),hi(p_847)
p_856:
        db 33,194
        db 48,196,24
        db 32,196
        db 33,196
        db 48,196,24
        db 32,196
        db 32,196
        db 32,196
        db 48,196,24
        db 32,196
        db 33,210
        db 49,198,32
        db 33,196
        db 49,198,32
        db 33,196
        db 49,198,32
p_872:
        db 33,194
        db 49,198,65
        db 33,196
        db 49,198,65
        db 33,196
        db 49,198,65
        db 33,194
        db 49,198,9
        db 33,196
        db 49,198,9
        db 33,196
        db 49,198,9
        db 198,lo(p_872),hi(p_872)
        db 33,210
p_891:
        db 49,198,26
        db 33,196
        db 49,198,26
        db 33,196
        db 49,198,26
        db 33,194
        db 198,lo(p_891),hi(p_891)
        db 197,lo(p_891),hi(p_891)
p_908:
        db 32,194
        db 32,194
        db 48,196,26
        db 32,196
        db 196,lo(p_908),hi(p_908)
        db 32,206
        db 32,206
        db 48,208,26
        db 32,208
        db 55,210,0
        db 38,210
air_3_0:                      ; DOUCE NUIT, mélodie
        db 138,67,4,lo(ctl+2),8,lo(n_basse),192,lo(n_accord),224,lo(n_velo),22
        db 128,69
        db 129,67
        db 132,64
p_927:
        db 130,67
        db 128,69
        db 129,67
        db 132,64
        db 139,74,1,lo(ctl+2),9
        db 129,74
        db 132,71
        db 131,72
        db 129,72
        db 132,67
        db 139,69,1,lo(ctl+2),15
p_938:
        db 129,69
        db 130,72
        db 128,71
        db 129,69
        db 196,lo(p_927),hi(p_927)
        db 139,69,1,lo(ctl+2),8
        db 196,lo(p_938),hi(p_938)
        db 196,lo(p_927),hi(p_927)
        db 139,74,1,lo(ctl+2),10
        db 129,74
        db 130,77
        db 128,74
        db 129,71
        db 132,72
        db 140,76,5,lo(ctl+1),0,lo(n_ou),lo(ctl+1),lo(n_pas),174,lo(n_pas+1),0,lo(n_fin),60
        db 137,72,3,lo(ctl+2),15,lo(ctl+1),0,lo(regles),1
        db 129,67
        db 129,64
        db 130,67
        db 128,65
        db 129,62
        db 141,60,1,lo(ctl+2),11
        db 131,0
        db 192,4
air_3_1:                      ; DOUCE NUIT, basse
        db 69,50
        db 69,50
        db 69,40
        db 69,50
        db 69,36
        db 69,50
        db 69,36
        db 69,50
        db 69,40
        db 69,50
        db 69,40
        db 69,50
        db 67,0
air_3_2:                      ; DOUCE NUIT, batterie et accords
        db 49,214,206
p_986:
        db 17,238
        db 17,71
        db 17,111
        db 17,71
        db 17,238
        db 17,206
        db 197,lo(p_986),hi(p_986)
p_997:
        db 17,198
        db 17,222
        db 17,246
        db 17,71
        db 17,246
        db 17,222
        db 17,206
        db 198,lo(p_986),hi(p_986)
p_1010:
        db 17,246
        db 17,87
        db 17,111
        db 17,87
        db 17,246
        db 17,206
        db 198,lo(p_986),hi(p_986)
        db 198,lo(p_1010),hi(p_1010)
        db 197,lo(p_986),hi(p_986)
        db 199,lo(p_997),hi(p_997)
        db 198,lo(p_986),hi(p_986)
        db 17,238
        db 17,71
        db 17,198
        db 17,246
        db 17,222
        db 16,206
        db 16,238
        db 16,71
        db 16,111
        db 16,143
        db 16,167
        db 16,143
        db 16,111
        db 16,71
        db 16,238
        db 19,206
        db 17,0
air_4_0:                      ; MON BEAU SAPIN, mélodie
        db 11,7,lo(ctl+2),12,lo(n_basse),32,lo(n_accord),160,lo(n_velo),26,lo(ctl+1),40,lo(regles),1,lo(n_porte),66
        db 129,62
        db 130,195
        db 128,67
        db 131,195
        db 131,197
        db 130,199
        db 128,71
        db 132,199
        db 129,71
        db 129,69
        db 129,71
        db 131,200
        db 131,194
        db 131,197
        db 131,195
        db 129,0
        db 129,62
p_1082:
        db 128,67
        db 128,69
        db 128,67
        db 128,66
        db 131,195
        db 131,197
        db 128,71
        db 128,72
        db 128,71
        db 128,69
        db 132,199
        db 129,71
        db 128,69
        db 128,71
        db 128,72
        db 128,71
        db 131,200
        db 131,194
        db 128,69
        db 128,71
        db 128,69
        db 128,67
        db 131,195
        db 129,0
        db 137,74,1,lo(ctl+2),10
        db 129,74
        db 129,71
        db 132,204
        db 129,74
        db 129,74
        db 129,72
        db 132,200
        db 129,72
        db 129,72
        db 129,69
        db 132,202
        db 129,72
        db 129,72
        db 129,71
        db 131,199
        db 129,0
        db 137,62,1,lo(ctl+2),12
        db 216,lo(p_1082),hi(p_1082)
        db 129,79
        db 192,5
air_4_1:                      ; MON BEAU SAPIN, basse
        db 4
p_1151:
        db 69,40
        db 69,54
        db 69,44
        db 69,44
        db 196,lo(p_1151),hi(p_1151)
        db 69,40
        db 69,44
        db 69,54
        db 69,54
        db 196,lo(p_1151),hi(p_1151)
air_4_2:                      ; MON BEAU SAPIN, batterie et accords
        db 33,196
        db 33,196
        db 32,196
        db 32,196
p_1172:
        db 35,194
        db 51,198,64
        db 51,198,64
        db 195,lo(p_1172),hi(p_1172)
p_1178:
        db 35,194
        db 51,198,81
        db 51,198,26
        db 195,lo(p_1172),hi(p_1172)
        db 195,lo(p_1172),hi(p_1172)
        db 195,lo(p_1172),hi(p_1172)
        db 195,lo(p_1178),hi(p_1178)
        db 35,194
p_1194:
        db 48,196,64
        db 32,196
        db 32,196
        db 32,196
        db 196,lo(p_1194),hi(p_1194)
        db 35,194
        db 51,198,8
        db 51,198,8
p_1205:
        db 35,194
        db 51,198,26
        db 51,198,26
        db 195,lo(p_1205),hi(p_1205)
        db 195,lo(p_1172),hi(p_1172)
        db 195,lo(p_1172),hi(p_1172)
        db 195,lo(p_1172),hi(p_1172)
        db 195,lo(p_1178),hi(p_1178)
        db 35,194
        db 51,196,64
        db 51,210,64
air_5_0:                      ; DECK THE HALLS, mélodie
        db 136,169,11,lo(ctl+2),0,lo(n_basse),128,lo(n_accord),160,lo(n_velo),20,lo(ctl+5),100,lo(regles),1,lo(ctl+4),20,lo(n_ou),lo(ctl+4),lo(n_pas),44,lo(n_pas+1),0,lo(n_fin),70
        db 8,1,lo(s_gliss),80
        db 0
p_1230:
        db 129,41
        db 129,181
        db 129,41
        db 129,48
        db 129,41
        db 129,181
        db 129,41
        db 129,41
        db 129,181
        db 129,41
        db 129,41
        db 129,48
        db 129,181
        db 129,41
        db 129,179
        db 129,169
        db 207,lo(p_1230),hi(p_1230)
        db 137,169,5,lo(ctl+4),40,lo(n_ou),lo(ctl+4),lo(n_pas),13,lo(n_pas+1),0,lo(n_fin),100
        db 208,lo(p_1230),hi(p_1230)
        db 207,lo(p_1230),hi(p_1230)
p_1293:
        db 129,164
p_1294:
        db 129,36
        db 129,176
        db 129,36
        db 129,43
        db 129,36
        db 129,176
        db 129,36
        db 129,36
        db 129,176
        db 129,36
        db 129,36
        db 129,43
        db 129,176
        db 129,36
        db 129,174
        db 129,169
        db 208,lo(p_1230),hi(p_1230)
        db 208,lo(p_1230),hi(p_1230)
        db 207,lo(p_1230),hi(p_1230)
        db 209,lo(p_1293),hi(p_1293)
        db 207,lo(p_1230),hi(p_1230)
        db 137,164,4,lo(n_ou),lo(ctl+4),lo(n_pas),215,lo(n_pas+1),255,lo(n_fin),30
        db 208,lo(p_1294),hi(p_1294)
        db 208,lo(p_1230),hi(p_1230)
        db 207,lo(p_1230),hi(p_1230)
        db 208,lo(p_1293),hi(p_1293)
        db 137,169,5,lo(ctl+4),50,lo(n_ou),lo(ctl+4),lo(n_pas),34,lo(n_pas+1),0,lo(n_fin),127
        db 208,lo(p_1230),hi(p_1230)
        db 207,lo(p_1230),hi(p_1230)
        db 209,lo(p_1293),hi(p_1293)
        db 207,lo(p_1230),hi(p_1230)
        db 192,6
air_5_1:                      ; DECK THE HALLS, basse
        db 7
p_1519:
        db 69,122
        db 66,118
        db 68,116
        db 68,112
        db 68,108
        db 68,112
        db 68,116
        db 68,108
        db 66,112
        db 66,116
        db 66,118
        db 66,112
        db 69,116
        db 66,112
        db 68,108
        db 68,106
        db 70,108
        db 209,lo(p_1519),hi(p_1519)
        db 69,112
        db 66,116
        db 68,118
        db 68,112
        db 69,116
        db 66,118
        db 68,122
        db 68,112
        db 66,116
        db 66,120
        db 68,122
        db 66,126
        db 66,130
        db 68,132
        db 68,130
        db 68,126
        db 70,122
        db 209,lo(p_1519),hi(p_1519)
air_5_2:                      ; DECK THE HALLS, batterie et accords
p_1588:
        db 35,194
        db 33,200
        db 35,194
        db 33,200
        db 196,lo(p_1588),hi(p_1588)
        db 196,lo(p_1588),hi(p_1588)
p_1600:
        db 33,196
        db 33,196
        db 33,196
        db 33,196
        db 196,lo(p_1600),hi(p_1600)
p_1608:
        db 34,194
        db 49,198,48
p_1610:
        db 33,200
        db 34,196
        db 33,198
        db 33,200
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 34,194
        db 49,198,10
        db 196,lo(p_1610),hi(p_1610)
        db 34,194
        db 49,198,10
        db 196,lo(p_1610),hi(p_1610)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 34,194
        db 49,198,10
        db 196,lo(p_1610),hi(p_1610)
        db 34,194
        db 49,198,10
        db 196,lo(p_1610),hi(p_1610)
        db 198,lo(p_1608),hi(p_1608)
        db 34,194
        db 49,196,48
        db 196,lo(p_1600),hi(p_1600)
        db 33,196
        db 34,210
        db 49,198,10
        db 196,lo(p_1610),hi(p_1610)
        db 34,194
        db 49,198,10
        db 196,lo(p_1610),hi(p_1610)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 34,194
        db 49,198,10
        db 196,lo(p_1610),hi(p_1610)
        db 33,196
        db 33,196
        db 49,196,10
        db 33,196
        db 33,206
        db 33,206
        db 33,208
        db 33,208
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 198,lo(p_1608),hi(p_1608)
        db 34,194
        db 49,198,10
        db 196,lo(p_1610),hi(p_1610)
        db 34,194
        db 49,198,10
        db 196,lo(p_1610),hi(p_1610)
        db 34,194
        db 49,194,48
        db 33,200
        db 34,196
        db 33,196
        db 33,200
        db 33,196
        db 33,196
        db 49,196,48
        db 196,lo(p_1600),hi(p_1600)
        db 33,196
air_6_0:                      ; WE WISH YOU A MERRY CHRISTMAS, mélodie
        db 10,5,lo(ctl+2),6,lo(n_basse),64,lo(n_accord),160,lo(n_velo),26,lo(n_porte),117
        db 130,62
        db 130,67
        db 129,67
        db 129,69
        db 129,67
        db 129,66
        db 130,64
        db 130,64
        db 130,64
        db 130,69
        db 129,69
        db 129,71
        db 129,69
        db 129,67
        db 130,66
        db 130,62
        db 130,62
        db 130,71
        db 129,71
        db 129,72
        db 129,71
        db 129,69
        db 130,67
        db 130,64
        db 129,62
        db 129,62
        db 130,64
        db 130,69
        db 130,66
        db 131,195
        db 130,62
        db 138,67,4,lo(ctl+2),14,lo(n_basse),128,lo(n_accord),160,lo(n_porte),83
p_1839:
        db 130,67
        db 130,67
        db 130,62
        db 130,62
        db 130,62
        db 130,69
        db 130,69
        db 130,69
        db 130,62
        db 130,62
        db 130,62
        db 130,67
        db 197,lo(p_1839),hi(p_1839)
        db 130,60
        db 130,62
        db 130,62
        db 130,67
        db 130,67
        db 138,192,1,lo(ctl+2),4
        db 138,197,1,lo(n_basse),64
        db 129,69
        db 129,71
        db 129,69
        db 129,68
        db 130,194
        db 130,194
        db 130,194
        db 130,199
        db 129,71
        db 129,73
        db 129,71
        db 129,69
        db 130,196
        db 130,192
        db 130,192
        db 130,201
        db 129,73
        db 129,74
        db 129,73
        db 129,71
        db 130,197
        db 130,194
        db 129,64
        db 129,64
        db 130,194
        db 130,199
        db 130,196
        db 192,7
air_6_1:                      ; WE WISH YOU A MERRY CHRISTMAS, basse
        db 3
        db 67,40
        db 66,30
        db 67,26
        db 66,40
p_1896:
        db 67,44
        db 66,34
        db 67,30
        db 66,44
        db 67,48
        db 66,38
        db 67,34
        db 66,48
        db 66,26
        db 66,26
        db 66,30
        db 67,40
        db 66,30
        db 66,112
        db 66,112
        db 66,112
        db 67,110
        db 66,110
        db 66,112
        db 66,110
        db 66,106
        db 67,102
        db 66,116
        db 66,120
        db 65,116
        db 65,116
        db 66,112
        db 66,126
        db 66,102
        db 65,102
        db 65,102
        db 66,106
        db 66,116
        db 66,110
        db 67,112
        db 66,0
        db 200,lo(p_1896),hi(p_1896)
        db 67,28
        db 66,42
        db 67,38
        db 66,28
        db 66,30
        db 66,30
        db 66,34
air_6_2:                      ; WE WISH YOU A MERRY CHRISTMAS, batterie et accords
        db 34,210
        db 196,lo(p_362),hi(p_362)
        db 33,194
        db 49,198,64
        db 33,196
        db 49,198,64
        db 33,196
        db 48,198,64
p_1959:
        db 32,198
        db 33,194
        db 49,198,8
        db 33,196
        db 49,198,8
        db 33,196
        db 48,198,8
        db 32,198
        db 33,194
        db 49,198,82
        db 33,196
        db 49,198,82
        db 33,196
        db 48,198,82
        db 32,198
        db 33,194
        db 196,lo(p_891),hi(p_891)
p_1979:
        db 48,198,26
p_1980:
        db 32,198
        db 33,194
        db 49,198,98
        db 33,196
        db 49,198,98
        db 33,196
        db 48,198,98
        db 32,198
        db 33,194
        db 49,198,41
        db 33,196
        db 49,198,41
        db 33,196
        db 48,198,41
        db 198,lo(p_1959),hi(p_1959)
        db 195,lo(p_1979),hi(p_1979)
        db 49,198,64
        db 33,196
        db 48,196,64
        db 32,196
        db 32,206
        db 32,206
        db 48,208,64
        db 32,208
p_2011:
        db 33,194
        db 33,202
        db 33,196
        db 33,202
        db 33,196
        db 33,202
        db 198,lo(p_2011),hi(p_2011)
        db 198,lo(p_2011),hi(p_2011)
        db 198,lo(p_2011),hi(p_2011)
        db 198,lo(p_2011),hi(p_2011)
        db 198,lo(p_2011),hi(p_2011)
        db 198,lo(p_2011),hi(p_2011)
        db 33,194
        db 33,196
        db 196,lo(p_362),hi(p_362)
        db 196,lo(p_292),hi(p_292)
        db 33,210
        db 49,198,80
        db 33,196
        db 49,198,80
        db 33,196
        db 48,198,80
        db 32,198
        db 33,194
        db 49,198,24
        db 33,196
        db 49,198,24
        db 33,196
        db 48,198,24
        db 201,lo(p_1980),hi(p_1980)
        db 49,198,42
        db 33,196
        db 49,198,42
        db 33,196
        db 48,198,42
        db 32,198
        db 33,210
        db 49,198,18
        db 33,196
        db 49,198,18
        db 33,196
        db 48,198,18
        db 32,198
        db 33,194
        db 49,198,57
        db 33,196
        db 49,198,57
        db 33,196
        db 48,198,57
        db 32,198
        db 200,lo(p_856),hi(p_856)
        db 48,196,42
        db 32,196
air_7_0:                      ; JOYEUX NOEL !, mélodie
        db 142,69,5,lo(ctl+2),14,lo(n_basse),96,lo(n_accord),192,lo(n_velo),31,lo(n_porte),0
        db 133,0
        db 130,69
        db 130,0
        db 130,69
        db 131,0
        db 1
        db 194,lo(p_44),hi(p_44)
        db 139,178,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),10,lo(n_pas+1),254,lo(n_fin),100
        db 130,0
        db 139,176,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),10,lo(n_pas+1),254,lo(n_fin),100
        db 130,0
        db 141,171,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),53,lo(n_pas+1),254,lo(n_fin),70
        db 0
        db 129,0
        db 9,2,lo(ctl),128,lo(ctl+2),13
        db 130,69
        db 130,73
        db 130,76
        db 130,81
        db 133,85
        db 5
        db 133,0
        db 4
        db 192,0
air_7_1:                      ; JOYEUX NOEL !, basse
        db 70,44
        db 69,0
        db 66,44
        db 66,0
        db 66,44
        db 71,0
        db 6
air_7_2:                      ; JOYEUX NOEL !, batterie et accords
        db 54,210,80
        db 50,196,0
        db 34,196
        db 34,196
        db 34,196
        db 34,194
        db 2
        db 34,194
        db 2
        db 35,210
        db 0
        db 36,212
        db 36,212
        db 38,212
        db 38,214
        db 2
        db 0
durees_0: dw 365,729,1094,1823,2188,3281,4375,15312
durees_1: dw 586,1172,2344,3516,4688,5273,7031,9375
durees_2: dw 625,1250,1875,2500,3125,5000,7500,15000
durees_3: dw 1484,2969,4453,5938,8906,17812
durees_4: dw 609,1219,1828,2438,3656,7312
durees_5: dw 270,809,1617,2426,3234,4852,6469,25875
durees_6: dw 570,1141,2281,4562
durees_7: dw 286,573,859,2005,2865,3438,10312,20339
airs:     dw durees_0,air_0_0,air_0_1,air_0_2,durees_1,air_1_0,air_1_1,air_1_2,durees_2,air_2_0,air_2_1,air_2_2,durees_3,air_3_0,air_3_1,air_3_2,durees_4,air_4_0,air_4_1,air_4_2,durees_5,air_5_0,air_5_1,air_5_2,durees_6,air_6_0,air_6_1,air_6_2,durees_7,air_7_0,air_7_1,air_7_2
d_defauts: db lo(ctl),128,lo(ctl+1),0,lo(ctl+4),64,lo(ctl+5),64,lo(regles),1,lo(n_velo),22,lo(n_basse),96,lo(n_accord),160,lo(n_pas),0,lo(n_pas+1),0,lo(n_porte),0
m_noel_fin:
        assert $ <= #8000
        org #9500
m_haut:
m_reglages:
        ld a,(ctl+8)
        or a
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
        ld a,(ctl+1)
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
        ld a,(s_vib)
        add a,b
        ld b,63
        ex af,af'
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
        ex af,af'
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
        sra a
        ld hl,s_q
        add a,(hl)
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
        and #E0
        ld l,a
        ld a,(demi)
        neg
        and #30
        or h
        ld h,a
        ds 3
        exx
m_h7:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld (reson_p),hl
        ld a,(ctl+3)
        cpl
        and 127
        srl a
        srl a
        ld (att_vol),a
        ret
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
m_h8:
        ld l,(hl)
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
m_h9:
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
m_h10:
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
        ds 38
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
        ds 6
        call m_reglages
        ex af,af'
        exx
        ld a,e
        add a,q_0
        ld e,a
        exx
        ex af,af'
        jp m_x8
m_x7:
        ld a,b
        and #60
        ld hl,coup
        ld e,(hl)
        ld (hl),a
        xor e
        ld e,a
        ld a,b
        and 128
        ld (porte),a
        jp z,m_x9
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
        ld a,e
        or a
        jp z,m_x10
        ld a,c
        ld (note),a
        ld a,b
        and 31
        ld (velo),a
        ld a,1
        ld (neuve),a
        ex af,af'
        exx
        ld a,e
        add a,q_1
        ld e,a
        exx
        ex af,af'
        ds 8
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
m_x10:
        ex af,af'
        exx
        ld a,e
        add a,q_2
        ld e,a
        exx
        ex af,af'
        ds 26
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
m_x9:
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
        ex af,af'
        exx
        ld a,e
        add a,q_3
        ld e,a
        exx
        ex af,af'
        ds 30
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
        ds 33
m_x8:
        ds 5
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
        ex af,af'
        exx
        ld a,e
        add a,q_recu
        ld e,a
        exx
        ex af,af'
        ds 30
        ex af,af'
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
        ex af,af'
        ds 8
        jp m_ctl
m_rate:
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
        ld a,(m_masque+1)
        or a
        jp z,m_x11
        ld a,1
        ld (rate),a
        ld hl,echecs
        inc (hl)
        ld a,(hl)
        cp 20
        jr c,m_x12
        xor a
        ld (lien_ok),a
        ld (hl),a
        jr m_x13
m_x12:
        ds 9
m_x13:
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
        ex af,af'
        exx
        ld a,e
        add a,q_4
        ld e,a
        exx
        ex af,af'
        ds 30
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
        ds 7
m_x11:
        ex af,af'
        exx
        ld a,e
        add a,q_rate
        ld e,a
        exx
        ex af,af'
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
        ds 38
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
        ds 8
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
        out (c),c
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
        ld a,(regles)
        or a
        jp z,m_x15
        xor a
        ld (regles),a
        ds 26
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
        ds 6
        call m_reglages
        ex af,af'
        exx
        ld a,e
        add a,q_7
        ld e,a
        exx
        ex af,af'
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
        ds 7
m_x15:
        ld a,(ctl+2)
        and #0F
        ld hl,son
        cp (hl)
        jp z,m_x16
        ld (hl),a
        ld h,a
        ld l,0
        srl h
        rr l
        srl h
        rr l
        ld de,#9100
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
        add hl,de
        ld de,s_banque
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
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
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        ds 3
        ex af,af'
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
        ex af,af'
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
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
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        ds 3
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
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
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
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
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
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
        ldi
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
        ldi
        ld a,(s_banque)
        ld (m_bk+1),a
        ld a,(s_forme)
        add a,#38
        ld (m_fo1+1),a
        ld (m_fo2+1),a
        ld (m_fo3+1),a
        ld (m_fo4+1),a
        ld a,(s_type)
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
        ld (m_type),a
        ld a,(s_lfof)
        add a,#46
        ld (m_lfo+1),a
        ds 24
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
        ds 6
        call m_reglages
        ld a,(s_brp)
        ld d,a
m_brp:
        ld c,6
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
        ds 38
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
        ds 25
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
        ld a,(s_coupe)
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
        srl b
        ld hl,(reson_p)
        ld a,l
        add a,b
        ld l,a
        ds 2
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
        ld a,(hl)
        ld (m_flq+1),a
        ld a,(porte)
        or a
        jr z,m_x18
        ld a,1
        ld (neuve),a
        jr m_x19
m_x18:
        ds 8
m_x19:
        ex af,af'
        exx
        ld a,e
        add a,q_8
        ld e,a
        exx
        ex af,af'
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
        ds 21
m_x16:
        ld a,(neuve)
        or a
        jp z,m_x20
        xor a
        ld (neuve),a
        ld (muet),a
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
        ld (mod_x),a
        inc a
        ld (etape),a
        ld a,8
        ld (premiere),a
        ld a,10
        ld (dcad),a
        ld a,(note)
        ld (v_note),a
        ld hl,s_transp
        add a,(hl)
        ld l,a
        ld h,#4D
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
        ld (nf),a
        add a,a
        ld d,a
        ld e,0
        ld (cible),de
        cp 100
        ld hl,#4000
        ld bc,#8246
        ld a,1
        jr c,m_x21
        ld hl,#4C10
        ld bc,#C05E
        ld a,0
        jr m_x22
m_x21:
        ds 10
m_x22:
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
        ld bc,(bornes)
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
        ld a,(e1_et)
        dec a
        cp 2
        sbc a,a
        ld (liee),a
        ld hl,s_gliss
        and (hl)
        ld hl,(haut)
        jr nz,m_x23
        ld h,d
        ld l,e
        jr m_x24
m_x23:
        ds 4
m_x24:
        ld a,h
        cp c
        jr nc,m_x25
        ld h,c
        ld l,0
        jr m_x26
m_x25:
        ds 5
m_x26:
        ds 1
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
        ld a,h
        cp b
        jr c,m_x27
        ld h,b
        ld l,0
        jr m_x28
m_x27:
        ds 5
m_x28:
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
        ld a,b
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
        sub e
        ld l,a
        ld a,b
        sub (hl)
        ld b,a
        ds 1
        ex af,af'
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
        ex af,af'
        ld hl,s_abase
        add a,(hl)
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
        ld b,(hl)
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
        ld a,b
        sub (hl)
        add a,c
        ld hl,s_coupe
        add a,(hl)
        ds 1
        ex af,af'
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
        ex af,af'
        ld (coupe_n),a
        ld a,(liee)
        ld hl,s_legato
        and (hl)
        jp nz,m_x29
        ld a,(e1_et)
        or a
        ld a,(e1_att)
        jr nz,m_x30
        ld a,64
        jr m_x31
m_x30:
        ds 4
m_x31:
        ld l,a
        ld h,#4C
        ld h,(hl)
        ld l,0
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
        ld (e1_ph),hl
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
        ld a,(s_att)
        ds 1
        ex af,af'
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
        ex af,af'
        add a,32
        sub b
        ld b,33
        cp b
        jr nc,m_x32
        ld a,b
m_x32:
        ld (e1_vit),a
        ld a,(s_att2)
        ld (e2_vit),a
        ld a,(e2)
        sub 63
        ld (e2_ecart),a
        ld a,63
        ld (e2_cible),a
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
        ld hl,0
        ld (e2_ph),hl
        ld (br_ph),hl
        ld (f_ph),hl
        ld a,(s_lforet)
        or a
        jr z,m_x33
        ld (l_ph),hl
        jr m_x34
m_x33:
        ds 7
m_x34:
        ld a,(s_derive)
        or a
        ds 1
        ex af,af'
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
        ex af,af'
        jr nz,m_x35
        ld (derive),hl
        jr m_x36
m_x35:
        ds 7
m_x36:
        ex af,af'
        exx
        ld a,e
        add a,q_9
        ld e,a
        exx
        ex af,af'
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
        ds 38
        ex af,af'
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
        ex af,af'
        ds 16
m_x29:
        ex af,af'
        exx
        ld a,e
        add a,q_10
        ld e,a
        exx
        ex af,af'
        ds 14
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
        ds 29
m_x20:
        ld a,(porte)
        or a
        jp nz,m_x37
        ds 2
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
        ld a,(e1_et)
        dec a
        cp 2
        jp nc,m_x38
        ld a,3
        ld (e1_et),a
        ld a,#44
        ld (m_e1+1),a
        ld a,(e1_att)
        add a,a
        add a,a
        ld h,a
        ld l,0
        ld (e1_ph),hl
        ld a,64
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
        ld (e1_max),a
        ld a,(ctl+7)
        srl a
        ld b,a
        ld a,(s_rel)
        add a,32
        sub b
        ld b,33
        cp b
        jr nc,m_x39
        ld a,b
m_x39:
        ld (e1_vit),a
        ld a,(e2)
        ld (e2_ecart),a
        xor a
        ds 1
        ex af,af'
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
        ex af,af'
        ld (e2_cible),a
        ld l,a
        ld h,a
        ld (e2_ph),hl
        ld a,2
        ld (e2_et),a
        ld a,(s_rel2)
        ld (e2_vit),a
        ex af,af'
        exx
        ld a,e
        add a,q_11
        ld e,a
        exx
        ex af,af'
        ds 5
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
        ex af,af'
        ds 9
m_x38:
        ex af,af'
        exx
        ld a,e
        add a,q_12
        ld e,a
        exx
        ex af,af'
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
        ds 37
m_x37:
        ds 2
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
        ld a,(e1_et)
        or a
        jp nz,m_x40
        ld a,(muet)
        or a
        ds 26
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
        ex af,af'
        ds 8
        jp nz,m_ecran
        ex af,af'
        exx
        ld a,e
        add a,q_13
        ld e,a
        exx
        ex af,af'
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
        ex af,af'
        ds 7
m_x40:
        jp m_vie

m_quitter:                      ; ESC : silence, puis le CPC redémarre
        ld sp,#C000
        ld hl,qu_puce
qu_1:   ld a,(hl)
        inc hl
        cp #FF
        jr z,qu_2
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
        jr qu_1
qu_2:   ld bc,#7FC0             ; la mémoire normale, puis la ROM du bas
        out (c),c
        ld bc,#7F89
        out (c),c
        jp 0
qu_puce: db 7,#3F, 8,0, 9,0, 10,0, #FF

m_noel:
        ld bc,#7FC0
        out (c),c
        jp d_ecran
m_milieu:
        ld sp,#C000
        ld bc,#7FC0
        out (c),c
        jp d_milieu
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
        ex (sp),hl
        xor a
        ex af,af'
        exx
m_h86:
        ld l,(hl)
        inc h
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
m_h87:
        ld l,(hl)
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
m_h88:
        ld l,(hl)
        inc h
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
m_h89:
        ld l,(hl)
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
m_h90:
        ld l,(hl)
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
m_h91:
        ld l,(hl)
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
m_h92:
        ld l,(hl)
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
        pop hl
        ld (hl),#F0
        set 3,h
        ld (hl),#F0
        ld sp,#C000
        ds 24
        ex af,af'
        exx
m_h93:
        ld l,(hl)
        inc h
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
m_j_s0:
        ld de,#AE90
        ld bc,#C42E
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
        ld sp,#ADA0
        ld ix,#A601
        jp m_trace
m_j_s1:
        ld de,#AE9C
        ld bc,#C43A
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
        ld sp,#ADB8
        ld ix,#A601
        jp m_trace
m_j_s2:
        ld de,#AEA8
        ld bc,#C446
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
        ld sp,#ADD0
        ld ix,#A601
        jp m_trace
m_j_s3:
        ld de,#AEB4
        ld bc,#C452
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
        ld sp,#ADE8
        ld ix,#A601
        jp m_trace
m_j_photo:
        ld a,(m_debj)
        ld h,a
        ld l,0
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
        add hl,de
        ld c,h
        ld a,(bc)
        ds 2
        ex af,af'
        exx
m_h94:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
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
        ld a,(bc)
        ld (ix+4),a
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
        ld (ix+5),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+6),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+7),a
        add hl,de
        ld c,h
        ds 1
        ex af,af'
        exx
m_h95:
        ld l,(hl)
        inc h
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
        ld (ix+8),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+9),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+10),a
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
        ld a,(bc)
        ld (ix+14),a
        ex af,af'
        exx
m_h96:
        ld l,(hl)
        inc h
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
        ld (ix+15),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+16),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+17),a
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
        ld (ix+18),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+19),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+20),a
        add hl,de
        ld c,h
        ld a,(bc)
        ds 3
        ex af,af'
        exx
m_h97:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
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
        ld a,(bc)
        ld (ix+24),a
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
        ld (ix+25),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+26),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+27),a
        add hl,de
        ld c,h
        ds 1
        ex af,af'
        exx
m_h98:
        ld l,(hl)
        inc h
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
        ld (ix+28),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+29),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+30),a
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
        ld a,(bc)
        ld (ix+34),a
        ex af,af'
        exx
m_h99:
        ld l,(hl)
        inc h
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
        ld (ix+35),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+36),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+37),a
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
        ld (ix+38),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+39),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+40),a
        add hl,de
        ld c,h
        ld a,(bc)
        ds 3
        ex af,af'
        exx
m_h100:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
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
        ld a,(bc)
        ld (ix+44),a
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
        ld (ix+45),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+46),a
        add hl,de
        ld c,h
        ld a,(bc)
        ld (ix+47),a
        add hl,de
        ds 2
        ex af,af'
        exx
m_h101:
        ld l,(hl)
        inc h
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
m_j_f0:
        ld hl,dcad
        ld a,(m_fl2+1)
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
        sub #40
        sub (hl)
        jr nc,m_x148
        xor a
m_x148:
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
        jr nz,m_x149
        xor a
        ld e,a
        jr m_x150
m_x149:
        ds 4
m_x150:
        ld d,a
        and 2
        ex af,af'
        exx
m_h102:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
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
        jp nz,m_x151
        ld hl,tache
        inc (hl)
        inc (hl)
        ld a,(lien_ok)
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
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        cpl
        and e
        jp z,m_x152
        ds 25
        ex af,af'
        exx
m_h103:
        ld l,(hl)
        inc h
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
m_x152:
        ds 19
        jp m_j_suite
m_x151:
        ld (aff_f),de
        ld bc,#C29D
        ld sp,#AD60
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
        ld ix,#A602
        ds 3
        jp m_trace
m_j_f1:
        ld de,(aff_f)
        ld a,e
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
        add a,24
        ld e,a
        ld bc,#C2A9
        ld sp,#AD78
        ld ix,#A602
        ds 25
        ex af,af'
        exx
m_h104:
        ld l,(hl)
        inc h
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
        ds 7
        jp m_trace
m_j_a0:
        ld a,(m_fa1+1)
        ld d,a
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
        ld a,(m_bk+1)
        ld e,a
        ld hl,(aff_a)
        or a
        sbc hl,de
        jp nz,m_x153
        ld hl,tache
        inc (hl)
        inc (hl)
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        ex af,af'
        exx
m_h105:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        cpl
        and e
        jp z,m_x154
        ds 31
        jp m_echange
m_x154:
        ds 33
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
        ds 32
        jp m_j_suite
m_x153:
        ld (aff_a),de
        ld b,#7F
        ld c,e
        out (c),c
        ld e,0
        ld bc,#C10D
        ld sp,#AD00
        ex af,af'
        exx
m_h106:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld ix,#A40B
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
        ds 7
        jp m_trace
m_j_a1:
        ld de,(aff_a)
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
        ld e,132
        ld bc,#C119
        ld sp,#AD18
        ld ix,#A40B
        ds 21
        ex af,af'
        exx
m_h107:
        ld l,(hl)
        inc h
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
        ds 7
        jp m_trace
m_j_b0:
        ld a,(m_fb1+1)
        ld d,a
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
        ld a,(m_bk+1)
        ld e,a
        ld hl,(aff_b)
        or a
        sbc hl,de
        jp nz,m_x155
        ld hl,tache
        inc (hl)
        inc (hl)
        ld a,(lien_ok)
        rrca
        rrca
        ld e,a
        ld a,#F5
        in a,(#FF)
        ex af,af'
        exx
m_h108:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        cpl
        and e
        jp z,m_x156
        ds 31
        jp m_echange
m_x156:
        ds 33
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
        ds 32
        jp m_j_suite
m_x155:
        ld (aff_b),de
        ld b,#7F
        ld c,e
        out (c),c
        ld e,0
        ld bc,#C127
        ld sp,#AD30
        ex af,af'
        exx
m_h109:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        ld ix,#A40B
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
        ds 7
        jp m_trace
m_j_b1:
        ld de,(aff_b)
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
        ld e,132
        ld bc,#C133
        ld sp,#AD48
        ld ix,#A40B
        ds 21
        ex af,af'
        exx
m_h110:
        ld l,(hl)
        inc h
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
        ds 7
        jp m_trace
m_fin_courbes:
        assert $ <= #BF00
