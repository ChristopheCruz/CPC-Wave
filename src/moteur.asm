; ============================================================================
; Fichier généré par tools/gen_moteur.py - ne pas modifier à la main.
;
; Le moteur sonore : une onde par ligne de partition, jouée à 15 625 points par
; seconde pendant que la suivante se calcule.  Le principe, les registres et le
; format des lignes sont expliqués dans tools/gen_moteur.py et docs/moteur.md.
;
;   call moteur     HL = première ligne ; interruptions coupées, tables prêtes.
;                   Revient quand une touche des lignes 5 à 8 est enfoncée.
; ============================================================================
PARTITION  equ #1000
LIGNE_T    equ 38
M_Q        equ #80
M_SORTIE   equ #90
M_FORME    equ #92
M_LIEN     equ #93
M_ONDE     equ #94
M_OSC      equ #96
M_COL0     equ 216
M_REG      equ 9
M_NB_RET   equ 25
M_FIXES    equ 122              ; tranches fixes d'une ligne

moteur:
        ld (m_pile),sp
        ld (m_pl),hl
        ld hl,m_puce            ; la puce : tout fermé, enveloppe arrêtée à 0
        call puce_liste
        ld hl,0
        ld (m_sx),hl            ; le filtre au repos
        ld (m_sy),hl
        ld hl,#00FF             ; m_fin1 = 255, m_deb1 = 0
        ld (m_fin1),hl
        ld hl,#FFFF
        ld (m_touche1),hl       ; aucune touche
        ld hl,m_retenues        ; pleine cadence : chaque son part du même état
        ld b,M_NB_RET
m_e1:   ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,#6E
        ld (de),a
        djnz m_e1
        xor a
        ex af,af'
        exx
        ld hl,M_LIEN*256+128    ; le noyau commence dans une onde muette
        ld de,15
        ld c,#80
        exx
        ld bc,#F400+M_REG       ; le registre du volume reste choisi
        out (c),c
        ld bc,#F6C0
        out (c),c
        out (c),0
        ld hl,(m_pl)
m_ligne:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld d,#93
        ld a,(m_fin1)
        ld e,a
        ld a,(m_deb1)
        ld (de),a
        ld a,e
        xor #80
        ld e,a
        ld (m_fin1),a
        ld a,(m_deb1)
        ld (de),a
        ld a,(hl)
        inc hl
        exx
        ld e,a
        exx
        ds 5
        exx
m_h0:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(hl)
        ld (m_h0),a
        ld (m_h1),a
        ld (m_h2),a
        ld (m_h3),a
        ld (m_h4),a
        ld (m_h5),a
        ld (m_h6),a
        ld (m_h7),a
        ld (m_h8),a
        ds 1
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(hl)
        ld (m_h9),a
        ld (m_h10),a
        ld (m_h11),a
        ld (m_h12),a
        ld (m_h13),a
        ld (m_h14),a
        ld (m_h15),a
        ld (m_h16),a
        ld (m_h17),a
        ds 1
        exx
m_h1:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(hl)
        ld (m_h18),a
        ld (m_h19),a
        ld (m_h20),a
        ld (m_h21),a
        ld (m_h22),a
        ld (m_h23),a
        ld (m_h24),a
        inc hl
        ds 7
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld bc,#F409
        ld e,c
        ld c,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ds 27
        exx
m_h2:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 39
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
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
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld c,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ds 28
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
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
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld c,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ds 28
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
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
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld c,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ds 28
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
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
m_h6:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld c,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ds 28
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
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
m_h7:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld c,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ds 28
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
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
m_h8:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld c,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ds 28
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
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
m_h9:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 36
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(m_cl1+1)
        xor 2
        ld (m_cl1+1),a
        ld (m_pl),hl
        ld bc,#F40E
m_cl1:
        ld de,#9245
        ld hl,#82C0
        ds 15
        exx
m_h10:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 39
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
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
m_h11:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,e
        ld (m_touche1),a
        ld hl,(m_pl)
        ds 14
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(m_cl2+1)
        xor 14
        ld (m_cl2+1),a
        ld (m_pl),hl
        ld bc,#F40E
m_cl2:
        ld de,#9246
        ld hl,#82C0
        ds 15
        exx
m_h12:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 39
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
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
m_h13:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,e
        ld (m_touche2),a
        ld hl,(m_pl)
        ds 14
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(m_touche1)
        ld de,m_touche2
        ex de,hl
        and (hl)
        ex de,hl
        inc a
        jp nz,m_sortir
        ld a,(hl)
        inc hl
        ld (m_fe+1),a
        ld a,(hl)
        inc hl
        ld (m_bx+2),a
        ld a,(hl)
        inc hl
        ld (m_deb1),a
        exx
m_h14:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(hl)
        inc hl
        ld (m_moitie+1),a
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld (m_sa+1),de
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld (m_sb+1),de
        ds 3
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(hl)
        inc hl
        ld (m_pa+2),a
        ld a,(hl)
        inc hl
        ld (m_pb+3),a
        ld a,(hl)
        inc hl
        ld (m_fa1+1),a
        ld (m_fa2+1),a
        ds 11
        exx
