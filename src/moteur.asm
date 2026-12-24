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
q_51     equ 1
q_52     equ 1
q_53     equ 1
q_54     equ 2
q_55     equ 2
q_56     equ 1
q_57     equ 1
q_58     equ 1
q_59     equ 0
q_60     equ 0
q_61     equ 1
q_62     equ 1
q_63     equ 1
q_64     equ 7
q_d_temps equ 6
q_d_voix equ 4
q_67     equ 5
q_68     equ 5
q_69     equ 3
q_70     equ 1
q_71     equ 1
q_j_clavier equ 6
q_j_neige equ 15
q_74     equ 1
q_j_onde equ 12
q_76     equ 1
q_j_texte equ 4
q_78     equ 1
q_j_nom  equ 3
q_80     equ 1
q_81     equ 2
q_82     equ 1
q_83     equ 7
q_j_traineau equ 3
q_85     equ 1
q_j_decor equ 11
q_87     equ 1
q_88     equ 1
q_89     equ 0
q_90     equ 0
q_91     equ 1
q_92     equ 1
q_93     equ 1
q_94     equ 0
q_j_rythme equ 7
q_96     equ 9
q_j_bras equ 3
q_j_reprend equ 3
q_perdu1 equ 20
q_perdu2 equ 25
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
        ds 11
m_x45:
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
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
        inc e
        exx
        ex af,af'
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
        ds 3
m_x50:
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        ds 30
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
        inc e
        exx
        ex af,af'
        ds 3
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
        inc e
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
        inc e
        exx
        ex af,af'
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
        inc e
        exx
        ex af,af'
        ld a,#7E
        ds 3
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
        inc e
        inc e
        exx
        ex af,af'
        ds 20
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
m_x101:
        ex af,af'
        exx
        ld a,e
        add a,q_27
        ld e,a
        exx
        ex af,af'
m_x99:
        ds 19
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
        ld a,ixl
        srl a
        ld hl,m_fe+1
        add a,(hl)
        add a,q_perdu1-q_perdu2+130
        ld e,a
        ds 22
m_ja1:
        jp m_echange
m_alarme2:
        ds 3
m_ja2:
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
        cp #86
        jp z,m_lancer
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
        ex af,af'
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ex af,af'
        cp #82
        jp nc,m_x129
        add a,a
        dec a
        ld hl,ctl+2
        add a,(hl)
        and 15
        ld (hl),a
        ds 22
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
        ex af,af'
        exx
        ld l,(hl)
        inc h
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
m_x129:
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
        ds 1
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
page_17:   ; ^GOOD TIDINGS WE BRING|_TO YOU AND YOUR KIN
        db 97,64,7,15,15,4,0,20,9,4,9,14,7,19,0,23,5,0,2,18,9,14,7,101,66,20,15,0,25,15,21,0,1,14,4,0,25,15,21,18,0,11,9,14,127,119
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
horloge:  dw 0                  ; le temps, par pas de 128 µs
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

v_page:   db 0                  ; ce que la partition demande à l'image : une page de texte,
v_pal:    db 0                  ;   une palette,
v_choc:   db 0                  ;   l'effet d'une frappe,
v_ho:     db 0                  ;   les rires (1, 2),
v_rideau: db 25                 ;   les rangées visibles,
v_traineau: db 0                ;   le traîneau
        assert $ <= #2000
        org #4000
; --- la démo de Noël : tables, programme, partition, images (tools/gen_noel.py) ---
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
initial:  db lo(piste),lo(pistes),lo(piste+1),hi(pistes),lo(pistes+2),lo(vers_air),lo(pistes+3),hi(vers_air),lo(vers_air),192,lo(a_faire),lo(travaux),lo(a_faire+1),hi(travaux),lo(b_vol),255,lo(a_vol),255,lo(rid_n),1,lo(ne_ici),112,lo(no_vu),255,lo(tx_p+8),64,lo(tx_m+8),64,#FF
        assert $ <= #4200
        org #4200
        db #E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#E4,#E6,#E4,#E6,#E4,#E6,#D4,#E6,#D4,#96,#F4,#96,#D4,#96,#C4,#46,#E4,#F6,#F3,#F6,#C3,#A6,#C3
        org #4220
travaux:  dw j_clavier,j_neige,j_onde,j_texte,j_neige,j_onde,j_nom,j_traineau,j_neige,j_onde,j_texte,j_neige,j_traineau,j_decor
        assert $ <= #4240
        org #4240
        db #C0,#C0,#C0,#42,#81,#C0,#81,#42,#42,#C0,#42,#42,#03,#C0,#03,#42,#C0,#C0,#C0,#E8,#D4,#C0,#D4,#E8,#E8,#C0,#E8,#E8,#FC,#C0,#FC,#E8
        db #C0,#C0,#C0,#48,#84,#C0,#84,#48,#48,#C0,#48,#48,#0C,#C0,#0C,#48,#40,#5A,#75,#41,#5C,#77,#43,#5E,#79,#45,#60,#7B,#47,#62,#7D,#49
        db #64,#7F,#4B,#66,#81,#4D,#68,#83,#4F,#6A,#8C,#57,#6C,#8E,#59,#74,#5C,#4C,#4E,#4A,#4B,#00,#30,#29,#30,#01,#30,#28,#30,#27
        org #429E
echanges:
        dw noel : db 1
        dw m_porte+0 : db #C3
        dw m_porte+1 : db lo(m_noel)
        dw m_porte+2 : db hi(m_noel)
        dw m_mil+0 : db #C3
        dw m_mil+1 : db lo(m_milieu)
        dw m_mil+2 : db hi(m_milieu)
        dw m_ja1+1 : db lo(m_perdu)
        dw m_ja1+2 : db hi(m_perdu)
        dw m_ja2+1 : db lo(m_perdu)
        dw m_ja2+2 : db hi(m_perdu)
        dw m_puce : db #AF
        dw m_brp+1 : db 11
        dw m_lent+1 : db 2
liste_frappe: dw j_rythme,j_bras,j_bras,j_bras,j_bras,j_bras,j_bras,j_bras,j_bras
liste_fin: dw j_reprend
        assert $ <= #42E0
        org #42E0
        db #E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4,#E6,#F4
        org #4300
        db #44,#54,#4B,#4C,#5C,#47,#56,#52,#4A,#5F,#5B,#4F,#54,#55,#54,#40,#57,#54,#4B,#4C,#5C,#47,#56,#52,#4A,#5B,#4A,#4C,#54,#53,#54,#40
        db #44,#54,#4B,#4C,#5C,#47,#56,#52,#4A,#5F,#43,#45,#54,#55,#54,#40,#54,#54,#4B,#4D,#58,#4F,#46,#42,#53,#5D,#52,#4D,#54,#58,#54,#44
        db #58,#54,#4B,#45,#44,#43,#5D,#5A,#4A,#4D,#53,#4A,#54,#5D,#54,#46,#44,#54,#43,#4C,#5C,#47,#56,#5A,#4A,#4E,#4A,#4E,#54,#55,#54,#5E
        db #58,#54,#4B,#4C,#5C,#47,#56,#52,#4A,#4F,#4A,#53,#54,#5D,#54,#40,#5D,#54,#4B,#4C,#5C,#47,#56,#52,#4A,#53,#5A,#4D,#54,#4D,#54,#58
        db #46,#54,#4B,#4C,#5C,#47,#56,#52,#4A,#53,#43,#4D,#54,#42,#54,#40,#5C,#54,#4B,#4C,#58,#47,#56,#52,#4A,#43,#4A,#4B,#54,#4C,#54,#5E
        db #51,#C1,#A1,#C1,#5E,#C2,#0E,#C2,#A1,#C1,#F1,#C1,#0E,#C2,#BE,#C1,#F1,#C1,#41,#C2,#BE,#C1,#6E,#C1,#41,#C2,#91,#C2,#6E,#C1,#D2,#C7
        db #6E,#C1,#BE,#C1,#41,#C2,#F1,#C1,#BE,#C1,#0E,#C2,#F1,#C1,#A1,#C1,#0E,#C2,#5E,#C2,#A1,#C1,#51,#C1,#5E,#C2,#AE,#C2,#51,#C1,#D2,#C7
        org #43E0
puce_page: db 8,0, 9,0, 10,0, 11,1, 12,0, 13,0, 7
puce_7:   db 0,#FF
          db 1,40, 2,46, 6,25, 12,#30, 13,0     ; le contrôleur vidéo, comme au départ
encres_synthe: db #44,#4A,#53,#4B,#44
        assert $ <= #4400
        org #4400
        org #4400
        db #A0,#50,#D8,#00,#00,#00,#00,#00,#50,#A0,#A0,#F0,#50,#50,#50,#A0,#00,#00,#00,#F0,#F0,#F0,#00,#00,#00,#00,#00,#01,#A0,#A0,#A0,#50
        db #00,#00,#00,#01,#00,#00,#00,#00,#A0,#50,#D8,#00,#00,#00,#00,#50,#50,#A0,#A0,#F0,#F0,#F0,#A0,#00,#00,#00,#00,#F0,#F0,#F0,#50,#00
        db #00,#00,#00,#01,#00,#00,#00,#A0,#00,#00,#00,#01,#00,#00,#00,#00,#00,#00,#10,#10,#00,#00,#00,#03,#00,#00,#00,#00,#30,#CC,#64,#03
        db #44,#8C,#46,#CC,#CC,#CC,#CC,#03,#88,#09,#89,#46,#CC,#CC,#CC,#03,#00,#00,#00,#02,#88,#CC,#10,#03,#00,#00,#00,#20,#20,#20,#00,#02
        db #00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00,#00

; --- l'état de la démo -----------------------------------------------------------------
etat:
prochain: dw 0                  ; l'instant de la prochaine étape
piste:    dw 0                  ; la piste qui la contient
pistes:   dw 0,0                ; mélodie, basse, batterie et accords : l'instant, la lecture, un renvoi
          db 0,0,0, 0,0,0,0,0,0,0, 0,0,0,0,0,0,0
fin_oui:  db 0                  ; 1 : la note en cours s'arrêtera
fin_porte: dw 0                 ;   à cet instant
besoin:   dw 0                  ; ce que durera la prochaine ligne
quota:    db 0                  ; travaux permis avant elle
instant:  dw 0                  ; l'heure, pour les voix
fait:     dw 0                  ; quand s'occuper d'elles à nouveau
durees:   dw 0
air:      db 0
vers_air: db 0,0                ; un renvoi : l'air qui commence
jam:      db 0
coup_vu:  db 0
espace:   db 0
a_faire:  dw 0                  ; le prochain travail
n_reste:  db 0
b_per:    dw 0
b_neuve:  db 0
b_deb:    dw 0
b_env:    db 0
b_vol:    db 0
c_oui:    db 0
c_env:    dw 0
c_deb:    dw 0
c_pas:    db 0
c_mel:    db 0                  ; le mélangeur, tel que la puce l'a reçu
a_deb:    dw 0
a_env:    db 0
a_vol:    db 0
a_sorte:  db 0
a_racine: db 0
a_rang:   db 0
a_der:    dw 0

frappe:   db 0                  ; la dernière frappe
a_suite:  dw 0                  ; où reprendre après elle
co_n:     db 0                  ; ce qui bat : 0 à 4
eclat:    db 0                  ; l'éclair : 0, ou sa place dans la palette
ec_t:     db 0                  ; quand il est parti
lu_s:     db 0                  ; les lumières : 0 ou 1
en_k:     db 0                  ; la dernière encre envoyée
decal:    db 0                  ; l'image, décalée d'autant
sa_n:     db 0
rid_n:    db 0
br_n:     db 0                  ; rangées de bras à copier
br_s:     db 0                  ; le bras qui se lève : 0 ou 32
ne_ici:   db 0
on_col:   db 0
on_pas:   dw 0
on_pos:   dw 0
no_vu:    db 0
tr_oui:   db 0
tr_x:     db 0
tr_k:     db 0
tx_p:     ds 9
tx_m:     ds 9

etat_fin:
          assert etat>>8 == etat_fin>>8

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
noms_ou:  db 0,7,17,25,36,47,59,67,74,80,88,96,103,110,118,126,133
ctl_repos: db 128,0,0,127,64,64,64,64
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
        inc e
        inc e
        exx
        ex af,af'
        rst #38
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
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
        inc e
        exx
        ex af,af'
        jr $+2
        rst #08
        nop
        push hl
        pop hl
        rst #38
m_x185:
        inc hl
        dec hl
        rst #20
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        push hl
        pop hl
        rst #38
        rst #08
        nop
        push hl
        pop hl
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
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        rst #38
        call m_ay
        ld d,h
        inc c
        rst #38
        call m_ay
        ex af,af'
        exx
        inc e
        inc e
        inc e
        exx
        ex af,af'
        nop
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
        nop
        rst #08
        jp z,m_x190
        ld (hl),a
        ld d,a
        ld c,8
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        call m_ay
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        nop
        inc hl
        dec hl
        rst #38
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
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
        inc hl
        dec hl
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
        nop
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
        jr $+2
        push hl
        pop hl
        rst #08
        jr $+2
        rst #38
        call m_ay
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        nop
        inc hl
        dec hl
        rst #38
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
        nop
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        rst #38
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
        jr $+2
        rst #38
        rst #20
        push hl
        pop hl
        rst #38
m_x198:
        ld a,ixl
        and 32
        nop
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
        nop
        nop
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        rst #38
        call m_ay
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        jr $+2
        ex (sp),hl
        ex (sp),hl
m_x203:
        ld a,ixl
        and 15
        ld d,a
        ld (a_vol),a
        rst #20
        ld c,10
        jr $+2
        push hl
        pop hl
        rst #38
        rst #08
        jr $+2
        rst #38
        call m_ay
        ex af,af'
        exx
        inc e
        inc e
        inc e
        exx
        ex af,af'
        nop
        nop
        push hl
        pop hl
m_x196:
        jp m_x204
m_x195:
        xor a
        ld (c_oui),a
        ld d,#3A
        ld a,d
        ld (c_mel),a
        ld c,7
        nop
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        rst #38
        call m_ay
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        nop
        ex (sp),hl
        ex (sp),hl
m_x204:
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        nop
        inc hl
        dec hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        inc hl
        dec hl
        push hl
        pop hl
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
        nop
        rst #08
        jp z,m_x207
        ld (hl),a
        ld d,a
        ld c,10
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        call m_ay
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        nop
        inc hl
        dec hl
        rst #38
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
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
        nop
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
        inc e
        inc e
        inc e
        exx
        ex af,af'
        jr $+2
        rst #38
m_x208:
        nop
        rst #20
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        jr $+2
        jr $+2
        rst #38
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
        nop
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
        nop
        nop
        rst #20
        jp z,m_x210
        inc hl
        ld d,(hl)
        inc hl
        ld (ix+4),a
        ld (ix+5),l
        ld (ix+6),h
        ex de,hl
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
        ld b,15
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
        inc e
        exx
        ex af,af'
        jr $+2
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        push hl
        pop hl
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
        nop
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
        nop
        rst #08
        inc hl
        ld (pistes+9),de
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld (pistes+16),de
        ld hl,(prochain)
        ld (pistes),hl
        nop
        rst #20
        ld de,55
        add hl,de
        ld (pistes+7),hl
        ld (pistes+14),hl
        pop hl
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        jr $+2
m_x211:
        jr $+2
        rst #08
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
m_x209:
        ld a,(hl)
        inc hl
        ld iyl,a
        rla
        nop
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
        nop
        nop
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
        nop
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
        inc e
        exx
        ex af,af'
        jp m_x224
m_x218:
        ld (porte),a
        nop
        nop
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        rst #38
m_x224:
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        jr $+2
        jr $+2
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x217:
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        jr $+2
        push hl
        pop hl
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
        nop
        nop
        rst #08
        ld (b_per),bc
        ld a,1
        ld (b_neuve),a
        ld a,(n_basse)
        ld b,a
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        nop
        nop
        push hl
        pop hl
        rst #20
        nop
        nop
        rst #38
m_x226:
        ld a,b
        ld (b_env),a
        ld hl,(prochain)
        rst #08
        ld (b_deb),hl
        ex de,hl
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        nop
        rst #38
        rst #20
        jr $+2
        push hl
        pop hl
m_x225:
        ld a,iyl
        and 32
        jp z,m_x227
        ld a,(hl)
        inc hl
        ld (frappe),a
        push hl
        nop
        nop
        rst #08
        ld a,(a_suite+1)
        or a
        jr nz,m_x228
        ld hl,(a_faire)
        ld (a_suite),hl
        jr m_x229
m_x228:
        ds 12
m_x229:
        ld hl,liste_frappe
        ld (a_faire),hl
        pop hl
        rst #20
        ld a,(frappe)
        ex de,hl
        ld l,a
        ld h,#41
        ld c,(hl)
        inc l
        ld b,(hl)
        ld (c_env),bc
        ld hl,(prochain)
        ld (c_deb),hl
        ex de,hl
        nop
        rst #08
        ld a,1
        ld (c_oui),a
        ld a,255
        ld (c_pas),a
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        nop
        ex (sp),hl
        ex (sp),hl
        rst #20
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
m_x227:
        ld a,iyl
        and 16
        jp z,m_x230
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
        jr nz,m_x231
        xor a
