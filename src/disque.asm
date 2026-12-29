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