m_h15:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(hl)
        inc hl
        ld (m_fb1+1),a
        ld (m_fb2+1),a
        ld a,(hl)
        inc hl
        ld (m_fl1+1),a
        ld (m_fl2+1),a
        ld a,(hl)
        inc hl
        ld (m_flq+1),a
        ds 7
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(hl)
        inc hl
        ld (m_w+1),a
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld (m_sv+1),de
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,(de)
        xor (hl)
        ld (de),a
        inc hl
        ds 1
        exx
m_h16:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        ld (m_pl),hl
m_bk:
        ld bc,#7FC4
        out (c),c
        ld ixh,#95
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
        ds 1
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 39
        exx
m_h17:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
m_w:
        ld b,1
        ds 37
m_att:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 39
        exx
m_h18:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 35
        dec b
        jp nz,m_att
m_raw:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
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
        ld b,#92
        ld a,(bc)
        ld (ix+0),a
        inc ixl
        ds 3
        exx
m_h19:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        add hl,de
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
        ld b,#92
        ld a,(bc)
        ld (ix+0),a
        inc ixl
        jp nz,m_raw
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 39
        exx
m_h20:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld ix,(m_sx)
        ld iy,(m_sy)
        ld bc,#7FC5
        out (c),c
        ld d,#95
m_fe:
        ld e,0
        ds 16
m_flt:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
m_strobe:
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
        ds 5
        exx
m_h21:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        ld b,#F5
        in b,(c)
        rl b
        rl b
        rl d
        exx
        ld a,iyh
        ld l,a
        ex af,af'
        add a,l
        ld l,a
        ld h,#90
        ld c,(hl)
        inc h
        ld a,(hl)
        ex af,af'
        ld a,c
        dec d
m_moitie:
        res 7,e
        ld (de),a
        set 7,e
        inc d
        inc e
        jp nz,m_flt
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 39
        exx
m_h22:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld (m_sx),ix
        ld (m_sy),iy
        ld a,(m_deb1)
        ld iyh,a
        ld iyl,#80
m_sv:
        ld sp,0
        ld bc,#96D8
        ld h,b
        ds 11
m_trace:
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(bc)
        ld l,a
        ld e,(hl)
        inc l
        ld d,(hl)
        ld a,e
        add a,c
        ld e,a
        xor a
        ld (de),a
        set 3,d
        ld (de),a
        ld a,e
        add a,40
        ld e,a
        xor a
        ld (de),a
        res 3,d
        ld (de),a
        ld e,iyh
        add iy,sp
        ld d,#94
        ds 2
        exx
m_h23:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld a,(de)
        add a,a
        ld (bc),a
        ld l,a
        ld e,(hl)
        inc l
        ld d,(hl)
        ld a,e
        add a,c
        ld e,a
        ld a,#F0
        ld (de),a
        set 3,d
        ld (de),a
        ld a,e
        add a,40
        ld e,a
        ld a,#F0
        ld (de),a
        res 3,d
        ld (de),a
        ds 1
        inc c
        jp nz,m_trace
        exx
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ds 39
        exx
m_h24:
        ld l,(hl)
        inc h
        ld a,(hl)
        dec h
        sub e
        ld b,#F4
        out (c),a
        ld b,#F6
        out (c),c
        out (c),0
        exx
        ld hl,(m_pl)
        ds 31
        jp m_ligne
m_sortir:                       ; une touche : retour au menu
        ld sp,(m_pile)
        ld bc,#7FC0
        out (c),c
        ld hl,m_muet
        jp puce_liste

m_puce:                         ; (registre, valeur)..., #FF
        db 7,#3F, 8,0, 9,0, 10,0, 11,1, 12,0, 13,0, #FF
m_muet:
        db 7,#3F, 8,0, 9,0, 10,0, #FF
m_fin1:   db 255                ; dernière case de l'onde qui joue...
m_deb1:   db 0                  ; ... et première de la suivante (dans cet ordre)
m_touche1: db #FF               ; dernières lignes lues du clavier (dans cet ordre)
m_touche2: db #FF
m_pile:   dw 0
m_pl:     dw 0
m_sx:     dw 0
m_sy:     dw 0
m_niveaux:                      ; le dessin : adresse des 16 niveaux
        dw #F578,#F578,#F578,#F578,#F578,#E578,#E578,#D578
        dw #D578,#C578,#F528,#D528,#C528,#D4D8,#F488,#C488
m_reguliers:                    ; la même, à pas réguliers (menu)
        dw #F578,#E578,#D578,#C578,#F528,#E528,#D528,#C528
        dw #F4D8,#E4D8,#D4D8,#C4D8,#F488,#E488,#D488,#C488
m_retenues:                     ; les instructions changées par la mi-cadence
        dw m_h0,m_h1,m_h2,m_h3,m_h4,m_h5,m_h6,m_h7
        dw m_h8,m_h9,m_h10,m_h11,m_h12,m_h13,m_h14,m_h15
        dw m_h16,m_h17,m_h18,m_h19,m_h20,m_h21,m_h22,m_h23
        dw m_h24