m_x231:
        ld (a_env),a
        ex de,hl
        ld hl,(prochain)
        ld (a_deb),hl
        dec h
        dec h
        ld (a_der),hl
        ex de,hl
        nop
        inc hl
        dec hl
        rst #08
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        jr $+2
        jr $+2
        rst #38
        rst #20
        nop
        inc hl
        dec hl
        rst #38
m_x230:
        ld a,iyl
        and 8
        jp z,m_x232
        rst #08
        ld b,(hl)
        inc hl
        ld d,#1F
m_x233:
        ld e,(hl)
        inc hl
        ld a,(hl)
        inc hl
        ld (de),a
        dec b
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        nop
        nop
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        jp nz,m_x233
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        nop
        rst #38
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
m_x232:
        rst #08
        ld a,(ix+4)
        or a
        jp z,m_x234
        dec a
        ld (ix+4),a
        jr nz,m_x235
        ld l,(ix+5)
        ld h,(ix+6)
        jr m_x236
m_x235:
        ds 12
m_x236:
        nop
        rst #20
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        push hl
        pop hl
        rst #38
        rst #08
        nop
        nop
        push hl
        pop hl
m_x234:
        ld (ix+2),l
        ld (ix+3),h
        ld a,iyl
        and 7
        add a,a
        ld e,a
        ld d,0
        inc hl
        dec hl
        rst #20
        ld hl,(durees)
        add hl,de
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld l,(ix+0)
        ld h,(ix+1)
        add hl,de
        inc hl
        dec hl
        rst #08
        ld (ix+0),l
        ld (ix+1),h
        ld ix,pistes
        ld hl,(pistes)
        ld de,(pistes+7)
        or a
        sbc hl,de
        nop
        rst #20
        add hl,de
        jp m,m_x237
        ex de,hl
        ld ix,pistes+7
        jr m_x238
m_x237:
        ds 8
m_x238:
        ld de,(pistes+14)
        or a
        sbc hl,de
        add hl,de
        jr $+2
        rst #08
        jp m,m_x239
        ex de,hl
        ld ix,pistes+14
        jr m_x240
m_x239:
        ds 8
m_x240:
        ld (prochain),hl
        ld (piste),ix
        ret
v_lettre:
        ld l,a
        ld h,0
        add hl,hl
        add hl,hl
        ld bc,police
        add hl,bc
        ld b,h
        ld c,l
        ld h,#42
        ld ixh,4
        inc hl
        dec hl
        rst #08
        jr $+2
m_x241:
        ld a,(bc)
        and 15
        add a,ixl
        ld l,a
        ld a,(hl)
        ld (de),a
        inc l
        inc e
        ld a,(hl)
        ld (de),a
        dec e
        ld a,d
        add a,8
        ld d,a
        ld a,(bc)
        inc bc
        rrca
        rrca
        rst #20
        rrca
        rrca
        and 15
        add a,ixl
        ld l,a
        ld a,(hl)
        ld (de),a
        inc l
        inc e
        ld a,(hl)
        ld (de),a
        dec e
        ld a,d
        add a,8
        ld d,a
        dec ixh
        push hl
        pop hl
        rst #08
        jp nz,m_x241
        ret
v_texte:
        ld a,(iy+0)
        or a
        jp z,m_x242
        dec a
        ld (iy+0),a
        ld a,(iy+1)
        or a
        jp z,m_x243
        dec a
        nop
        rst #08
        ld (iy+1),a
        xor a
        jp m_x244
m_x243:
        nop
        nop
        rst #08
        ld l,(iy+4)
        ld h,(iy+5)
        ld a,(hl)
        inc hl
        cp 64
        jp c,m_x245
        cp 96
        jp c,m_x246
        sub 96
        ld (iy+1),a
        rst #20
        xor a
        jp m_x247
m_x246:
        and 3
        rrca
        rrca
        rrca
        rrca
        nop
        rst #20
        add a,64
        ld (iy+8),a
        ld a,(hl)
        inc hl
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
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
m_x247:
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        jr $+2
        rst #38
        rst #08
        rst #38
m_x245:
        ld (iy+4),l
        ld (iy+5),h
        nop
        nop
        rst #20
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        push hl
        pop hl
        rst #38
        rst #08
        nop
        nop
        push hl
        pop hl
m_x244:
        ld b,a
        ld a,(iy+8)
        ld ixl,a
        ld a,b
        ld e,(iy+6)
        ld d,(iy+7)
        jr $+2
        rst #20
        call v_lettre
        ld l,(iy+6)
        ld h,(iy+7)
        inc hl
        inc hl
        dec (iy+2)
        nop
        inc hl
        dec hl
        rst #20
        jr nz,m_x248
        ld a,(iy+3)
        ld (iy+2),a
        ld de,28
        add hl,de
        jr m_x249
m_x248:
        ds 18
m_x249:
        ld (iy+6),l
        ld (iy+7),h
        rst #08
        ex af,af'
        exx
        ld a,e
        add a,q_64
        ld e,a
        exx
        ex af,af'
        inc hl
        dec hl
        rst #38
        rst #20
        nop
        nop
        ex (sp),hl
        ex (sp),hl
m_x242:
        ret
v_lumieres:
        ld a,(v_pal)
        add a,a
        add a,a
        add a,a
        add a,a
        ld d,a
        ld hl,eclat
        or (hl)
        ld l,a
        ld h,#43
        ld a,(hl)
        ld ixl,a
        ld bc,#7F00
        nop
        nop
        rst #08
        out (c),c
        out (c),a
        ld c,16
        out (c),c
        out (c),a
        ld a,(lu_s)
        or 10
        or d
        ld l,a
        ld a,(hl)
        ld c,10
        nop
        rst #20
        out (c),c
        out (c),a
        ld a,l
        xor 1
        ld l,a
        ld a,(hl)
        inc c
        out (c),c
        out (c),a
        ld a,(co_n)
        add a,144
        ld l,a
        nop
        rst #08
        ld h,#42
        ld a,(hl)
        inc c
        out (c),c
        out (c),a
        ld a,(v_ho)
        ld l,a
        ld a,ixl
        rr l
        jr nc,m_x250
        ld a,#4B
        jr m_x251
m_x250:
        ds 4
m_x251:
        inc c
        nop
        rst #20
        out (c),c
        out (c),a
        ld a,ixl
        rr l
        jr nc,m_x252
        ld a,#4B
        jr m_x253
m_x252:
        ds 4
m_x253:
        inc c
        out (c),c
        out (c),a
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
        jr nz,m_x254
        ld hl,d_silence
        jr m_x255
m_x254:
        ds 5
m_x255:
        dec a
        nop
        inc hl
        dec hl
        rst #08
        jr nz,m_x256
        ld hl,d_saute
        jr m_x257
m_x256:
        ds 5
m_x257:
        ld de,(horloge)
        ex de,hl
        add hl,de
        ld (horloge),hl
        ld hl,5
        add hl,de
        ld a,c
        dec a
        rst #20
        jr nz,m_x258
        ld hl,12288
        jr m_x259
m_x258:
        ds 5
m_x259:
        ld (besoin),hl
        xor a
        ld (chemin),a
        ld a,(etape)
        or a
        ld a,5
        jr z,m_x260
        xor a
m_x260:
        jr $+2
        rst #08
        ld (quota),a
        xor a
d_boucle:
        exx
        add a,e
        ld e,0
        exx
        ld e,a
        ld d,0
        ld hl,(horloge)
        add hl,de
        ld (horloge),hl
        ex de,hl
        inc hl
        dec hl
        rst #20
        ld hl,(prochain)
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
        nop
        rst #08
        ld de,(besoin)
        or a
        sbc hl,de
        ld a,(quota)
        jp p,m_x261
        ld a,1
        jr m_x262
m_x261:
        ds 5
m_x262:
        or a
        jp z,d_sortie
        dec a
        jr $+2
        rst #20
        ld (quota),a
        ld hl,(a_faire)
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld (a_faire),hl
        ex de,hl
        jp (hl)
d_temps:
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        call v_temps
        ld a,q_d_temps
        inc hl
        dec hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        jp d_boucle
d_voix:
        jr $+2
        rst #08
        ld hl,(horloge)
        ld (instant),hl
        nop
        nop
        rst #38
        rst #20
        call v_voix
        ld a,q_d_voix
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        jp d_boucle
d_milieu:
        ld a,(m_fe+1)
        and #FC
        cpl
        srl a
        ld e,a
        ld d,0
        ld hl,(horloge)
        nop
        nop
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
        nop
        inc hl
        dec hl
        rst #20
        ld de,(prochain)
        or a
        sbc hl,de
        jp m,m_x263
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
        call v_temps
        jr $+2
        jr $+2
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_67
        ld e,a
        exx
        ex af,af'
        jr $+2
        jr $+2
m_x263:
        ld hl,(instant)
        ld de,(prochain)
        or a
        sbc hl,de
        nop
        rst #08
        jp m,m_x264
        nop
        nop
        push hl
        pop hl
        rst #38
        rst #20
        call v_temps
        jr $+2
        jr $+2
        rst #20
        ex af,af'
        exx
        ld a,e
        add a,q_68
        ld e,a
        exx
        ex af,af'
        inc hl
        dec hl
        rst #38
        rst #08
        jr $+2
m_x264:
        ld hl,(instant)
        ld de,(fait)
        or a
        sbc hl,de
        jp m,m_x265
        nop
        nop
        push hl
        pop hl
        rst #20
        call v_voix
        ex af,af'
        exx
        inc e
        inc e
        inc e
        exx
        ex af,af'
        nop
        nop
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        rst #38
m_x265:
        ld ix,(m_sx)
        jr $+2
        rst #20
        ld iy,(m_sy)
        nop
        nop
        jp m_reprise
d_sortie:
        inc hl
        dec hl
        rst #20
        ld hl,(prochain)
        ld de,(horloge)
        or a
        sbc hl,de
        ld de,d_ligne+384+5
        or a
        sbc hl,de
        ld (marge),hl
        nop
        nop
        rst #08
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #38
        jp m_echange
j_clavier:
        ld e,#48
        nop
        inc hl
        dec hl
        rst #08
        nop
        rst #38
        call m_touches
        and 4
        jp z,d_retour
        ld e,#45
        jr $+2
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        rst #38
        call m_touches
        and 128
        ld hl,espace
        cp (hl)
        ld (hl),a
        jp z,m_x266
        or a
        jp nz,m_x267
        nop
        rst #20
        ld a,(air)
        inc a
        cp 8
        jr nz,m_x268
        xor a
m_x268:
        ld (vers_air+1),a
        ld hl,vers_air
        ld (pistes+2),hl
        xor a
        ld (pistes+4),a
        inc hl
        dec hl
        rst #08
        ld hl,(horloge)
        ld (prochain),hl
        ld (pistes),hl
        ld hl,pistes
        ld (piste),hl
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        nop
        nop
m_x267:
        nop
        rst #20
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        push hl
        pop hl
        rst #38
        rst #08
        push hl
        pop hl
        rst #38
m_x266:
        ld a,q_j_clavier
        jr $+2
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        jp d_boucle
j_neige:
        ld a,(ne_ici)
        ld l,a
        ld h,#3F
        rst #08
        ld c,4
        nop
m_x269:
        ld e,(hl)
        inc l
        ld d,(hl)
        inc l
        ld a,(hl)
        ld (de),a
        ld a,d
        add a,16
        ld d,a
        jr nc,m_x270
        ld a,e
        add a,80
        ld e,a
        ld a,d
        adc a,#C0
        ld d,a
        jr m_x271
m_x270:
        ds 10
m_x271:
        nop
        rst #20
        ld a,(de)
        cp #0C
        jr nz,m_x272
        inc l
        ld e,(hl)
        dec l
        ld d,#C1
        ld a,(de)
        jr m_x273
m_x272:
        ds 10
m_x273:
        ld (hl),a
        and #55
        or #08
        ld (de),a
        dec l
        ld (hl),d
        dec l
        ld (hl),e
        rst #08
        inc l
        inc l
        inc l
        inc l
        ld e,(hl)
        inc l
        ld d,(hl)
        inc l
        ld a,(hl)
        ld (de),a
        ld a,d
        add a,8
        ld d,a
        jr nc,m_x274
        ld a,e
        add a,80
        ld e,a
        ld a,d
        adc a,#C0
        ld d,a
        jr m_x275
m_x274:
        ds 10
m_x275:
        rst #20
        ld a,(de)
        cp #0C
        jr nz,m_x276
        inc l
        ld e,(hl)
        dec l
        ld d,#C1
        ld a,(de)
        jr m_x277
m_x276:
        ds 10
m_x277:
        ld (hl),a
        and #AA
        or #41
        ld (de),a
        dec l
        ld (hl),d
        dec l
        ld (hl),e
        rst #08
        inc l
        inc l
        inc l
        inc l
        dec c
        push hl
        pop hl
        rst #38
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jp nz,m_x269
        ld a,l
        cp 240
        jr nz,m_x278
        ld a,112
        jr m_x279
m_x278:
        ds 4
m_x279:
        ld (ne_ici),a
        ld a,q_j_neige
        ex (sp),hl
        ex (sp),hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        jp d_boucle
j_onde:
        ld a,(on_col)
        or a
        nop
        nop
        rst #08
        jp nz,m_x280
        ld a,(m_debj)
        ld b,a
        ld a,(m_fin)
        sub b
        ld e,a
        ld d,#AC
        ld a,(de)
        ld c,a
        set 7,e
        ld a,(de)
        ld b,a
        sla c
        rl b
        jr $+2
        rst #20
        ld (on_pas),bc
        ld hl,0
        ld (on_pos),hl
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        ex (sp),hl
        ex (sp),hl
        rst #08
        jr $+2
m_x280:
        ld hl,(on_pos)
        ld a,(m_debj)
        add a,h
        ld h,a
        push hl
        pop ix
        ld de,(on_pas)
        jr $+2
        rst #20
        ld a,(on_col)
        ld c,a
        ld b,0
        add a,a
        add a,a
        add a,16
        ld l,a
        ld h,#3F
        ld sp,hl
m_x281:
        ld a,ixh
        ld l,a
        ld h,#3D
        ld a,(hl)
        add ix,de
        add a,a
        ld l,a
        ld h,#42
        rst #08
        ld a,(hl)
        inc l
        ld h,(hl)
        ld l,a
        add hl,bc
        inc c
        ex (sp),hl
        ld (hl),#C0
        set 3,h
        ld (hl),#C0
        pop hl
        inc sp
        inc sp
        rst #20
        ld (hl),#FC
        set 3,h
        ld (hl),#FC
        ld a,c
        and 7
        nop
        nop
        jp nz,m_x281
        ld sp,#C000
        ld a,c
        cp 24
        jr nz,m_x282
        xor a
m_x282:
        ld (on_col),a
        nop
        nop
        rst #08
        push ix
        pop hl
        ld a,(m_debj)
        ld e,a
        ld a,h
        sub e
        ld h,a
        ld (on_pos),hl
        ld a,q_j_onde
        nop
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        jp d_boucle
j_texte:
        ld a,(v_page)
        or a
        nop
        nop
        rst #08
        jp z,m_x283
        ld l,a
        xor a
        ld (v_page),a
        ld h,a
        add hl,hl
        ld de,pages-2
        add hl,de
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld (tx_p+4),de
        rst #20
        ld hl,#C64E
        ld (tx_p+6),hl
        ld hl,104
        ld (tx_p),hl
        ld hl,6682
        ld (tx_p+2),hl
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        nop
        nop
        rst #08
        jr $+2
m_x283:
        ld iy,tx_p
        nop
        inc hl
        dec hl
        rst #38
        rst #20
        call v_texte
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        rst #08
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #20
        call v_texte
        ld a,q_j_texte
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        jp d_boucle
j_nom:
        ld a,(jam)
        or a
        nop
        nop
        rst #08
        ld a,(son)
        jr z,m_x284
        ld a,16
        jr m_x285
m_x284:
        ds 4
m_x285:
        ld hl,no_vu
        cp (hl)
        jp z,m_x286
        ld (hl),a
        ld e,a
        ld d,0
        ld hl,noms_ou
        add hl,de
        nop
        rst #20
        ld e,(hl)
        ld hl,noms
        add hl,de
        ld (tx_m+4),hl
        ld hl,#C356
        ld (tx_m+6),hl
        ld hl,12
        ld (tx_m),hl
        nop
        nop
        rst #08
        ld hl,3084
        ld (tx_m+2),hl
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        jr $+2
        jr $+2
m_x286:
        ld iy,tx_m
        nop
        push hl
        pop hl
        rst #20
        call v_texte
        ld a,q_j_nom
        ex (sp),hl
        ex (sp),hl
        rst #08
        nop
        nop
        jp d_boucle
j_traineau:
        ld a,(v_traineau)
        or a
        nop
        nop
        rst #08
        jp z,m_x287
        xor a
        ld (v_traineau),a
        ld (tr_k),a
        ld hl,#5001
        ld (tr_oui),hl
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        jr $+2
        jr $+2
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
m_x287:
        ld a,(tr_oui)
        or a
        jp z,m_x288
        ld a,(tr_k)
        add a,a
        add a,a
        add a,a
        ld e,a
        ld d,#44
        ld ixl,6
m_x289:
        ld a,(tr_k)
        ld l,a
        inc a
        nop
        rst #20
        ld (tr_k),a
        ld a,(tr_x)
        add a,l
        cp 80
        jp nc,m_x290
        add a,#F0
        ld l,a
        ld a,0
        adc a,#C0
        ld h,a
        ld a,(de)
        ld (hl),a
        inc e
        ld a,h
        add a,8
        ld h,a
        rst #08
        ld a,(de)
        ld (hl),a
        inc e
        ld a,h
        add a,8
        ld h,a
        ld a,(de)
        ld (hl),a
        inc e
        ld a,h
        add a,8
        ld h,a
        ld a,(de)
        ld (hl),a
        inc e
        ld a,h
        add a,8
        ld h,a
        ld a,(de)
        ld (hl),a
        rst #20
        inc e
        ld a,h
        add a,8
        ld h,a
        ld a,(de)
        ld (hl),a
        inc e
        ld a,h
        add a,8
        ld h,a
        ld a,(de)
        ld (hl),a
        inc e
        ld a,h
        add a,8
        ld h,a
        ld a,(de)
        ld (hl),a
        ld a,e
        sub 7
        ld e,a
        rst #08
        ex af,af'
        exx
        inc e
        inc e
        exx
        ex af,af'
        jr $+2
        jr $+2
        rst #38
        rst #20
        nop
        nop
        ex (sp),hl
        ex (sp),hl
m_x290:
        ld a,e
        add a,8
        ld e,a
        dec ixl
        inc hl
        dec hl
        push hl
        pop hl
        rst #08
        nop
        nop
        rst #38
        jp nz,m_x289
        ld a,(tr_k)
        cp 18
        nop
        rst #20
        jp nz,m_x291
        xor a
        ld (tr_k),a
        ld a,(tr_x)
        dec a
        ld (tr_x),a
        cp 238
        jr nz,m_x292
        xor a
        ld (tr_oui),a
        jr m_x293
m_x292:
        ds 7
m_x293:
        nop
        nop
        rst #08
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        push hl
        pop hl
        rst #38
        rst #20
        jr $+2
m_x291:
        ex af,af'
        exx
        ld a,e
        add a,q_83
        ld e,a
        exx
        ex af,af'
        nop
        rst #38
        rst #08
        inc hl
        dec hl
        push hl
        pop hl
m_x288:
        ld a,q_j_traineau
        jr $+2
        jr $+2
        ex (sp),hl
        ex (sp),hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        jp d_boucle
j_decor:
        xor a
        ld (eclat),a
        nop
        nop
        rst #08
        ld a,(co_n)
        or a
        jr z,m_x294
        dec a
        ld (co_n),a
        jr m_x295
m_x294:
        ds 7
m_x295:
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #20
        call v_lumieres
        rst #08
        ld a,(en_k)
        ld h,#43
        ld ixl,4
m_x296:
        inc a
        and 15
        cp 10
        jr nz,m_x297
        ld a,15
        jr m_x298
m_x297:
        ds 4
m_x298:
        ld c,a
        or d
        ld l,a
        ld a,(hl)
        out (c),c
        nop
        rst #20
        out (c),a
        ld a,c
        dec ixl
        nop
        inc hl
        dec hl
        rst #38
        rst #08
        jr $+2
        jr $+2
        jp nz,m_x296
        ld (en_k),a
        ld bc,#BC0C
        out (c),c
        ld bc,#BD30
        out (c),c
        ld bc,#BC0D
        nop
        rst #20
        out (c),c
        inc b
        ld a,(decal)
        out (c),a
        ld bc,#BC01
        out (c),c
        ld bc,#BD28
        out (c),c
        ld hl,rid_n
        nop
        rst #08
        ld bc,#BC06
        out (c),c
        inc b
        ld a,(hl)
        out (c),a
        ld a,(v_rideau)
        cp (hl)
        jp z,m_x299
        jr nc,m_x300
        dec (hl)
        jr m_x301
m_x300:
        inc (hl)
        ds 2
m_x301:
        rst #20
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        push hl
        pop hl
        rst #38
        rst #08
        inc hl
        dec hl
        rst #38
m_x299:
        ld hl,travaux
        ld (a_faire),hl
        rst #20
        ld a,q_j_decor
        jr $+2
        push hl
        pop hl
        rst #38
        rst #08
        nop
        nop
        jp d_boucle
j_rythme:
        ld a,(v_choc)
        ld iyl,a
        nop
        rst #08
        ld a,(frappe)
        cp 194
        jp nz,m_x302
        ld a,4
        ld (co_n),a
        ld a,iyl
        and 1
        jp z,m_x303
        ld a,(br_n)
        or a
        inc hl
        dec hl
        rst #20
        jr nz,m_x304
        ld a,8
        ld (br_n),a
        ld a,(br_s)
        xor 32
        ld (br_s),a
        jr m_x305
m_x304:
        ds 18
m_x305:
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        nop
        inc hl
        dec hl
        rst #08
        jr $+2
        rst #38
m_x303:
        ld a,iyl
        and 16
        jp z,m_x306
        nop
        nop
        rst #20
        ld a,(horloge+1)
        ld b,a
        ld hl,ec_t
        sub (hl)
        cp 12
        jr c,m_x307
        ld (hl),b
        ld a,13
        jr m_x308
m_x307:
        xor a
        ds 5
m_x308:
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        nop
        inc hl
        dec hl
        rst #08
        jr $+2
        push hl
        pop hl
        rst #38
m_x306:
        nop
        nop
        rst #20
        ld (eclat),a
        ld a,iyl
        and 32
        rlca
        rlca
        rlca
        ld (decal),a
        ld a,iyl
        and 2
        jp z,m_x309
        ld hl,sa_n
        inc (hl)
        ld a,(hl)
        nop
        rst #08
        and 3
        add a,a
        add a,150
        ld l,a
        ld h,#42
        ld bc,#BC0C
        out (c),c
        inc b
        ld a,(hl)
        out (c),a
        inc l
        ld bc,#BC0D
        out (c),c
        inc b
        rst #20
        ld a,(hl)
        out (c),a
        ld bc,#BC06
        out (c),c
        ld bc,#BD18
        out (c),c
        ld a,(rid_n)
        cp 25
        jr nz,m_x310
        dec a
m_x310:
        nop
        nop
        rst #08
        ld (rid_n),a
        jp m_x311
m_x309:
        ld bc,#BC0D
        out (c),c
        inc b
        nop
        rst #08
        ld a,(decal)
        out (c),a
        inc hl
        dec hl
        rst #38
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        push hl
        pop hl
m_x311:
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        jp m_x312
m_x302:
        cp 196
        jp nz,m_x313
        ld a,iyl
        and 4
        jp z,m_x314
        ld bc,#BC01
        out (c),c
        ld bc,#BD27
        rst #20
        out (c),c
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
        jr $+2
        rst #38
        rst #08
        nop
        nop
        rst #38
m_x314:
        ex af,af'
        exx
        inc e
        exx
        ex af,af'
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
        ex (sp),hl
        ex (sp),hl
m_x313:
        xor a
        ld (decal),a
        ld a,(lu_s)
        xor 1
        ld (lu_s),a
        nop
        nop
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        jr $+2
        ex (sp),hl
        ex (sp),hl
m_x312:
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #20
        call v_lumieres
        rst #08
        ld a,(br_n)
        or a
        jr nz,m_x315
        ld hl,liste_fin
        ld (a_faire),hl
        jr m_x316
m_x315:
        ds 10
m_x316:
        ld a,q_j_rythme
        inc hl
        dec hl
        push hl
        pop hl
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        jp d_boucle
j_bras:
        ld a,(br_n)
        or a
        nop
        nop
        rst #08
        jp z,m_x317
        dec a
        ld (br_n),a
        xor 7
        add a,a
        add a,a
        ld hl,br_s
        add a,(hl)
        add a,160
        ld l,a
        ld h,#43
        ld e,(hl)
        inc l
        ld d,(hl)
        inc l
        ld a,(hl)
        inc l
        rst #20
        ld h,(hl)
        ld l,a
        ld bc,#08FF
m_x318:
        ldi
        ldi
        ldi
        ldi
        ldi
        rst #08
        ldi
        ld a,l
        sub 6
        ld l,a
        ld a,h
        add a,8
        ld h,a
        ld a,e
        sub 6
        ld e,a
        ld a,d
        add a,8
        ld d,a
        dec b
        nop
        nop
        push hl
        pop hl
        rst #20
        jr $+2
        jp nz,m_x318
        ex af,af'
        exx
        ld a,e
        add a,q_96
        ld e,a
        exx
        ex af,af'
        nop
        inc hl
        dec hl
        ex (sp),hl
        ex (sp),hl
        rst #08
        jr $+2
m_x317:
        ld a,q_j_bras
        push hl
        pop hl
        rst #38
        rst #20
        ex (sp),hl
        ex (sp),hl
        rst #38
        rst #08
        nop
        nop
        jp d_boucle
j_reprend:
        ld hl,(a_suite)
        nop
        nop
        rst #08
        ld (a_faire),hl
        ld hl,0
        ld (a_suite),hl
        ld a,q_j_reprend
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
        jp d_boucle
m_noel_prog:

d_depart:                       ; A = 0 : le synthé ; sinon la démo
        or a
        jr nz,d_lance

d_retour:                       ; le synthé (on y vient aussi de la démo, par ESC)
        ld sp,#C000
        ld a,(noel)
        or a
        call nz,d_echange       ; le moteur sans la démo
        ld a,#1E                ; la puce : la sous-basse sur A, le bruit sur C
        call d_page
        ld bc,#7F8D             ; mode 1
        out (c),c
        xor a                   ; quatre encres, puis la bordure
        ld hl,encres_synthe
dr_1:   out (c),a
        ld c,(hl)
        out (c),c
        inc hl
        inc a
        cp 4
        jr c,dr_1
        ld a,16
        jr z,dr_1
        ld hl,im_panneau
        call d_image
        ld hl,aff_note          ; rien d'autre n'est encore affiché
        ld b,tache-aff_note
        xor a
dr_2:   ld (hl),a
        inc hl
        djnz dr_2
        ld hl,taches
        ld (tache),hl
        ld (touche),a
        ld a,#FB                ; ESC est peut-être encore enfoncé : il ne compte pas
        ld (#B348),a
        ld hl,ctl_repos
        ld de,ctl
        ld bc,8
        ldir
        jr d_part

d_lance:                        ; la démo
        ld sp,#C000
        call d_echange
        ld a,#3A                ; la puce : la basse sur A, les accords et la batterie sur C
        call d_page
        ld bc,#7F8C             ; mode 0
        out (c),c
        ld hl,im_scene
        call d_image
        ld hl,etat              ; ses variables à zéro,
        ld de,etat+1
        ld bc,etat_fin-etat-1
        ld (hl),b
        ldir
        ld hl,initial           ;   sauf celles-ci
        ld d,etat>>8
dl_1:   ld e,(hl)
        inc hl
        ld a,(hl)
        inc hl
        ld (de),a
        ld a,(hl)
        inc a
        jr nz,dl_1
        ld a,(coup)
        ld (coup_vu),a
        ld hl,#3F70            ; les flocons partent de sous le titre, sur quatre hauteurs
        ld bc,#4270
dl_2:   ld a,(bc)
        ld e,a
        ld d,#C1
        ld a,c
        and 3
        jr z,dl_4
        push hl
        ld hl,80
dl_3:   ex de,hl
        add hl,de
        ex de,hl
        dec a
        jr nz,dl_3
        pop hl
dl_4:   ld (hl),e
        inc l
        ld (hl),d
        inc l
        ld a,(de)
        ld (hl),a
        inc l
        ld a,(bc)
        ld (hl),a
        inc l
        inc c
        ld a,c
        cp #90
        jr nz,dl_2
        ld hl,#3F10            ; les tirets de l'onde, tous en bas
        ld de,#F4E6
        ld b,24
dl_5:   ld (hl),e
        inc l
        ld (hl),d
        inc l
        inc l
        inc l
        inc de
        djnz dl_5
        ld bc,#BC06             ; le rideau est fermé
        out (c),c
        ld bc,#BD01
        out (c),c

d_part: xor a                   ; le moteur repart, sans aucune note
        exx                     ; (E' compte le temps des morceaux facultatifs)
        ld e,a
        exx
        ld h,a
        ld l,a
        ld (horloge),hl
        ld (etape),a
        ld (premiere),a
        ld (porte),a
        ld (neuve),a
        ld (chemin),a
        ld (e1_et),a
        ld (e2_et),a
        ld (e2),a
        dec a
        ld (son),a
        ld h,a
        ld l,a
        ld (e_ay),hl
        ld (e_ay+2),hl
        ld a,1
        ld (muet),a
        jp moteur

d_echange:                      ; ce qui distingue la démo du synthé dans le moteur : l'un remplace l'autre
        ld hl,echanges
        ld b,14
de_n:   ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,(de)
        ld c,(hl)
        ld (hl),a
        inc hl
        ld a,c
        ld (de),a
        djnz de_n
        ret

d_page: ld (puce_7),a           ; la puce se tait ; tout en noir, l'écran vide et à sa place
        ld hl,puce_page
dg_0:   ld a,(hl)
        inc hl
        cp #FF
        jr z,dg_1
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
        jr dg_0
dg_1:   ld bc,#7F54
        ld a,16
dg_2:   out (c),a
        out (c),c
        dec a
        jp p,dg_2
        ld d,5
dg_3:   ld b,#BC
        ld a,(hl)
        out (c),a
        inc hl
        inc b
        ld a,(hl)
        out (c),a
        inc hl
        dec d
        jr nz,dg_3
        ld hl,#C000
        ld de,#C001
        ld bc,#3FFF
        ld (hl),l
        ldir
        ret

; HL = une image serrée (tools/serre.py) : la dessine colonne par colonne, de gauche à droite.
; DE = où écrire, IX = combien d'octets le sont déjà, BC = combien il en reste, A = des bits en
; réserve (A' pendant les copies) ; sur la pile, la distance, négative.
d_image:
        ld de,#C000
        ld ix,0
        ld bc,#FFFF
        push bc
        inc bc
        ld a,#80
di_brut:
        call di_nombre          ; des octets tels quels
        ex af,af'
di_1:   ld a,(hl)
        inc hl
        ld (de),a
        call di_avance
        jr nz,di_1
        ex af,af'
        add a,a
        jr c,di_loin
        call di_nombre          ; une copie, à la même distance
di_copie:
        ex (sp),hl
        push hl
        ex af,af'
        push bc
        push de
        push ix
        pop de
        add hl,de               ; ce qu'il faut relire : son rang
        ld bc,-200
        ld a,-1
di_2:   inc a                   ; A = la colonne
        add hl,bc
        jr c,di_2
        ld c,a
        ld a,l
        add a,200               ; la ligne, 0 à 199
        ld b,a
        and #F8
        ld l,a
        ld h,0
        ld d,h
        ld e,l
        add hl,hl
        add hl,hl
        add hl,de
        add hl,hl               ; sa rangée x 80
        ld a,b
        and 7
        add a,a
        add a,a
        add a,a
        or #C0
        ld b,a
        add hl,bc
        pop de
        pop bc
di_3:   ld a,(hl)
        ld (de),a
        call di_suivant
        call di_avance
        jr nz,di_3
        ex af,af'
        pop hl
        ex (sp),hl
        add a,a
        jr nc,di_brut
di_loin:                        ; une copie, à une nouvelle distance
        call di_nombre
        ex af,af'
        pop af
        xor a
        sub c
        ret z                   ; 256 : c'est fini
        ld b,a
        ex af,af'
        ld c,(hl)
        inc hl
        rr b
        rr c
        push bc
        ld bc,1
        call nc,di_n2
        inc bc
        jr di_copie

di_nombre:                      ; BC = 0 -> un nombre
        inc c
di_n1:  add a,a
        jr nz,di_n3
        ld a,(hl)
        inc hl
        rla
di_n3:  ret c
di_n2:  add a,a
        rl c
        rl b
        jr di_n1

di_avance:
        inc ix
        ex de,hl
        call di_suivant
        ex de,hl
        dec bc
        ld a,b
        or c
        ret

di_suivant:                     ; HL : une ligne plus bas ; après la dernière, la colonne suivante
        ld a,h
        add a,8
        ld h,a
        ret nc
        ld a,l
        add a,#50
        ld l,a
        ld a,h
        adc a,#C0
        ld h,a
        ld a,l
        sub #D0
        ld a,h
        sbc a,#C7
        ret c
        ld a,l
        sub #CF
        ld l,a
        ld h,#C0
        ret


m_noel_part:
air_0_0:                      ; DANSE DE LA FEE DRAGEE, mélodie
        db 15,8,lo(ctl+2),13,lo(n_basse),32,lo(n_accord),160,lo(n_velo),26,lo(v_traineau),1,lo(v_pal),0,lo(v_choc),0,lo(v_page),1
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
        db 140,71,1,lo(v_page),2
        db 134,0
        db 211,lo(p_1),hi(p_1)
        db 132,71
        db 134,0
        db 4
p_44:
        db 8,2,lo(ctl+2),8,lo(n_porte),0
        db 8,8,lo(s_abase),46,lo(s_bbase),46,lo(s_penv),0,lo(s_vib),0,lo(s_att),120,lo(s_rel),92,lo(s_legato),0,lo(s_gliss),0
        db 8,1,lo(v_ho),1
        db 140,178,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),62,lo(n_pas+1),254,lo(n_fin),100
        db 129,0
        db 8,1,lo(v_ho),2
        db 140,176,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),62,lo(n_pas+1),254,lo(n_fin),100
        db 129,0
        db 8,1,lo(v_ho),3
        db 142,171,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),124,lo(n_pas+1),254,lo(n_fin),70
        db 129,0
        db 192,1
air_0_1:                      ; DANSE DE LA FEE DRAGEE, basse
        db 70,34
        db 70,48
        db 70,34
        db 70,48
p_60:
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
        db 198,lo(p_60),hi(p_60)
        db 70,58
        db 71,34
        db 3
air_0_2:                      ; DANSE DE LA FEE DRAGEE, batterie et accords
        db 36,214
        db 22,41
        db 22,41
        db 22,41
        db 22,41
p_87:
        db 22,41
        db 22,98
        db 22,64
        db 22,82
        db 22,8
        db 22,41
        db 22,41
        db 6
        db 198,lo(p_87),hi(p_87)
        db 52,202,41
        db 36,202
        db 34,202
        db 51,202,0
        db 37,212
        db 37,212
        db 38,212
        db 2
air_1_0:                      ; VIVE LE VENT, mélodie
        db 15,8,lo(ctl+2),7,lo(n_basse),64,lo(n_accord),160,lo(n_velo),24,lo(n_porte),112,lo(v_pal),1,lo(v_choc),1,lo(v_page),3
        db 130,62
        db 130,71
        db 130,69
        db 130,67
        db 134,190
        db 129,62
        db 129,62
        db 138,62,1,lo(v_traineau),1
        db 130,71
        db 130,69
        db 130,67
        db 135,192
        db 138,64,1,lo(v_page),4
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
        db 138,71,2,lo(v_pal),2,lo(ctl+2),5
        db 130,71
        db 132,199
        db 130,71
        db 130,71
        db 132,199
        db 130,71
        db 130,74
        db 131,195
        db 129,69
        db 142,199,5,lo(ctl+1),0,lo(n_ou),lo(ctl+1),lo(n_pas),59,lo(n_pas+1),1,lo(n_fin),80
        db 130,0
        db 138,72,3,lo(v_page),5,lo(ctl+1),0,lo(regles),1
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
        db 138,73,3,lo(v_pal),9,lo(v_choc),3,lo(ctl+2),4
        db 130,73
        db 132,201
        db 130,73
        db 130,73
        db 132,201
        db 130,73
        db 130,76
        db 131,197
        db 129,71
        db 142,201,4,lo(n_ou),lo(ctl+1),lo(n_pas),59,lo(n_pas+1),1,lo(n_fin),80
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
p_195:
        db 66,40
        db 66,54
        db 66,40
        db 66,54
        db 196,lo(p_195),hi(p_195)
        db 196,lo(p_195),hi(p_195)
p_207:
        db 66,50
        db 66,40
        db 66,50
        db 66,40
p_211:
        db 66,44
        db 66,58
        db 66,44
        db 66,58
p_215:
        db 66,54
        db 66,44
        db 66,54
        db 66,44
        db 196,lo(p_215),hi(p_215)
        db 66,40
        db 66,54
p_225:
        db 65,40
        db 65,40
        db 65,40
        db 65,40
        db 196,lo(p_195),hi(p_195)
        db 196,lo(p_195),hi(p_195)
        db 196,lo(p_195),hi(p_195)
        db 196,lo(p_195),hi(p_195)
        db 196,lo(p_207),hi(p_207)
        db 196,lo(p_195),hi(p_195)
        db 196,lo(p_211),hi(p_211)
p_257:
        db 66,34
        db 66,48
        db 66,58
        db 66,48
        db 196,lo(p_211),hi(p_211)
        db 196,lo(p_211),hi(p_211)
        db 196,lo(p_211),hi(p_211)
        db 200,lo(p_211),hi(p_211)
        db 196,lo(p_211),hi(p_211)
        db 196,lo(p_257),hi(p_257)
        db 66,44
        db 66,58
        db 68,44
air_1_2:                      ; VIVE LE VENT, batterie et accords
        db 32,210
        db 32,202
p_295:
        db 32,206
        db 32,206
        db 32,208
        db 32,208
        db 32,208
        db 37,208
p_301:
        db 33,194
p_302:
        db 49,202,64
        db 33,196
        db 49,202,64
        db 196,lo(p_301),hi(p_301)
        db 196,lo(p_301),hi(p_301)
        db 196,lo(p_301),hi(p_301)
        db 196,lo(p_301),hi(p_301)
        db 196,lo(p_301),hi(p_301)
p_325:
        db 33,194
p_326:
        db 49,202,8
        db 33,196
        db 49,202,8
        db 33,194
        db 17,8
        db 33,196
        db 49,196,8
p_333:
        db 33,194
        db 49,202,81
        db 33,196
        db 49,202,81
        db 196,lo(p_333),hi(p_333)
p_341:
        db 33,194
        db 49,202,26
        db 33,196
        db 49,202,26
        db 196,lo(p_341),hi(p_341)
        db 196,lo(p_341),hi(p_341)
        db 196,lo(p_341),hi(p_341)
        db 196,lo(p_301),hi(p_301)
        db 196,lo(p_295),hi(p_295)
p_365:
        db 32,196
        db 32,196
        db 32,196
        db 32,196
        db 33,210
        db 195,lo(p_302),hi(p_302)
        db 196,lo(p_301),hi(p_301)
        db 196,lo(p_301),hi(p_301)
        db 196,lo(p_301),hi(p_301)
        db 196,lo(p_301),hi(p_301)
        db 196,lo(p_301),hi(p_301)
        db 196,lo(p_301),hi(p_301)
        db 33,194
        db 17,64
        db 33,196
        db 49,196,64
        db 197,lo(p_325),hi(p_325)
        db 196,lo(p_326),hi(p_326)
        db 195,lo(p_302),hi(p_302)
        db 196,lo(p_301),hi(p_301)
p_417:
        db 33,194
        db 49,202,82
        db 33,196
        db 49,202,82
        db 196,lo(p_417),hi(p_417)
        db 33,194
        db 49,202,42
        db 33,196
        db 49,202,42
        db 33,206
        db 49,206,42
        db 33,208
        db 49,208,42
        db 33,210
p_434:
        db 49,202,80
        db 33,196
        db 49,202,80
        db 33,194
        db 196,lo(p_434),hi(p_434)
        db 196,lo(p_434),hi(p_434)
        db 196,lo(p_434),hi(p_434)
        db 196,lo(p_434),hi(p_434)
        db 196,lo(p_434),hi(p_434)
        db 196,lo(p_434),hi(p_434)
        db 17,80
        db 33,196
        db 49,196,80
p_465:
        db 33,194
        db 49,202,24
        db 33,196
        db 49,202,24
        db 196,lo(p_465),hi(p_465)
        db 33,194
        db 196,lo(p_434),hi(p_434)
        db 196,lo(p_434),hi(p_434)
p_482:
        db 17,42
        db 33,196
        db 17,42
        db 33,194
        db 196,lo(p_482),hi(p_482)
        db 195,lo(p_434),hi(p_434)
        db 36,210
air_2_0:                      ; CAROL OF THE BELLS, mélodie
        db 139,82,7,lo(ctl+2),13,lo(n_basse),96,lo(n_accord),192,lo(n_velo),26,lo(v_pal),0,lo(v_choc),0,lo(v_page),6
p_496:
        db 129,81
        db 129,82
        db 131,79
        db 131,82
        db 196,lo(p_496),hi(p_496)
        db 196,lo(p_496),hi(p_496)
        db 196,lo(p_496),hi(p_496)
        db 196,lo(p_496),hi(p_496)
        db 196,lo(p_496),hi(p_496)
        db 129,81
        db 129,82
        db 131,79
        db 139,82,1,lo(v_page),7
        db 129,81
        db 129,82
        db 131,79
        db 139,82,3,lo(v_pal),2,lo(v_choc),1,lo(n_basse),64
        db 196,lo(p_496),hi(p_496)
        db 196,lo(p_496),hi(p_496)
        db 196,lo(p_496),hi(p_496)
        db 129,81
        db 129,82
        db 131,79
        db 141,43,7,lo(v_page),8,lo(v_pal),3,lo(v_choc),23,lo(ctl+2),2,lo(n_basse),32,lo(n_velo),31,lo(s_lfov),77
        db 11,1,lo(s_lfov),77
        db 141,43,3,lo(v_pal),3,lo(v_choc),23,lo(s_lfov),85
        db 11,1,lo(s_lfov),90
        db 141,51,3,lo(v_pal),4,lo(v_choc),23,lo(s_lfov),77
        db 11,1,lo(s_lfov),82
        db 141,51,3,lo(v_pal),4,lo(v_choc),23,lo(s_lfov),85
        db 11,1,lo(s_lfov),69
        db 141,48,3,lo(v_pal),3,lo(v_choc),23,lo(s_lfov),77
        db 11,1,lo(s_lfov),77
        db 141,48,3,lo(v_pal),3,lo(v_choc),23,lo(s_lfov),90
        db 11,1,lo(s_lfov),85
        db 141,50,3,lo(v_pal),4,lo(v_choc),23,lo(s_lfov),82
        db 11,1,lo(s_lfov),82
        db 141,50,3,lo(v_pal),4,lo(v_choc),23,lo(s_lfov),85
        db 11,1,lo(s_lfov),93
        db 139,62,6,lo(ctl+2),1,lo(n_basse),32,lo(n_accord),160,lo(n_velo),26,lo(v_pal),7,lo(v_choc),3
p_560:
        db 129,60
        db 129,62
        db 131,58
        db 131,62
        db 196,lo(p_560),hi(p_560)
        db 196,lo(p_560),hi(p_560)
        db 129,60
        db 129,62
        db 129,58
        db 129,57
        db 139,207,5,lo(ctl+2),4,lo(n_porte),66,lo(v_pal),4,lo(v_choc),1,lo(v_page),9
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
        db 137,62,2,lo(v_pal),3,lo(v_choc),19
p_596:
        db 129,64
        db 129,66
        db 129,67
        db 129,69
        db 129,70
        db 129,200
        db 129,74
        db 131,200
        db 131,198
        db 129,62
        db 201,lo(p_596),hi(p_596)
        db 139,82,5,lo(ctl+2),13,lo(n_velo),31,lo(n_porte),0,lo(v_pal),0,lo(v_choc),0
        db 196,lo(p_496),hi(p_496)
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
p_643:
        db 65,56
        db 65,56
        db 65,56
        db 65,56
        db 65,56
        db 65,56
p_649:
        db 65,54
        db 65,54
        db 65,54
        db 65,54
        db 65,54
        db 65,54
p_655:
        db 67,118
        db 65,116
        db 65,118
        db 67,112
        db 196,lo(p_655),hi(p_655)
        db 196,lo(p_655),hi(p_655)
        db 196,lo(p_655),hi(p_655)
        db 196,lo(p_655),hi(p_655)
        db 196,lo(p_655),hi(p_655)
        db 196,lo(p_655),hi(p_655)
        db 196,lo(p_655),hi(p_655)
        db 196,lo(p_225),hi(p_225)
p_691:
        db 65,40
        db 65,40
        db 65,50
        db 65,50
        db 65,50
        db 65,50
        db 65,50
        db 65,50
        db 204,lo(p_643),hi(p_643)
        db 198,lo(p_643),hi(p_643)
        db 196,lo(p_225),hi(p_225)
        db 200,lo(p_691),hi(p_691)
        db 196,lo(p_225),hi(p_225)
        db 65,40
        db 65,40
        db 198,lo(p_649),hi(p_649)
        db 198,lo(p_649),hi(p_649)
        db 198,lo(p_649),hi(p_649)
        db 198,lo(p_649),hi(p_649)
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
p_769:
        db 51,194,69
        db 35,198
        db 35,198
        db 195,lo(p_769),hi(p_769)
        db 195,lo(p_769),hi(p_769)
        db 48,196,69
        db 196,lo(p_365),hi(p_365)
        db 196,lo(p_365),hi(p_365)
        db 32,196
        db 32,196
        db 32,196
        db 50,194,0
p_791:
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
        db 202,lo(p_791),hi(p_791)
        db 202,lo(p_791),hi(p_791)
        db 196,lo(p_791),hi(p_791)
        db 32,198
        db 33,196
        db 33,196
        db 196,lo(p_365),hi(p_365)
p_832:
        db 33,194
        db 48,198,65
        db 32,198
        db 33,196
        db 48,198,65
        db 32,198
        db 195,lo(p_832),hi(p_832)
p_841:
        db 33,194
        db 48,198,9
        db 32,198
        db 33,196
        db 48,198,9
        db 32,198
        db 195,lo(p_841),hi(p_841)
p_850:
        db 33,194
        db 48,198,32
        db 32,198
        db 33,196
        db 48,198,32
        db 32,198
        db 195,lo(p_850),hi(p_850)
p_859:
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
p_875:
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
        db 198,lo(p_875),hi(p_875)
        db 33,210
p_894:
        db 49,198,26
        db 33,196
        db 49,198,26
        db 33,196
        db 49,198,26
        db 33,194
        db 198,lo(p_894),hi(p_894)
        db 197,lo(p_894),hi(p_894)
p_911:
        db 32,194
        db 32,194
        db 48,196,26
        db 32,196
        db 196,lo(p_911),hi(p_911)
        db 32,206
        db 32,206
        db 48,208,26
        db 32,208
        db 55,210,0
        db 38,210
air_3_0:                      ; DOUCE NUIT, mélodie
        db 138,67,7,lo(ctl+2),8,lo(n_basse),96,lo(n_accord),224,lo(n_velo),22,lo(v_pal),5,lo(v_choc),0,lo(v_page),10
        db 128,69
        db 129,67
        db 132,64
p_930:
        db 130,67
        db 128,69
        db 129,67
        db 132,64
        db 139,74,2,lo(v_traineau),1,lo(ctl+2),9
        db 129,74
        db 132,71
        db 131,72
        db 129,72
        db 132,67
        db 139,69,2,lo(v_page),11,lo(ctl+2),15
p_941:
        db 129,69
        db 130,72
        db 128,71
        db 129,69
        db 196,lo(p_930),hi(p_930)
        db 139,69,1,lo(ctl+2),8
        db 196,lo(p_941),hi(p_941)
        db 196,lo(p_930),hi(p_930)
        db 139,74,1,lo(ctl+2),10
        db 129,74
        db 130,77
        db 128,74
        db 129,71
        db 140,72,1,lo(v_pal),8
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
p_989:
        db 17,238
        db 17,71
        db 17,111
        db 17,71
        db 17,238
        db 17,206
        db 197,lo(p_989),hi(p_989)
p_1000:
        db 17,198
        db 17,222
        db 17,246
        db 17,71
        db 17,246
        db 17,222
        db 17,206
        db 198,lo(p_989),hi(p_989)
p_1013:
        db 17,246
        db 17,87
        db 17,111
        db 17,87
        db 17,246
        db 17,206
        db 198,lo(p_989),hi(p_989)
        db 198,lo(p_1013),hi(p_1013)
        db 197,lo(p_989),hi(p_989)
        db 199,lo(p_1000),hi(p_1000)
        db 198,lo(p_989),hi(p_989)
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
        db 11,10,lo(ctl+2),12,lo(n_basse),32,lo(n_accord),160,lo(n_velo),26,lo(ctl+1),40,lo(regles),1,lo(n_porte),66,lo(v_pal),6,lo(v_choc),33,lo(v_page),12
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
p_1085:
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
        db 137,74,2,lo(v_pal),9,lo(v_page),13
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
        db 216,lo(p_1085),hi(p_1085)
        db 129,79
        db 192,5
air_4_1:                      ; MON BEAU SAPIN, basse
        db 4
p_1154:
        db 69,40
        db 69,54
        db 69,44
        db 69,44
        db 196,lo(p_1154),hi(p_1154)
        db 69,40
        db 69,44
        db 69,54
        db 69,54
        db 196,lo(p_1154),hi(p_1154)
air_4_2:                      ; MON BEAU SAPIN, batterie et accords
        db 33,196
        db 33,196
        db 32,196
        db 32,196
p_1175:
        db 35,194
        db 51,198,64
        db 51,198,64
        db 195,lo(p_1175),hi(p_1175)
p_1181:
        db 35,194
        db 51,198,81
        db 51,198,26
        db 195,lo(p_1175),hi(p_1175)
        db 195,lo(p_1175),hi(p_1175)
        db 195,lo(p_1175),hi(p_1175)
        db 195,lo(p_1181),hi(p_1181)
        db 35,194
p_1197:
        db 48,196,64
        db 32,196
        db 32,196
        db 32,196
        db 196,lo(p_1197),hi(p_1197)
        db 35,194
        db 51,198,8
        db 51,198,8
p_1208:
        db 35,194
        db 51,198,26
        db 51,198,26
        db 195,lo(p_1208),hi(p_1208)
        db 195,lo(p_1175),hi(p_1175)
        db 195,lo(p_1175),hi(p_1175)
        db 195,lo(p_1175),hi(p_1175)
        db 195,lo(p_1181),hi(p_1181)
        db 35,194
        db 51,196,64
        db 51,210,64
air_5_0:                      ; DECK THE HALLS, mélodie
        db 136,169,15,lo(ctl+2),0,lo(n_basse),128,lo(n_accord),160,lo(n_velo),20,lo(ctl+5),100,lo(regles),1,lo(ctl+4),20,lo(ctl+3),100,lo(v_pal),7,lo(v_choc),1,lo(v_page),14,lo(n_ou),lo(ctl+4),lo(n_pas),44,lo(n_pas+1),0,lo(n_fin),70
        db 8,1,lo(s_gliss),80
        db 0
p_1233:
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
        db 207,lo(p_1233),hi(p_1233)
        db 137,169,7,lo(v_pal),7,lo(v_choc),3,lo(ctl+4),40,lo(n_ou),lo(ctl+4),lo(n_pas),13,lo(n_pas+1),0,lo(n_fin),100
        db 208,lo(p_1233),hi(p_1233)
        db 207,lo(p_1233),hi(p_1233)
p_1296:
        db 129,164
p_1297:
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
        db 207,lo(p_1233),hi(p_1233)
        db 137,169,2,lo(v_pal),8,lo(v_page),15
        db 208,lo(p_1233),hi(p_1233)
        db 207,lo(p_1233),hi(p_1233)
        db 209,lo(p_1296),hi(p_1296)
        db 207,lo(p_1233),hi(p_1233)
        db 137,164,7,lo(v_pal),4,lo(v_choc),1,lo(ctl+2),3,lo(n_ou),lo(ctl+4),lo(n_pas),215,lo(n_pas+1),255,lo(n_fin),30
        db 208,lo(p_1297),hi(p_1297)
        db 207,lo(p_1233),hi(p_1233)
        db 137,169,1,lo(v_page),16
        db 207,lo(p_1233),hi(p_1233)
        db 136,164,1,lo(ctl+2),0
        db 8,1,lo(s_gliss),80
        db 0
        db 207,lo(p_1297),hi(p_1297)
        db 137,169,7,lo(v_pal),3,lo(v_choc),19,lo(ctl+4),50,lo(n_ou),lo(ctl+4),lo(n_pas),34,lo(n_pas+1),0,lo(n_fin),127
        db 207,lo(p_1233),hi(p_1233)
        db 137,169,2,lo(v_pal),7,lo(v_choc),19
        db 207,lo(p_1233),hi(p_1233)
        db 137,164,2,lo(v_pal),3,lo(v_choc),19
        db 207,lo(p_1297),hi(p_1297)
        db 137,169,2,lo(v_pal),7,lo(v_choc),23
        db 207,lo(p_1233),hi(p_1233)
        db 192,6
air_5_1:                      ; DECK THE HALLS, basse
        db 7
p_1524:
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
        db 209,lo(p_1524),hi(p_1524)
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
        db 209,lo(p_1524),hi(p_1524)
air_5_2:                      ; DECK THE HALLS, batterie et accords
p_1593:
        db 35,194
        db 33,200
        db 35,194
        db 33,200
        db 196,lo(p_1593),hi(p_1593)
        db 196,lo(p_1593),hi(p_1593)
p_1605:
        db 33,196
        db 33,196
        db 33,196
        db 33,196
        db 196,lo(p_1605),hi(p_1605)
p_1613:
        db 34,194
        db 49,198,48
p_1615:
        db 33,200
        db 34,196
        db 33,198
        db 33,200
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 34,194
        db 49,198,10
        db 196,lo(p_1615),hi(p_1615)
        db 34,194
        db 49,198,10
        db 196,lo(p_1615),hi(p_1615)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 34,194
        db 49,198,10
        db 196,lo(p_1615),hi(p_1615)
        db 34,194
        db 49,198,10
        db 196,lo(p_1615),hi(p_1615)
        db 198,lo(p_1613),hi(p_1613)
        db 34,194
        db 49,196,48
        db 196,lo(p_1605),hi(p_1605)
        db 33,196
        db 34,210
        db 49,198,10
        db 196,lo(p_1615),hi(p_1615)
        db 34,194
        db 49,198,10
        db 196,lo(p_1615),hi(p_1615)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 34,194
        db 49,198,10
        db 196,lo(p_1615),hi(p_1615)
        db 33,196
        db 33,196
        db 49,196,10
        db 33,196
        db 33,206
        db 33,206
        db 33,208
        db 33,208
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 198,lo(p_1613),hi(p_1613)
        db 34,194
        db 49,198,10
        db 196,lo(p_1615),hi(p_1615)
        db 34,194
        db 49,198,10
        db 196,lo(p_1615),hi(p_1615)
        db 34,194
        db 49,194,48
        db 33,200
        db 34,196
        db 33,196
        db 33,200
        db 33,196
        db 33,196
        db 49,196,48
        db 196,lo(p_1605),hi(p_1605)
        db 33,196
air_6_0:                      ; WE WISH YOU A MERRY CHRISTMAS, mélodie
        db 10,9,lo(ctl+2),6,lo(n_basse),64,lo(n_accord),160,lo(n_velo),26,lo(n_porte),117,lo(v_traineau),1,lo(v_pal),9,lo(v_choc),1,lo(v_page),17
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
        db 138,67,5,lo(v_pal),1,lo(ctl+2),14,lo(n_basse),128,lo(n_accord),160,lo(n_porte),83
p_1844:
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
        db 197,lo(p_1844),hi(p_1844)
        db 130,60
        db 130,62
        db 130,62
        db 130,67
        db 130,67
        db 138,192,1,lo(ctl+2),4
        db 138,197,5,lo(n_basse),64,lo(v_traineau),1,lo(v_pal),9,lo(v_choc),3,lo(v_page),18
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
p_1901:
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
        db 200,lo(p_1901),hi(p_1901)
        db 67,28
        db 66,42
        db 67,38
        db 66,28
        db 66,30
        db 66,30
        db 66,34
air_6_2:                      ; WE WISH YOU A MERRY CHRISTMAS, batterie et accords
        db 34,210
        db 196,lo(p_365),hi(p_365)
        db 33,194
        db 49,198,64
        db 33,196
        db 49,198,64
        db 33,196
        db 48,198,64
p_1964:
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
        db 196,lo(p_894),hi(p_894)
p_1984:
        db 48,198,26
p_1985:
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
        db 198,lo(p_1964),hi(p_1964)
        db 195,lo(p_1984),hi(p_1984)
        db 49,198,64
        db 33,196
        db 48,196,64
        db 32,196
        db 32,206
        db 32,206
        db 48,208,64
        db 32,208
p_2016:
        db 33,194
        db 33,202
        db 33,196
        db 33,202
        db 33,196
        db 33,202
        db 198,lo(p_2016),hi(p_2016)
        db 198,lo(p_2016),hi(p_2016)
        db 198,lo(p_2016),hi(p_2016)
        db 198,lo(p_2016),hi(p_2016)
        db 198,lo(p_2016),hi(p_2016)
        db 198,lo(p_2016),hi(p_2016)
        db 33,194
        db 33,196
        db 196,lo(p_365),hi(p_365)
        db 196,lo(p_295),hi(p_295)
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
        db 201,lo(p_1985),hi(p_1985)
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
        db 200,lo(p_859),hi(p_859)
        db 48,196,42
        db 32,196
air_7_0:                      ; JOYEUX NOEL !, mélodie
        db 142,69,8,lo(ctl+2),14,lo(n_basse),96,lo(n_accord),192,lo(n_velo),31,lo(n_porte),0,lo(v_pal),2,lo(v_choc),1,lo(v_page),19
        db 133,0
        db 130,69
        db 130,0
        db 130,69
        db 131,0
        db 1
        db 195,lo(p_44),hi(p_44)
        db 139,178,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),9,lo(n_pas+1),254,lo(n_fin),100
        db 129,0
        db 8,1,lo(v_ho),2
        db 139,176,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),9,lo(n_pas+1),254,lo(n_fin),100
        db 129,0
        db 8,1,lo(v_ho),3
        db 141,171,5,lo(ctl),150,lo(n_ou),lo(ctl),lo(n_pas),52,lo(n_pas+1),254,lo(n_fin),70
        db 0
        db 129,0
        db 9,3,lo(ctl),128,lo(v_ho),0,lo(ctl+2),13
        db 129,69
        db 8,1,lo(v_rideau),1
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
durees_0: dw 365,730,1095,1825,2190,3285,4380,15330
durees_1: dw 585,1170,2340,3510,4680,5265,7020,9360
durees_2: dw 624,1248,1872,2496,3120,4992,7488,14976
durees_3: dw 1485,2970,4455,5940,8910,17820
durees_4: dw 609,1218,1827,2436,3654,7308
durees_5: dw 270,810,1620,2430,3240,4860,6480,25920
durees_6: dw 570,1140,2280,4560
durees_7: dw 286,572,858,2002,2860,3432,10296,20306
airs:     dw durees_0,air_0_0,air_0_1,air_0_2,durees_1,air_1_0,air_1_1,air_1_2,durees_2,air_2_0,air_2_1,air_2_2,durees_3,air_3_0,air_3_1,air_3_2,durees_4,air_4_0,air_4_1,air_4_2,durees_5,air_5_0,air_5_1,air_5_2,durees_6,air_6_0,air_6_1,air_6_2,durees_7,air_7_0,air_7_1,air_7_2
d_defauts: db lo(ctl),128,lo(ctl+1),0,lo(ctl+3),127,lo(ctl+4),64,lo(ctl+5),64,lo(regles),1,lo(n_velo),22,lo(n_basse),96,lo(n_accord),160,lo(n_pas),0,lo(n_pas+1),0,lo(n_porte),0,lo(v_choc),0,lo(v_ho),0,lo(v_rideau),25
m_noel_donnees:
noms:
        db 66,1,3,9,4,5,102
        db 66,2,1,19,19,5,0,6,13,99
        db 66,23,15,2,2,12,5,101
        db 66,2,1,19,19,5,0,19,21,2,98
        db 66,19,15,12,15,0,19,3,9,5,98
        db 66,19,15,12,15,0,3,1,18,18,5,97
        db 66,17,21,9,14,20,5,101
        db 66,16,9,14,3,5,102
        db 66,22,15,9,24,103
        db 66,3,8,15,5,21,18,101
        db 66,3,15,18,4,5,19,101
        db 66,14,1,16,16,5,102
        db 66,15,18,7,21,5,102
        db 66,3,12,15,3,8,5,101
        db 66,1,3,3,15,18,4,101
        db 66,6,12,21,20,5,102
        db 64,1,0,20,15,9,0,38,100
pages:    dw page_0,page_1,page_2,page_3,page_4,page_5,page_6,page_7,page_8,page_9,page_10,page_11,page_12,page_13,page_14,page_15,page_16,page_17,page_18
page_0:   ; ^CPC-SERUM|_UN SYNTHE A TABLES D'ONDES|POUR L'AMSTRAD CPC 6128|~DEMO DE NOEL
        db 103,64,3,16,3,37,19,5,18,21,13,104,66,21,14,0,19,25,14,20,8,5,0,1,0,20,1,2,12,5,19,0,4,39,15,14,4,5,19,0,16,15,21,18,0,12,39,1,13,19,20,18,1,4,0,3,16,3,0,33,28,29,35,104,65,4,5,13,15,0,4,5,0,14,15,5,12,102
page_1:   ; ^DANSE DE LA FEE DRAGEE|~P. TCHAIKOVSKI, 1892|_ESPACE : AIR SUIVANT|ESC : LE SYNTHE
        db 97,64,4,1,14,19,5,0,4,5,0,12,1,0,6,5,5,0,4,18,1,7,5,5,100,65,16,41,0,20,3,8,1,9,11,15,22,19,11,9,40,0,28,35,36,29,101,66,5,19,16,1,3,5,0,43,0,1,9,18,0,19,21,9,22,1,14,20,103,5,19,3,0,43,0,12,5,0,19,25,14,20,8,5,101
page_2:   ; ^VIVE LE VENT|~J. PIERPONT, 1857||_LE PERE NOEL AUX PLATINES
        db 102,64,22,9,22,5,0,12,5,0,22,5,14,20,106,65,10,41,0,16,9,5,18,16,15,14,20,40,0,28,35,32,34,126,66,12,5,0,16,5,18,5,0,14,15,5,12,0,1,21,24,0,16,12,1,20,9,14,5,19,0
page_3:   ; ^UNE PUCE, TROIS CANAUX|_MELODIE, BASSE, BATTERIE|ET ACCORDS EN ARPEGES :|~ON ENTEND QUATRE VOIX
        db 97,64,21,14,5,0,16,21,3,5,40,0,20,18,15,9,19,0,3,1,14,1,21,24,98,66,13,5,12,15,4,9,5,40,0,2,1,19,19,5,40,0,2,1,20,20,5,18,9,5,97,5,20,0,1,3,3,15,18,4,19,0,5,14,0,1,18,16,5,7,5,19,0,43,99,65,15,14,0,5,14,20,5,14,4,0,17,21,1,20,18,5,0,22,15,9,24,98
page_4:   ; ^15625 POINTS PAR SECONDE|_SORTENT DU Z80, UN PAR UN,|SANS JAMAIS UN RETARD|~MEME PENDANT LA NEIGE
        db 0,64,28,32,33,29,32,0,16,15,9,14,20,19,0,16,1,18,0,19,5,3,15,14,4,5,0,66,19,15,18,20,5,14,20,0,4,21,0,26,35,27,40,0,21,14,0,16,1,18,0,21,14,40,97,19,1,14,19,0,10,1,13,1,9,19,0,21,14,0,18,5,20,1,18,4,100,65,13,5,13,5,0,16,5,14,4,1,14,20,0,12,1,0,14,5,9,7,5,98
page_5:   ; ^CAROL OF THE BELLS|~M. LEONTOVYTCH, 1916
        db 99,64,3,1,18,15,12,0,15,6,0,20,8,5,0,2,5,12,12,19,102,65,13,41,0,12,5,15,14,20,15,22,25,20,3,8,40,0,28,36,28,33,127,118
page_6:   ; ||_ATTENTION AUX VOISINS...
        db 127,116,66,1,20,20,5,14,20,9,15,14,0,1,21,24,0,22,15,9,19,9,14,19,41,41,41,122
page_7:   ; ^WOBBLE !|_UN LFO OUVRE ET FERME|LE FILTRE RESONANT|~EN MESURE
        db 104,64,23,15,2,2,12,5,0,38,106,66,21,14,0,12,6,15,0,15,21,22,18,5,0,5,20,0,6,5,18,13,5,102,12,5,0,6,9,12,20,18,5,0,18,5,19,15,14,1,14,20,107,65,5,14,0,13,5,19,21,18,5,104
page_8:   ; ^DEUX OSCILLATEURS|_ET UN FILTRE, RECALCULES|30 FOIS PAR SECONDE|~PAR UN Z80 A 4 MHZ
        db 99,64,4,5,21,24,0,15,19,3,9,12,12,1,20,5,21,18,19,101,66,5,20,0,21,14,0,6,9,12,20,18,5,40,0,18,5,3,1,12,3,21,12,5,19,99,30,27,0,6,15,9,19,0,16,1,18,0,19,5,3,15,14,4,5,103,65,16,1,18,0,21,14,0,26,35,27,0,1,0,31,0,13,8,26,99
page_9:   ; ^DOUCE NUIT|~F. X. GRUBER, 1818
        db 103,64,4,15,21,3,5,0,14,21,9,20,107,65,6,41,0,24,41,0,7,18,21,2,5,18,40,0,28,35,28,35,127,119
page_10:   ; ^LA VOIX, LE CHOEUR,|LA FLUTE, LES CORDES :|_AUCUN ENREGISTREMENT,|~SEULEMENT DES FORMULES
        db 98,64,12,1,0,22,15,9,24,40,0,12,5,0,3,8,15,5,21,18,40,101,12,1,0,6,12,21,20,5,40,0,12,5,19,0,3,15,18,4,5,19,0,43,99,66,1,21,3,21,14,0,5,14,18,5,7,9,19,20,18,5,13,5,14,20,40,100,65,19,5,21,12,5,13,5,14,20,0,4,5,19,0,6,15,18,13,21,12,5,19,97
page_11:   ; ^MON BEAU SAPIN|~AIR TRADITIONNEL||_AU BAL MUSETTE
        db 101,64,13,15,14,0,2,5,1,21,0,19,1,16,9,14,106,65,1,9,18,0,20,18,1,4,9,20,9,15,14,14,5,12,127,100,66,1,21,0,2,1,12,0,13,21,19,5,20,20,5,101
page_12:   ; ^UN CLAVIER MIDI ?|_JOUE : LA MELODIE|T'APPARTIENT,|~LE GROUPE ACCOMPAGNE
        db 99,64,21,14,0,3,12,1,22,9,5,18,0,13,9,4,9,0,44,104,66,10,15,21,5,0,43,0,12,1,0,13,5,12,15,4,9,5,106,20,39,1,16,16,1,18,20,9,5,14,20,40,105,65,12,5,0,7,18,15,21,16,5,0,1,3,3,15,13,16,1,7,14,5,98
page_13:   ; ^DECK THE HALLS|~TRADITIONNEL GALLOIS||_A LA RAVE DU POLE NORD
        db 101,64,4,5,3,11,0,20,8,5,0,8,1,12,12,19,104,65,20,18,1,4,9,20,9,15,14,14,5,12,0,7,1,12,12,15,9,19,126,66,1,0,12,1,0,18,1,22,5,0,4,21,0,16,15,12,5,0,14,15,18,4,97
page_14:   ; ^16 SONS|_2 OSCILLATEURS, 1 FILTRE|2 ENVELOPPES, 1 LFO|~ET 0 CARTE SON
        db 104,64,28,33,0,19,15,14,19,106,66,29,0,15,19,3,9,12,12,1,20,5,21,18,19,40,0,28,0,6,9,12,20,18,5,99,29,0,5,14,22,5,12,15,16,16,5,19,40,0,28,0,12,6,15,105,65,5,20,0,27,0,3,1,18,20,5,0,19,15,14,101
page_15:   ; _TOUT TIENT EN 128 KO :|LE SYNTHE, LES ONDES,|LA DEMO ET LE PERE NOEL
        db 97,66,20,15,21,20,0,20,9,5,14,20,0,5,14,0,28,29,35,0,11,15,0,43,99,12,5,0,19,25,14,20,8,5,40,0,12,5,19,0,15,14,4,5,19,40,99,12,1,0,4,5,13,15,0,5,20,0,12,5,0,16,5,18,5,0,14,15,5,12,123
page_16:   ; ^WE WISH YOU|A MERRY CHRISTMAS|~TRADITIONNEL ANGLAIS|_TOUT LE MONDE ENSEMBLE !
        db 102,64,23,5,0,23,9,19,8,0,25,15,21,107,1,0,13,5,18,18,25,0,3,8,18,9,19,20,13,1,19,103,65,20,18,1,4,9,20,9,15,14,14,5,12,0,1,14,7,12,1,9,19,99,66,20,15,21,20,0,12,5,0,13,15,14,4,5,0,5,14,19,5,13,2,12,5,0,38,0
page_18:   ; ^JOYEUX NOEL !|~MERRY CHRISTMAS !|_FELIZ NAVIDAD !|^ET BONNE ANNEE 2027 !
        db 101,64,10,15,25,5,21,24,0,14,15,5,12,0,38,106,65,13,5,18,18,25,0,3,8,18,9,19,20,13,1,19,0,38,105,66,6,5,12,9,26,0,14,1,22,9,4,1,4,0,38,103,64,5,20,0,2,15,14,14,5,0,1,14,14,5,5,0,29,27,29,34,0,38,98
im_scene:
        db #91,#00,#42,#8E,#04,#E4,#58,#7E,#0C,#86,#49,#86,#0C,#FC,#79,#48,#48,#D4,#FF,#90,#5C,#48,#0C,#89,#C2,#85,#A2,#C0,#81,#D5,#0F,#B3
        db #20,#72,#0A,#82,#04,#4C,#8C,#C0,#82,#74,#92,#49,#CA,#C2,#78,#3A,#7C,#FC,#FC,#CC,#D4,#65,#C2,#70,#EA,#4A,#FE,#C0,#89,#FF,#C0,#A1
        db #FF,#68,#EA,#79,#DE,#3F,#BE,#D9,#F7,#18,#54,#F6,#FE,#8D,#40,#A2,#1B,#FC,#F6,#08,#DE,#CC,#41,#75,#C9,#78,#DF,#BC,#68,#E8,#0F,#F9
        db #9C,#F1,#7C,#AC,#84,#97,#70,#20,#81,#90,#C5,#C5,#C5,#C0,#EE,#DD,#91,#FE,#4F,#E5,#21,#60,#CD,#70,#D9,#18,#00,#CD,#7A,#77,#21,#22
        db #A5,#91,#91,#9C,#C0,#D4,#04,#98,#30,#CA,#C3,#48,#78,#8E,#94,#FC,#82,#C0,#0F,#0F,#0D,#EC,#FF,#C0,#33,#DD,#87,#31,#70,#99,#CA,#CA
        db #CA,#32,#7A,#6E,#33,#FF,#85,#62,#EC,#E2,#9C,#66,#80,#70,#9E,#40,#84,#85,#FF,#8A,#40,#00,#44,#77,#1A,#8B,#94,#D4,#27,#75,#48,#48
        db #04,#25,#7A,#B3,#BC,#79,#39,#A4,#2C,#33,#33,#19,#33,#33,#33,#FA,#BA,#D5,#94,#78,#FC,#3C,#BB,#7C,#7F,#F9,#28,#E0,#90,#FC,#48,#D9
        db #18,#CF,#74,#C9,#F5,#78,#D6,#A6,#36,#00,#75,#8C,#D8,#8C,#68,#F3,#6A,#70,#18,#38,#80,#48,#0C,#0F,#FE,#CB,#66,#25,#7E,#4C,#F3,#81
        db #FD,#A4,#F6,#F9,#14,#8E,#26,#33,#F9,#C8,#48,#54,#B2,#7C,#A4,#59,#EC,#94,#62,#62,#DC,#8E,#37,#1C,#5C,#D4,#4C,#7E,#54,#B8,#0A,#94
        db #B2,#48,#70,#4D,#F3,#18,#70,#CA,#75,#C0,#0F,#F5,#3B,#7A,#BB,#A7,#FF,#33,#B3,#F2,#66,#E9,#CB,#62,#D7,#C0,#4C,#E2,#6C,#80,#4A,#4E
        db #D2,#4B,#04,#22,#7E,#08,#40,#81,#81,#40,#13,#AA,#FF,#C0,#85,#C7,#9D,#24,#A0,#B3,#D4,#A5,#7B,#15,#F9,#94,#AF,#E8,#3C,#F8,#1E,#FC
        db #60,#B8,#94,#84,#AC,#2C,#D8,#2D,#E8,#63,#FD,#8E,#CF,#BD,#F9,#68,#C0,#B5,#AC,#80,#C0,#CC,#72,#7A,#EC,#E8,#0C,#FF,#33,#72,#6E,#5E
        db #FF,#AA,#40,#84,#85,#85,#CD,#70,#F4,#FE,#88,#C0,#03,#AA,#81,#40,#29,#81,#A0,#40,#A8,#C0,#68,#94,#BC,#3C,#C0,#0F,#88,#0D,#0F,#DC
        db #C0,#BC,#0C,#71,#EF,#86,#2C,#C5,#30,#74,#C0,#DF,#60,#C8,#A0,#0C,#2D,#94,#63,#FD,#CF,#CF,#B3,#F9,#94,#34,#7E,#CD,#FF,#27,#18,#90
        db #58,#C0,#36,#16,#5E,#FF,#20,#77,#33,#6F,#77,#E5,#24,#38,#B2,#C0,#45,#F4,#0F,#FE,#A2,#4A,#24,#80,#00,#22,#40,#81,#62,#03,#13,#AA
        db #33,#13,#AA,#03,#42,#A9,#94,#A6,#3C,#E8,#85,#0E,#0F,#85,#9A,#68,#BC,#94,#BD,#4A,#F9,#D2,#08,#D7,#E8,#B8,#CF,#98,#C3,#D0,#03,#60
        db #6F,#1C,#FF,#25,#3C,#C7,#29,#86,#E8,#C8,#68,#7F,#E3,#18,#30,#FE,#46,#80,#0D,#83,#16,#03,#5A,#3A,#FF,#77,#70,#20,#06,#C3,#AA,#6C
        db #C0,#67,#6B,#48,#48,#4A,#86,#FE,#8A,#80,#00,#00,#89,#80,#42,#8A,#03,#23,#BC,#33,#F9,#3C,#D4,#B2,#C1,#3C,#84,#CC,#1D,#B3,#7C,#C1
        db #83,#FC,#E0,#D5,#E8,#C3,#E1,#37,#98,#93,#C0,#AC,#D1,#94,#0F,#61,#F9,#1F,#50,#F5,#E9,#FC,#C4,#88,#64,#73,#E8,#94,#60,#60,#24,#70
        db #74,#77,#80,#19,#82,#C4,#DE,#C2,#FF,#87,#EA,#BC,#EE,#E5,#0D,#06,#C5,#D2,#10,#91,#40,#71,#F2,#50,#67,#E9,#80,#FF,#42,#A0,#80,#C6
        db #51,#8F,#68,#FF,#98,#F8,#63,#68,#C5,#C5,#8E,#CF,#C2,#DD,#E1,#86,#3C,#33,#84,#84,#98,#FF,#C8,#FC,#5D,#39,#08,#B3,#48,#68,#C5,#95
        db #93,#D4,#12,#64,#58,#ED,#24,#60,#FE,#1D,#80,#71,#23,#C2,#A1,#FF,#33,#6C,#62,#49,#7E,#D1,#87,#80,#5E,#BA,#E8,#C5,#FE,#87,#4D,#C5
        db #16,#10,#43,#2C,#80,#21,#AE,#3A,#FF,#68,#68,#3C,#8A,#94,#CA,#BC,#CF,#F9,#23,#C0,#75,#1D,#FC,#C4,#D5,#CC,#34,#DC,#A1,#10,#6E,#1C
        db #FF,#28,#C0,#CF,#8B,#4D,#CF,#C0,#0C,#A8,#33,#B7,#8D,#F9,#3C,#1C,#18,#80,#1D,#F3,#04,#66,#7E,#FE,#87,#C0,#8C,#EA,#02,#3E,#1C,#B2
        db #70,#77,#7C,#0C,#4D,#CF,#FE,#6C,#C5,#59,#12,#17,#37,#62,#03,#13,#0D,#C8,#D5,#9E,#EA,#D6,#B0,#E8,#82,#B0,#F3,#3C,#C8,#1A,#52,#AC
        db #84,#2C,#B3,#94,#BD,#CD,#F9,#2C,#C8,#1C,#7D,#C7,#1D,#80,#6B,#D5,#23,#9E,#C4,#FE,#E6,#BE,#CC,#C0,#74,#8E,#CA,#80,#FE,#6C,#CA,#C3
        db #6C,#30,#62,#1B,#80,#0E,#E6,#38,#04,#08,#DA,#30,#CB,#B0,#3C,#C8,#FE,#83,#BC,#0C,#F8,#AE,#E2,#D6,#D4,#7C,#F1,#72,#18,#8D,#94,#1D
        db #80,#2B,#FF,#85,#FE,#2D,#FF,#4B,#09,#8E,#24,#8E,#8F,#40,#C5,#EB,#27,#52,#04,#84,#D0,#0C,#C8,#97,#92,#2C,#E8,#AE,#30,#08,#FE,#F2
        db #D2,#D7,#68,#D4,#70,#DC,#D8,#93,#74,#5C,#C0,#C9,#70,#07,#13,#E5,#37,#6C,#B3,#FE,#74,#55,#FA,#FE,#08,#30,#94,#A6,#B4,#80,#0F,#90
        db #D3,#D4,#58,#D4,#F2,#FE,#2C,#68,#48,#17,#40,#5C,#91,#70,#3C,#FF,#AA,#6D,#48,#8E,#73,#76,#32,#74,#10,#C3,#A8,#55,#AF,#82,#FE,#70
        db #CC,#A4,#C2,#35,#AA,#34,#1D,#00,#32,#70,#45,#B3,#40,#6A,#E1,#FE,#C1,#65,#7E,#30,#38,#75,#FE,#8A,#94,#40,#8F,#84,#F7,#E0,#D9,#FE
        db #5A,#C4,#05,#E0,#C6,#C3,#A4,#5C,#20,#A6,#CF,#60,#47,#80,#32,#70,#41,#C5,#8F,#1B,#19,#91,#FF,#14,#C1,#38,#CA,#7C,#A2,#94,#D4,#7C
        db #E6,#FE,#66,#68,#C0,#0C,#18,#86,#49,#86,#C0,#CC,#00,#72,#54,#0C,#35,#A6,#FD,#FE,#70,#C0,#0D,#6D,#C5,#26,#18,#54,#C9,#68,#5C,#BC
        db #89,#FC,#FE,#A3,#94,#C8,#E7,#70,#78,#FE,#41,#CC,#62,#C1,#F8,#FE,#FE,#35,#C0,#C0,#70,#4E,#CE,#72,#62,#26,#26,#68,#38,#FE,#62,#40
        db #00,#5A,#3C,#0A,#BC,#A1,#3C,#CC,#70,#4B,#64,#D5,#F8,#72,#62,#73,#70,#74,#73,#80,#24,#70,#4E,#FF,#AA,#40,#84,#A9,#19,#33,#0B,#62
        db #58,#B2,#2C,#80,#02,#9E,#71,#D4,#50,#E9,#FD,#64,#45,#89,#60,#C8,#6E,#C4,#FE,#0D,#1C,#80,#03,#20,#78,#C1,#30,#A5,#30,#26,#39,#D0
        db #79,#EF,#9B,#48,#48,#48,#C8,#D2,#FE,#E0,#60,#FC,#0C,#AF,#9C,#98,#F8,#4E,#D4,#CF,#96,#20,#58,#30,#0D,#7D,#71,#C0,#1C,#F1,#78,#75
        db #54,#1A,#41,#F6,#FE,#92,#40,#87,#D5,#12,#CA,#5B,#80,#DD,#FE,#9A,#08,#C8,#73,#84,#4F,#FE,#A6,#FF,#8D,#AE,#70,#C0,#5C,#D4,#78,#72
        db #92,#5B,#C0,#A3,#F8,#FF,#EA,#A2,#FF,#C0,#87,#91,#BA,#EE,#E2,#CF,#FF,#5C,#01,#71,#84,#B5,#C4,#92,#C8,#32,#C8,#84,#84,#CC,#80,#B4
        db #FF,#6A,#80,#FF,#29,#5D,#01,#B5,#40,#1D,#DE,#70,#06,#2A,#15,#CD,#84,#B8,#FF,#FE,#26,#EA,#D5,#FF,#69,#C0,#A1,#33,#7F,#E0,#F2,#D0
        db #6D,#97,#41,#31,#77,#31,#A0,#D0,#3B,#A5,#C2,#99,#EF,#DD,#FF,#0C,#CA,#71,#AE,#0D,#1C,#80,#03,#51,#80,#E0,#D5,#33,#4E,#35,#7A,#32
        db #80,#4B,#EA,#AB,#FE,#84,#B7,#F6,#0B,#8C,#E0,#3E,#D0,#FF,#87,#62,#B3,#EE,#2A,#7B,#C3,#40,#CA,#FE,#84,#BF,#C1,#FB,#F9,#EB,#FD,#FF
        db #C8,#37,#70,#3B,#80,#5D,#C2,#FF,#D8,#2F,#C3,#FF,#5C,#C0,#C9,#70,#56,#08,#4A,#4A,#0E,#0E,#62,#4A,#4A,#55,#C9,#7A,#68,#EA,#6E,#0C
        db #FE,#71,#23,#79,#49,#84,#18,#76,#E1,#FE,#33,#36,#C1,#62,#86,#F6,#86,#FC,#92,#49,#B3,#C3,#6B,#3C,#70,#76,#58,#A3,#5D,#49,#49,#3D
        db #58,#77,#C0,#25,#70,#5E,#EF,#A9,#0C,#0F,#33,#70,#17,#32,#78,#E8,#EA,#FF,#C4,#29,#CC,#D0,#C8,#EF,#70,#6B,#86,#1B,#52,#CA,#FE,#EA
        db #1A,#84,#0B,#C0,#BE,#F8,#BC,#33,#84,#C2,#6C,#68,#49,#5C,#33,#D1,#70,#C6,#58,#0B,#D7,#CF,#FF,#58,#47,#80,#33,#70,#00,#B3,#00,#6E
        db #FC,#F0,#C0,#70,#CF,#76,#33,#7C,#47,#98,#73,#70,#16,#EB,#85,#FF,#0F,#EC,#C6,#48,#33,#9E,#3A,#6E,#48,#C3,#D8,#4B,#C3,#F3,#FC,#70
        db #C6,#58,#2F,#EB,#FF,#08,#D8,#D0,#69,#01,#FF,#04,#B1,#48,#C0,#5D,#58,#BE,#D1,#DC,#C0,#7F,#4C,#DE,#CD,#74,#72,#76,#CD,#7C,#CC,#70
        db #5C,#9B,#7E,#4A,#AA,#FF,#C0,#C5,#EF,#C6,#FB,#92,#FE,#C7,#C0,#4C,#A0,#0C,#2A,#86,#9F,#C3,#F1,#0C,#E0,#AF,#5D,#DF,#09,#D8,#D0,#71
        db #00,#0C,#CD,#8D,#98,#74,#20,#F0,#6A,#82,#CD,#C0,#76,#CD,#70,#5C,#EE,#7C,#C5,#FE,#89,#CF,#CA,#B3,#C0,#72,#5C,#31,#E0,#A1,#C3,#70
        db #2C,#4B,#EB,#08,#30,#34,#1C,#00,#17,#00,#7E,#38,#FE,#5C,#59,#18,#0B,#40,#24,#76,#6C,#64,#84,#70,#CA,#7F,#CF,#0F,#FE,#62,#48,#D0
        db #A3,#48,#32,#72,#FE,#90,#FE,#E4,#B5,#86,#C7,#B0,#03,#30,#0D,#7D,#B0,#07,#00,#05,#D4,#7F,#E4,#FE,#4C,#F2,#64,#74,#59,#90,#00,#C0
        db #CC,#2D,#64,#64,#C0,#7D,#FE,#89,#D0,#F0,#33,#69,#2A,#75,#48,#EA,#30,#FE,#64,#73,#6B,#13,#90,#1C,#0C,#30,#31,#2D,#A1,#5D,#1A,#80
        db #90,#0C,#1C,#17,#86,#70,#07,#30,#1B,#C0,#0C,#E6,#31,#4C,#48,#0C,#94,#70,#CF,#8A,#1B,#5A,#3A,#78,#58,#E6,#FE,#A8,#C0,#30,#75,#3A
        db #0E,#30,#C2,#E0,#28,#0C,#73,#70,#5C,#6D,#41,#D7,#71,#C0,#4B,#40,#96,#FE,#CC,#C0,#70,#CC,#72,#1C,#DF,#7C,#FC,#C2,#E1,#91,#98,#66
        db #85,#85,#E0,#58,#88,#E0,#84,#BA,#84,#60,#FE,#98,#98,#C0,#60,#84,#9A,#2C,#86,#1F,#FD,#13,#A0,#70,#A8,#E8,#EB,#35,#C4,#C0,#2A,#84
        db #C1,#4D,#4C,#82,#70,#07,#2E,#5B,#C0,#5D,#E0,#3C,#E1,#CE,#7C,#F8,#72,#70,#16,#C4,#85,#E8,#98,#4A,#63,#84,#E0,#3A,#79,#FF,#0C,#18
        db #83,#C0,#60,#D7,#E5,#C0,#1C,#49,#A0,#1D,#1C,#80,#03,#00,#70,#38,#E8,#FF,#CA,#A3,#80,#58,#C6,#5C,#76,#6C,#B2,#C0,#74,#0F,#FC,#CD
        db #70,#71,#61,#16,#C0,#B1,#1C,#24,#A0,#2C,#0C,#86,#74,#E3,#C3,#FC,#12,#A0,#5C,#DD,#70,#1C,#80,#03,#17,#32,#C0,#1D,#34,#0B,#C0,#5C
        db #E0,#30,#82,#E9,#90,#C4,#C0,#60,#1C,#91,#70,#CB,#7E,#12,#9A,#1D,#1D,#80,#1C,#5F,#1D,#F8,#C4,#81,#A0,#CF,#58,#59,#C0,#57,#17,#10
        db #C0,#0C,#CA,#3D,#EB,#53,#52,#0C,#F5,#6E,#C3,#E0,#EC,#F8,#C4,#B2,#BF,#C8,#70,#68,#30,#07,#3E,#7C,#FE,#1C,#02,#76,#70,#0D,#60,#88
        db #48,#84,#03,#0E,#E0,#87,#C3,#C2,#D1,#D9,#61,#FC,#FC,#FE,#C1,#2D,#CA,#73,#C0,#00,#70,#30,#0A,#91,#0C,#F5,#59,#F5,#4D,#50,#75,#78
        db #D0,#CC,#60,#C8,#7C,#C2,#F0,#1A,#90,#D4,#32,#09,#74,#C0,#C1,#30,#B8,#D5,#FE,#A0,#48,#BB,#C0,#F8,#33,#72,#05,#E9,#40,#0C,#48,#86
        db #48,#C2,#F0,#C3,#FF,#48,#D0,#EF,#FA,#FE,#D1,#CC,#80,#01,#95,#30,#2A,#26,#F7,#33,#FE,#51,#91,#C6,#B2,#80,#6C,#38,#FC,#6F,#30,#F8
        db #C9,#71,#A8,#C8,#60,#C8,#48,#18,#C4,#48,#C2,#77,#BE,#14,#D6,#20,#68,#D5,#D5,#D5,#84,#84,#84,#67,#C2,#C4,#64,#37,#70,#92,#F8,#D1
        db #EB,#C0,#80,#70,#07,#32,#5C,#77,#34,#35,#6C,#C3,#D4,#CF,#84,#DF,#F8,#FC,#6F,#90,#FE,#DB,#16,#35,#AF,#86,#F0,#D4,#84,#74,#E0,#F9
        db #FE,#97,#D5,#C0,#80,#38,#21,#FC,#30,#03,#C8,#C8,#70,#0D,#07,#00,#10,#CF,#78,#0D,#F2,#8C,#62,#48,#86,#68,#84,#00,#6B,#80,#33,#65
        db #84,#E0,#F8,#A7,#30,#E6,#FE,#60,#84,#0C,#5A,#49,#72,#6C,#B5,#62,#1D,#E0,#66,#EA,#80,#00,#58,#C0,#80,#60,#1C,#24,#33,#70,#E6,#FE
        db #8C,#D7,#A8,#70,#D7,#35,#C0,#C0,#31,#F0,#56,#16,#AA,#33,#AC,#7D,#E7,#68,#C1,#62,#0C,#94,#64,#CF,#60,#F3,#FF,#F9,#74,#7C,#FF,#33
        db #DD,#74,#2E,#C3,#FE,#2C,#49,#35,#C1,#19,#E0,#70,#CC,#DB,#74,#CD,#6C,#88,#80,#C8,#58,#C3,#C4,#48,#9D,#C3,#FE,#2D,#62,#1C,#80,#C5
        db #21,#20,#43,#35,#5A,#3D,#FE,#C9,#6C,#89,#86,#C3,#BB,#C2,#E5,#EA,#8A,#FE,#80,#4A,#00,#0A,#40,#02,#93,#C4,#01,#6C,#BC,#F2,#79,#FC
        db #26,#C4,#90,#FA,#EA,#FE,#FF,#4D,#1C,#80,#07,#91,#FE,#28,#40,#1F,#E9,#15,#36,#A0,#E4,#C4,#FE,#0A,#CC,#04,#C9,#64,#89,#C8,#30,#F6
        db #F8,#CA,#90,#5C,#8D,#90,#73,#C0,#21,#70,#53,#15,#36,#A0,#80,#7C,#A0,#94,#0C,#45,#D5,#DC,#3C,#FC,#88,#C8,#60,#0D,#73,#C0,#35,#70
        db #1C,#54,#D1,#A0,#C5,#09,#30,#1B,#64,#80,#FC,#0C,#B5,#84,#D7,#91,#7C,#70,#52,#80,#45,#71,#53,#A0,#6E,#68,#FE,#32,#70,#46,#F1,#98
        db #F8,#4C,#AE,#81,#C8,#FE,#A4,#00,#30,#52,#80,#50,#2C,#80,#E3,#82,#68,#94,#1C,#50,#0C,#E5,#C5,#FC,#5C,#63,#80,#34,#7E,#D0,#4D,#00
        db #07,#00,#F0,#62,#53,#88,#3A,#FF,#4A,#5F,#D7,#12,#C2,#57,#2E,#66,#FE,#2C,#68,#54,#DF,#A0,#FB,#A6,#FC,#C0,#84,#84,#A0,#C1,#BC,#C0
        db #FE,#71,#52,#A0,#16,#F6,#C0,#FE,#95,#40,#A1,#00,#2B,#04,#5C,#C0,#43,#24,#68,#C6,#57,#9E,#85,#FE,#54,#B0,#C0,#5D,#40,#C1,#7F,#3C
        db #FE,#40,#A2,#D5,#65,#40,#04,#0C,#D1,#C0,#80,#35,#FC,#C4,#FE,#AA,#0D,#0F,#4F,#EB,#25,#6A,#BC,#F3,#FE,#73,#70,#53,#95,#FE,#6A,#EA
        db #85,#FF,#89,#C0,#48,#70,#53,#80,#01,#AD,#0C,#61,#C2,#22,#4A,#80,#57,#21,#7C,#CC,#70,#49,#F0,#C2,#48,#C0,#FE,#5C,#97,#70,#DD,#FE
        db #70,#C0,#0A,#00,#E1,#FE,#68,#00,#5A,#51,#0A,#F3,#68,#51,#73,#70,#02,#09,#C0,#D5,#FF,#C0,#40,#D5,#F3,#D6,#70,#0D,#71,#C0,#0B,#40
        db #05,#25,#76,#D7,#C2,#4E,#FF,#94,#A2,#CC,#70,#09,#94,#84,#C1,#EA,#1B,#DD,#B3,#FE,#70,#0C,#14,#C0,#80,#24,#94,#00,#00,#40,#84,#0C
        db #4D,#CD,#6C,#6E,#51,#FE,#0A,#00,#0A,#15,#53,#59,#C0,#33,#70,#40,#BB,#FC,#FE,#30,#70,#D1,#C0,#80,#33,#74,#6C,#CA,#14,#9C,#82,#84
        db #6C,#C6,#58,#B0,#A2,#CC,#CC,#7E,#46,#F3,#FA,#2A,#FE,#3F,#68,#2A,#73,#70,#66,#C2,#48,#D5,#50,#6E,#FD,#FE,#D7,#C0,#51,#D5,#C8,#F1
        db #8C,#D4,#DB,#10,#C0,#E4,#EB,#E0,#CD,#84,#B3,#51,#5C,#73,#5A,#7A,#FF,#3F,#63,#00,#08,#5C,#C0,#29,#FF,#44,#BB,#03,#FE,#5D,#C0,#46
        db #C4,#80,#5C,#CE,#D7,#C4,#30,#53,#80,#75,#91,#BC,#B2,#E3,#7A,#7C,#FE,#72,#70,#01,#6E,#57,#FE,#CC,#70,#34,#1C,#00,#17,#14,#34,#3A
        db #CD,#74,#75,#97,#C6,#C5,#F7,#C1,#10,#82,#C0,#EA,#EA,#C0,#04,#1D,#07,#00,#10,#C5,#99,#16,#94,#48,#48,#CA,#C3,#E4,#5E,#E8,#30,#23
        db #2E,#5D,#CA,#F0,#F1,#34,#33,#64,#80,#89,#86,#C1,#51,#6E,#40,#FE,#16,#94,#00,#31,#F5,#68,#93,#B4,#24,#70,#A0,#49,#41,#C1,#4C,#80
        db #02,#AB,#84,#19,#81,#FE,#B3,#91,#6C,#43,#0F,#F0,#F0,#FE,#8C,#D0,#25,#E0,#A5,#48,#02,#ED,#D5,#FE,#1D,#80,#47,#13,#A1,#01,#67,#A6
        db #05,#33,#7A,#C8,#EF,#70,#89,#33,#C0,#07,#00,#C4,#60,#A5,#D5,#06,#ED,#EA,#FE,#1D,#80,#17,#37,#70,#AA,#EF,#0C,#33,#4C,#95,#70,#A0
        db #04,#C4,#C7,#A0,#8C,#E8,#5C,#10,#35,#D4,#C0,#0C,#D8,#70,#A9,#80,#48,#26,#8B,#62,#80,#0D,#E0,#06,#2C,#EA,#FF,#61,#50,#17,#5E,#C0
        db #30,#CA,#EA,#9F,#AA,#FE,#13,#9B,#BE,#C0,#22,#80,#D5,#62,#08,#A0,#A1,#48,#C7,#4E,#FF,#DE,#FE,#5A,#04,#68,#0C,#5F,#E0,#C5,#34,#20
        db #B1,#C0,#85,#50,#0D,#1F,#80,#C8,#EF,#3A,#3C,#B4,#B9,#EA,#C0,#F3,#F1,#42,#79,#BE,#DC,#11,#58,#2C,#0C,#58,#0A,#4C,#F5,#7F,#FE,#A7
        db #09,#A7,#F2,#06,#03,#01,#25,#70,#D1,#90,#80,#0E,#C6,#0C,#F2,#80,#50,#C4,#97,#E4,#23,#32,#36,#66,#C5,#C0,#80,#10,#6C,#04,#D8,#8C
        db #CB,#03,#03,#88,#CA,#FE,#06,#69,#0C,#A6,#03,#C7,#01,#50,#28,#D5,#40,#2F,#C5,#FF,#23,#70,#3C,#78,#F2,#7A,#50,#E8,#FF,#D5,#7B,#EE
        db #12,#DA,#32,#68,#33,#70,#C5,#B4,#11,#0D,#58,#70,#4D,#47,#DF,#35,#72,#DE,#0D,#FE,#22,#06,#0C,#53,#8C,#D6,#09,#30,#14,#D7,#C0,#B2
        db #C0,#74,#73,#76,#CF,#7A,#E9,#E5,#FF,#BB,#FC,#F0,#F3,#66,#6A,#C8,#6C,#C0,#A3,#3E,#48,#4A,#C3,#FE,#01,#75,#A0,#C8,#98,#70,#C6,#FD
        db #50,#5C,#E2,#70,#09,#03,#14,#5D,#1F,#80,#CD,#EF,#72,#E6,#B0,#ED,#BB,#EF,#26,#1C,#BC,#CF,#68,#29,#6F,#C0,#71,#20,#D0,#2C,#C0,#D6
        db #70,#97,#08,#0D,#F4,#7A,#FB,#09,#32,#70,#59,#81,#84,#C1,#84,#47,#47,#80,#F2,#EF,#A8,#4E,#C0,#EB,#EC,#19,#A1,#FF,#33,#F2,#E5,#38
        db #4C,#D4,#70,#F8,#FE,#8A,#02,#09,#0C,#56,#21,#09,#03,#6C,#02,#12,#D0,#44,#35,#DC,#C0,#C6,#6E,#E9,#77,#FF,#33,#EC,#F2,#C3,#72,#CD
        db #B7,#70,#63,#80,#4A,#00,#61,#30,#2C,#02,#33,#FE,#A9,#FE,#03,#5B,#02,#B3,#C2,#70,#55,#E9,#FF,#BB,#D6,#C0,#56,#D7,#FF,#F0,#73,#6A
        db #C4,#DF,#C0,#F1,#3D,#76,#76,#90,#CC,#FF,#70,#C5,#D5,#10,#FA,#FE,#02,#68,#03,#5F,#E0,#D1,#C6,#80,#25,#48,#C2,#06,#08,#33,#33,#33
        db #33,#57,#02,#5A,#0C,#9F,#68,#FE,#72,#78,#70,#33,#06,#3F,#70,#FE,#55,#D0,#30,#90,#D1,#94,#80,#0C,#A4,#67,#D5,#F7,#FE,#23,#7A,#27
        db #78,#31,#70,#1C,#40,#85,#F0,#48,#91,#D5,#D5,#BC,#84,#FE,#D6,#C0,#1C,#C7,#2C,#A1,#FF,#D5,#E4,#DE,#FC,#BE,#85,#70,#5B,#C2,#57,#E9
        db #D0,#FE,#28,#EA,#88,#84,#0C,#1D,#77,#C0,#5E,#DB,#FE,#05,#F0,#B3,#00,#08
im_panneau:
        db #62,#30,#60,#C0,#62,#60,#30,#00,#A9,#F0,#00,#A5,#F0,#A5,#00,#56,#66,#01,#03,#01,#E5,#07,#F0,#5F,#30,#04,#9E,#07,#0F,#03,#FE,#CE
        db #79,#E6,#CC,#69,#90,#70,#0B,#08,#8B,#FE,#0E,#95,#F0,#7C,#2E,#12,#2E,#0C,#0E,#FE,#88,#F0,#C0,#F2,#F9,#70,#19,#68,#E0,#C0,#E0,#E0
        db #E0,#E0,#80,#A0,#07,#0C,#B7,#03,#07,#0E,#0F,#AC,#8F,#00,#0C,#F4,#AA,#06,#0F,#99,#00,#00,#0F,#FF,#E0,#E2,#BB,#0C,#F0,#EF,#F7,#CA
        db #FF,#E2,#B1,#63,#07,#09,#BF,#07,#F1,#D6,#FA,#F5,#C1,#04,#EF,#FF,#06,#D1,#77,#30,#85,#60,#79,#FE,#57,#EB,#0B,#07,#0F,#C3,#37,#E1
        db #CF,#FF,#74,#36,#70,#E2,#70,#FE,#32,#10,#F0,#F9,#0D,#0E,#0C,#08,#00,#EF,#C1,#F4,#EB,#FB,#39,#2B,#FE,#FF,#E9,#F1,#FD,#E3,#8F,#E0
        db #AB,#FF,#D0,#C1,#F9,#DE,#B3,#D2,#2E,#04,#04,#E8,#FF,#D6,#DA,#FF,#E1,#B2,#D8,#DB,#30,#38,#60,#53,#0C,#10,#43,#F5,#4C,#C0,#C0,#F5
        db #FE,#52,#81,#FF,#5F,#A0,#75,#D3,#C0,#9B,#E1,#90,#30,#30,#82,#FB,#F0,#FF,#CC,#CC,#7B,#B3,#DD,#A0,#FE,#F6,#FF,#EE,#44,#00,#E0,#E2
        db #77,#F1,#77,#00,#A4,#77,#22,#CC,#DD,#7E,#C7,#BE,#3E,#DB,#E1,#0A,#EE,#77,#33,#11,#22,#33,#66,#7D,#CC,#66,#33,#F0,#E6,#AB,#EE,#FF
        db #DD,#78,#A0,#EE,#8A,#C0,#5F,#90,#F3,#40,#F6,#F1,#FE,#85,#88,#69,#EE,#5C,#92,#02,#B1,#70,#96,#50,#4B,#30,#90,#90,#10,#90,#90,#BE
        db #39,#66,#FA,#BB,#00,#FE,#AF,#A5,#44,#E0,#7A,#F1,#00,#53,#E2,#C0,#CC,#AA,#7F,#E4,#E2,#FF,#E2,#BF,#88,#C0,#F8,#FF,#DD,#F0,#38,#72
        db #FF,#F9,#B0,#E4,#FF,#D0,#BB,#88,#DE,#F2,#D0,#DE,#F9,#E7,#FE,#28,#33,#57,#08,#E0,#4B,#77,#7C,#72,#A9,#70,#E0,#0E,#F5,#1B,#80,#30
        db #30,#30,#80,#BF,#C2,#BE,#F6,#B2,#80,#3C,#E0,#3C,#F0,#28,#CC,#6B,#11,#0F,#F7,#FF,#87,#D0,#0F,#C4,#B8,#FE,#80,#48,#CB,#66,#77,#6E
        db #F9,#A4,#A0,#7D,#E0,#C3,#E0,#05,#DE,#D6,#1B,#CC,#70,#C0,#C0,#70,#D6,#FB,#C0,#4A,#10,#69,#10,#F7,#C7,#B1,#B7,#B2,#2C,#7D,#E0,#70
        db #97,#FC,#F8,#D1,#11,#0C,#F5,#C0,#B8,#66,#80,#4B,#EE,#24,#B0,#F6,#E0,#80,#EE,#C3,#E0,#10,#DF,#EE,#5B,#C0,#12,#9A,#C5,#92,#10,#21
        db #F0,#C0,#C3,#A2,#37,#50,#3F,#ED,#E0,#37,#90,#7C,#F0,#C2,#F0,#5D,#9C,#00,#35,#D0,#DD,#00,#B5,#00,#CA,#3C,#00,#4F,#FD,#DC,#C0,#37
        db #E0,#E3,#BB,#F0,#DA,#FE,#EE,#05,#77,#AE,#74,#6F,#88,#FA,#C5,#86,#10,#93,#F0,#0C,#A2,#D9,#60,#7F,#E0,#77,#90,#CC,#F0,#35,#F0,#B0
        db #66,#84,#D0,#DD,#38,#D6,#42,#3F,#E0,#5E,#DE,#F1,#CC,#C0,#ED,#70,#67,#7A,#13,#A0,#00,#DD,#7E,#B5,#E0,#A2,#C1,#C0,#95,#E0,#C3,#E0
        db #03,#58,#C0,#4D,#75,#F0,#CA,#C1,#33,#7E,#B0,#95,#FF,#FE,#6A,#81,#91,#CC,#D7,#C0,#6A,#11,#9A,#77,#11,#44,#77,#7E,#C0,#22,#60,#84
        db #D0,#C4,#FC,#A4,#FF,#30,#E0,#7D,#E0,#D7,#F0,#5D,#DC,#50,#4E,#B6,#8D,#88,#67,#E0,#B7,#98,#06,#EC,#F8,#24,#E0,#FD,#A2,#61,#D0,#F7
        db #70,#5A,#C1,#EE,#69,#88,#10,#FD,#FE,#7D,#C6,#6C,#E5,#C0,#31,#E0,#A5,#00,#DD,#83,#61,#F0,#F7,#E0,#D7,#FE,#77,#70,#F1,#EF,#C0,#D9
        db #10,#6F,#FF,#F0,#5C,#48,#60,#75,#DF,#80,#D0,#74,#74,#80,#0B,#C0,#F1,#FE,#30,#A0,#9A,#30,#90,#10,#92,#30,#D6,#00,#E0,#1F,#E0,#7D
        db #FE,#77,#70,#6F,#88,#C0,#5D,#DE,#10,#D0,#7D,#F0,#30,#D6,#70,#F7,#00,#D0,#0C,#E0,#06,#E2,#06,#FE,#20,#07,#60,#C5,#30,#20,#77,#B0
        db #5D,#74,#B0,#C3,#B0,#07,#77,#30,#DF,#A0,#FE,#5D,#75,#80,#F3,#FE,#0C,#E0,#56,#A0,#0E,#B3,#E0,#F0,#D0,#D0,#70,#17,#75,#30,#D7,#B0
        db #7F,#7A,#0C,#B0,#1E,#A1,#91,#EE,#F5,#FE,#D7,#80,#5F,#FE,#30,#C0,#E0,#67,#0F,#0C,#0C,#F5,#FA,#B0,#C5,#E0,#A8,#E0,#60,#06,#C4,#FF
        db #9C,#AE,#31,#F0,#78,#DC,#E4,#FE,#56,#81,#EE,#5C,#3A,#ED,#93,#0C,#29,#0E,#72,#70,#03,#D8,#BF,#36,#C3,#F0,#47,#C5,#FD,#20,#20,#01
        db #8E,#07,#01,#FE,#32,#70,#56,#1C,#CC,#EE,#FF,#DD,#DD,#24,#E0,#C1,#75,#70,#D3,#00,#78,#FE,#14,#D7,#C0,#41,#D4,#78,#E5,#FE,#C9,#70
        db #5A,#66,#DC,#25,#C7,#B0,#05,#D7,#70,#09,#E8,#11,#D7,#C0,#57,#09,#E0,#57,#D3,#52,#00,#C3,#50,#C2,#ED,#E0,#44,#1F,#52,#4C,#53,#10
        db #1F,#F9,#08,#E0,#10,#71,#31,#A7,#2A,#9E,#0D,#CC,#70,#0F,#FE,#57,#00,#F1,#80,#20,#A0,#05,#92,#0C,#06,#06,#0E,#08,#0C,#CC,#70,#57
        db #00,#DC,#80,#4D,#A0,#55,#D1,#DC,#80,#C5,#70,#3D,#FE,#D7,#C0,#44,#74,#75,#80,#7C,#FE,#43,#13,#A0,#55,#70,#AF,#E7,#07,#FB,#25,#70
        db #70,#91,#E0,#03,#5E,#C1,#FA,#AC,#06,#95,#70,#BD,#01,#FE,#0F,#B0,#41,#F5,#A0,#34,#1D,#00,#03,#35,#70,#D1,#C0,#C5,#26,#90,#BC,#0F
        db #FE,#4B,#0F,#46,#5F,#93,#FF,#D5,#B0,#FF,#61,#66,#F0,#60,#81,#E0,#69,#0F,#04,#C9,#70,#5D,#1F,#C5,#FE,#C8,#C0,#07,#A9,#7E,#CC,#F5
        db #B0,#3F,#60,#51,#8C,#EE,#85,#70,#30,#C4,#E0,#2D,#FF,#F3,#0C,#70,#5C,#53,#50,#73,#C0,#57,#05,#DF,#30,#B0,#57,#08,#DC,#C2,#E0,#41
        db #C0,#5C,#A0,#56,#CD,#66,#70,#71,#4D,#50,#CD,#C0,#5C,#17,#30,#7D,#B0,#5F,#32,#C2,#E0,#41,#D1,#C0,#80,#77,#AE,#70,#84,#E0,#D6,#C0
        db #05,#C3,#E4,#C2,#E0,#05,#D4,#77,#D0,#59,#C0,#45,#C3,#E0,#A0,#CC,#4B,#EE,#F0,#F8,#80,#E0,#68,#88,#40,#BF,#EE,#F6,#59,#C0,#41,#DA
        db #63,#77,#EC,#FE,#59,#10,#4C,#D5,#C0,#F7,#82,#85,#B0,#70,#94,#E0,#1E,#DA,#FC,#D0,#C5,#70,#3D,#82,#F5,#B0,#1C,#35,#E0,#5D,#76,#C0
        db #81,#FF,#23,#33,#66,#41,#8D,#2C,#20,#10,#47,#0E,#E0,#27,#00,#33,#12,#A0,#55,#3D,#F5,#60,#C0,#2F,#88,#D5,#F4,#D3,#FB,#81,#10,#1D
        db #7A,#70,#00,#1C,#49,#A0,#50,#D1,#F1,#AE,#C5,#50,#70,#DF,#62,#B0,#55,#D7,#C0,#55,#D1,#DC,#AE,#C5,#70,#70,#DF,#62,#B0,#55,#D7,#C0
        db #55,#F7,#A0,#31,#70,#1F,#B0,#00,#C2,#E0,#50,#32,#70,#11,#1C,#00,#D0,#C0,#70,#95,#E0,#57,#00,#37,#C0,#0C,#E0,#01,#7F,#FA,#21,#70
        db #11,#C5,#0D,#40,#57,#35,#70,#57,#14,#34,#40,#1D,#65,#C0,#55,#C4,#1D,#60,#C4,#C0,#A0,#02,#99,#0C,#90,#0C,#0C,#07,#01,#B8,#06,#FE
        db #B4,#0C,#64,#80,#44,#71,#43,#40,#40,#C4,#C0,#A0,#07,#30,#7B,#BC,#E4,#FF,#95,#70,#BD,#08,#FE,#0E,#B0,#15,#D7,#C0,#04,#63,#0E,#0E
        db #C4,#F9,#19,#60,#51,#C9,#70,#57,#10,#74,#60,#06,#E0,#C0,#FF,#C6,#E0,#70,#30,#10,#50,#15,#C4,#18,#60,#50,#2E,#60,#FF,#71,#E0,#C0
        db #80,#35,#A0,#53,#10,#78,#60,#A9,#CC,#EE,#DD,#45,#C2,#DD,#8A,#70,#C0,#C2,#E0,#00,#1D,#BC,#14,#F5,#41,#D0,#60,#70,#A2,#DD,#C0,#B0
        db #60,#D0,#E0,#0C,#41,#85,#60,#5D,#7E,#CB,#FE,#D1,#70,#D0,#80,#0C,#41,#85,#60,#5B,#80,#8B,#FE,#E0,#47,#80,#55,#70,#52,#81,#93,#66
        db #05,#C0,#40,#03,#5F,#F2,#B0,#F4,#5C,#40,#00,#23,#33,#11,#F0,#FE,#80,#E0,#C4,#1B,#68,#F3,#FA,#C0,#57,#88,#FB,#0C,#0C,#30,#80,#E0
        db #07,#CD,#D2,#18,#80,#4A,#CC,#04,#2E,#0E,#F5,#9C,#0C,#85,#70,#70,#52,#80,#14,#4C,#3B,#E3,#FE,#12,#A0,#00,#4C,#D5,#70,#63,#0C,#06
        db #B1,#FE,#34,#A0,#03,#01,#64,#A0,#07,#28,#74,#D6,#03,#01,#C0,#00,#0D,#37,#3E,#04,#E8,#C2,#DD,#CC,#70,#46,#35,#0C,#08,#80,#C0,#06
        db #C0,#07,#0F,#C6,#C1,#FB,#3E,#C6,#FE,#C4,#19,#60,#51,#7A,#FA,#AC,#06,#77,#59,#02,#C0,#59,#A0,#50,#62,#03,#06,#74,#B2,#3D,#EE,#34
        db #73,#70,#00,#B8,#66,#FE,#B0,#77,#80,#E0,#43,#52,#11,#26,#06,#0C,#9C,#CC,#31,#E0,#4A,#EE,#00,#13,#CB,#FE,#88,#11,#8B,#A4,#88,#30
        db #70,#0C,#BF,#00,#FB,#FF,#46,#80,#04,#0D,#71,#C0,#5B,#EE,#01,#68,#A1,#CC,#01,#0C,#A1,#7B,#11,#D7,#C0,#15,#B0,#77,#A2,#E1,#CC,#80
        db #77,#04,#CF,#7F,#FD,#A2,#FE,#00,#01,#1C,#0C,#30,#02,#86,#CC,#84,#CC,#03,#C0,#FE,#6C,#11,#52,#1C,#37,#5E,#2C,#0F,#58,#10,#10,#3C
        db #FC,#02,#B1,#88,#8C,#5E,#C0,#70,#03,#41,#FA,#2A,#FE,#21,#00,#08,#C4,#1C,#60,#00,#B8,#08,#FE,#42,#91,#00,#08,#9C,#CC,#66,#00,#02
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
        inc e
        inc e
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
        inc e
        exx
        ex af,af'
        ds 11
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
        inc e
        exx
        ex af,af'
        ds 29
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
        ds 31
m_x8:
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
        inc e
        exx
        ex af,af'
        ds 33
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
        inc e
        inc e
        inc e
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
        inc e
        inc e
        inc e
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
        inc e
        inc e
        exx
        ex af,af'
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
        inc e
        exx
        ex af,af'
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
        inc e
        inc e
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

m_lancer:                       ; RETURN : la démo de Noël (tools/visuel_noel.py)
        ld bc,#7FC0
        out (c),c
        jp d_lance

m_noel:
        ld bc,#7FC0
        out (c),c
        jp d_ecran
m_milieu:
        ld sp,#C000
        ld bc,#7FC0
        out (c),c
        jp d_milieu
m_perdu:
        exx
        ld l,(hl)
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
        ld b,a
        and #FC
        cpl
        srl a
        add a,e
        sub b
        add a,q_perdu2-q_perdu1
        ld l,a
        ld h,0
        ld de,q_perdu1
        add hl,de
        exx
        ld a,e
        ld e,0
        exx
        ld e,a
        ld d,0
        add hl,de
        nop
        rst #08
        ld de,(horloge)
        add hl,de
        ld (horloge),hl
        xor a
        ld (chemin),a
        nop
        nop
        ex (sp),hl
        ex (sp),hl
        jp m_echange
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
police:                         ; celle de la démo : quatre octets par lettre
        db #00,#00,#00,#00     ;  
        db #A4,#EA,#AA,#0A     ; A
        db #AC,#CA,#AA,#0C     ; B
        db #86,#88,#88,#06     ; C
        db #AC,#AA,#AA,#0C     ; D
        db #8E,#C8,#88,#0E     ; E
        db #8E,#C8,#88,#08     ; F
        db #86,#A8,#AA,#06     ; G
        db #AA,#EA,#AA,#0A     ; H
        db #4E,#44,#44,#0E     ; I
        db #22,#22,#A2,#04     ; J
        db #AA,#CA,#AA,#0A     ; K
        db #88,#88,#88,#0E     ; L
        db #EA,#AE,#AA,#0A     ; M
        db #AC,#AA,#AA,#0A     ; N
        db #A4,#AA,#AA,#04     ; O
        db #AC,#CA,#88,#08     ; P
        db #A4,#AA,#CA,#06     ; Q
        db #AC,#CA,#AA,#0A     ; R
        db #86,#48,#22,#0C     ; S
        db #4E,#44,#44,#04     ; T
        db #AA,#AA,#AA,#06     ; U
        db #AA,#AA,#AA,#04     ; V
        db #AA,#AA,#EE,#0A     ; W
        db #AA,#4A,#AA,#0A     ; X
        db #AA,#4A,#44,#04     ; Y
        db #2E,#42,#88,#0E     ; Z
        db #A4,#AA,#AA,#04     ; 0
        db #C4,#44,#44,#0E     ; 1
        db #2C,#42,#88,#0E     ; 2
        db #2C,#42,#22,#0C     ; 3
        db #AA,#EA,#22,#02     ; 4
        db #8E,#C8,#22,#0C     ; 5
        db #86,#C8,#AA,#04     ; 6
        db #2E,#42,#44,#04     ; 7
        db #A4,#4A,#AA,#04     ; 8
        db #A4,#6A,#22,#0C     ; 9
        db #00,#E0,#00,#00     ; -
        db #44,#44,#04,#04     ; !
        db #44,#04,#00,#00     ; '
        db #00,#00,#40,#08     ; ,
        db #00,#00,#00,#04     ; .
        db #22,#42,#88,#08     ; /
        db #00,#04,#04,#00     ; :
        db #2C,#42,#04,#04     ; ?
m_fin_courbes:
        assert $ <= #BFA0
