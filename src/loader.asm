; ============================================================================
; Le chargeur (repris de SEQ-16 et de MIDITEST)
;
; Sur la disquette, sous le nom WAVE (sans extension) : RUN"WAVE
;
;   1. relance AMSDOS (RUN" d'un binaire a tout réinitialisé) ;
;   2. vérifie que le CPC a 128 Ko ;
;   3. toutes les encres en noir, mode 0, WAVE.SCR lu en #4000 puis
;      décompressé dans la mémoire écran : l'image apparaît avec sa palette ;
;   4. quatre fichiers compressés, un par banque (4 à 7) : lus en #0200, puis
;      décompressés à travers la fenêtre #4000-#7FFF.  Ils contiennent des
;      écarts d'un octet au suivant : une dernière passe rend les valeurs.
;      AMSDOS ne se rend compte de rien : ses variables, son tampon et ce
;      chargeur sont ailleurs ;
;   5. SOUNDS.BIN de même, dans la mémoire normale derrière la fenêtre : le
;      programme de l'écran, les 128 sons.  SCREEN.BIN, ce qui trace les courbes,
;      reste compressé jusqu'au bout : AMSDOS et ce chargeur sont encore à sa place ;
;   6. USER.BNK, s'il est là : les 16 sons de l'utilisateur prennent la place de
;      ceux d'origine.  S'il est là mais illisible, tout s'arrête, comme pour les
;      autres : sinon, le prochain enregistrement effacerait ses sons ;
;   7. WAVE.BIN en #0200 (src/demarrage.asm) : le programme démarre.
;
; Une barre avance sous l'image : un trait sombre pour le fichier en cours de
; lecture, clair quand il est lu.  Chaque fichier a droit à quatre essais, et sa
; somme est contrôlée (son dernier octet l'ajuste, voir gen_disque.py).  Ensuite
; son nom s'affiche et AMSDOS, muet jusque-là, dit lui-même ce qui ne va pas.  Sur un Gotek HxC,
; une image remplacée par une autre du même nom se lit de travers : il faut la
; choisir à nouveau (voir docs/guide.fr.md).
;
; Assemblé à part (build/loader.bin), en #A300 : sous la zone réservée par
; AMSDOS (#A67C).  Tampon d'AMSDOS en #8000 (libre jusqu'au lancement).
; ============================================================================

KM_WAIT_CHAR     equ #BB06
TXT_VDU_ENABLE   equ #BB54
TXT_VDU_DISABLE  equ #BB57
TXT_OUTPUT       equ #BB5A
KL_INIT_BACK     equ #BCCE
CAS_IN_OPEN      equ #BC77
CAS_IN_CLOSE     equ #BC7A
CAS_IN_ABANDON   equ #BC7D
CAS_IN_DIRECT    equ #BC83
SCR_SET_MODE     equ #BC0E
SCR_SET_INK      equ #BC32
SCR_SET_BORDER   equ #BC38
MC_WAIT_FLYBACK  equ #BD19
MESSAGES         equ #BE78      ; AMSDOS : 0, il affiche ses erreurs ; #FF, il se tait

FENETRE   equ #4000             ; l'écran compressé, puis les banques
PAQUET    equ #0200             ; une banque compressée (15,5 Ko au plus), puis le programme
TAMPON    equ #8000             ; 2 Ko de travail pour AMSDOS ; derrière, SCREEN.BIN (ECRAN_LZ)
BARRE     equ #FF81             ; l'avancement : les deux dernières lignes de l'écran
LG_TRAIT  equ 10                ;   un trait par fichier, un octet entre deux
CACHE     equ #FFD0             ;   (et là, rien ne se voit)
SOMBRE    equ #0C               ; deux points de l'encre 2
CLAIR     equ #33               ;   et de l'encre 12
ESSAIS    equ 4
ABSENT    equ #12               ; AMSDOS : ce fichier n'existe pas

        include '../build/textes.asm'           ; les noms, les messages, GRAINE, PERSO, ECRAN_LZ (gen_disque.py)

        org #A300
loader:
        ld c,7                  ; AMSDOS (ROM 7)
        ld de,#0040
        ld hl,#ABFF
        call KL_INIT_BACK
        ld hl,FENETRE           ; 128 Ko ?  Deux valeurs à la même adresse, l'une
        ld bc,#7FC4             ;   dans la banque 4, l'autre en mémoire normale
        out (c),c
        ld (hl),#5A
        ld c,#C0
        out (c),c
        ld (hl),#A5
        ld c,#C4
        out (c),c
        ld a,(hl)
        ld c,#C0
        out (c),c
        cp #5A
        ld hl,txt_128
        jp nz,ld_echec
        xor a                   ; toutes les encres en noir
ld_noir:
        push af
        ld bc,0
        call SCR_SET_INK
        pop af
        inc a
        cp 16
        jr nz,ld_noir
        ld bc,0
        call SCR_SET_BORDER
        xor a
        call SCR_SET_MODE       ; mode 0 (l'écran est effacé)
        call TXT_VDU_DISABLE    ; (« not found » n'abîmera pas l'image)
        ld hl,noms
        ld de,FENETRE
        call charge
        push hl
        ld hl,FENETRE
        ld de,#C000
        call ld_unlz
        ld hl,loader_inks       ; sa palette : l'image apparaît
        xor a
ld_ink: push af
        push hl
        ld b,(hl)
        ld c,b
        call SCR_SET_INK
        pop hl
        pop af
        inc hl
        inc a
        cp 16
        jr nz,ld_ink
        ld b,(hl)               ; la bordure
        ld c,b
        call SCR_SET_BORDER
        ld a,BARRE&255          ; la barre commence après l'image
        ld (ba_ou+1),a
        pop hl
        ld c,#C4                ; les banques 4 à 7, puis la mémoire normale
ld_ba:  push bc
        ld de,PAQUET
        call charge
        pop bc
        push bc
        push hl
        ld b,#7F                ; la banque dans la fenêtre
        out (c),c
        push bc
        ld hl,PAQUET
        ld de,FENETRE
        call ld_unlz
        pop bc
        bit 2,c
        jr z,ld_sb
        ld hl,FENETRE           ; des écarts aux valeurs (les banques seulement)
        xor a
ld_so:  add a,(hl)
        ld (hl),a
        inc l
        jr nz,ld_so
        inc h
        jp p,ld_so
ld_sb:  ld bc,#7FC0
        out (c),c
        pop hl
        pop bc
        inc c
        ld a,c
        cp #C1
        jr z,ld_us
        cp #C8
        jr nz,ld_ba
        ld c,#C0
        jr ld_ba

ld_us:  ld de,ECRAN_LZ          ; le tracé des courbes
        call charge
        push hl                 ; les sons de l'utilisateur
        ld hl,nom_user
        ld de,PAQUET
        ld (li_ou+1),de
        call lire
        jr c,ld_moi
        and #7F
        cp ABSENT
        jr z,ld_pr              ; (absent : ceux d'origine)
        ld a,CACHE&255          ; (la barre n'avance pas)
        ld (ba_ou+1),a
        ld de,PAQUET
        call charge
        ld a,BARRE+6*(LG_TRAIT+1)&255
        ld (ba_ou+1),a
ld_moi: ld hl,PAQUET
        ld de,PERSO
        ld bc,1024
        ldir
ld_pr:  pop hl
        ld de,PAQUET            ; le programme
        call charge
        jp PAQUET

; HL = longueur du nom, nom ; DE = adresse  ->  HL = le nom suivant ; ne revient que si le fichier est lu
charge:
        ld (li_ou+1),de
        ld a,SOMBRE
        call trait
        ld a,#FF
        ld (MESSAGES),a
        ld b,ESSAIS
ch_1:   push bc
        call lire
        pop bc
        jr c,ch_lu
        ld c,25                 ; une demi-seconde
ch_2:   call MC_WAIT_FLYBACK
        dec c
        jr nz,ch_2
        djnz ch_1
        push hl                 ; rien à faire : le nom du fichier
        call ecran_texte
        pop hl
        push hl
        ld b,(hl)
ch_3:   inc hl
        ld a,(hl)
        call TXT_OUTPUT
        djnz ch_3
        pop hl
        xor a                   ; et AMSDOS explique, puis propose de réessayer
        ld (MESSAGES),a
        call lire
        jr c,ch_lu
        ld hl,txt_lecture
        jr ld_texte
ch_lu:  ld a,CLAIR
        call trait
        ld a,(ba_ou+1)
        add a,LG_TRAIT+1
        ld (ba_ou+1),a
        ld a,(hl)
        inc a
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
        ret

lire:                           ; HL = longueur du nom, nom (gardé) ; retenue : le fichier est là, intact ; sinon A dit pourquoi
        push hl
        call CAS_IN_ABANDON     ; (l'essai d'avant)
        pop hl
        push hl
        ld b,(hl)
        inc hl
        ld de,TAMPON
        call CAS_IN_OPEN
        jr nc,li_fin
        push bc                 ; sa longueur
li_ou:  ld hl,0
        push hl
        call CAS_IN_DIRECT
        push af
        call CAS_IN_CLOSE
        pop af
        pop hl
        pop bc
        jr nc,li_fin
        ld a,GRAINE             ; la somme de ses octets
li_1:   add a,(hl)
        rlca
        cpi
        jp pe,li_1
        or a
        ld a,#7F
        jr nz,li_fin
        scf                     ; zéro : elle tombe juste
li_fin: pop hl
        ret

trait:                          ; A = deux points ; un trait de 20 points, sur deux lignes
        push hl
        ld b,LG_TRAIT
ba_ou:  ld hl,CACHE             ; (pour l'image elle-même)
ba_1:   ld (hl),a
        res 3,h
        ld (hl),a
        set 3,h
        inc l
        djnz ba_1
        pop hl
        ret

ld_echec:                       ; HL = message ; une touche, puis le BASIC
        push hl
        call ecran_texte
        pop hl
ld_texte:
        ld a,(hl)
        inc hl
        or a
        jr z,ld_touche
        call TXT_OUTPUT
        jr ld_texte
ld_touche:
        call KM_WAIT_CHAR
        rst 0

ecran_texte:                    ; mode 1, jaune sur bleu
        ld a,1
        call SCR_SET_MODE
        call TXT_VDU_ENABLE
        ld bc,#0101
        push bc
        call SCR_SET_BORDER
        pop bc
        xor a
        call SCR_SET_INK
        ld bc,#1818
        ld a,1
        jp SCR_SET_INK

; Décompresse HL vers DE, jusqu'à #8000 (une banque) ou #0000 (l'écran) (tools/lz.py)
ld_unlz:
        ld a,(hl)
        inc hl
        bit 7,a
        jr nz,lzu_copie
        inc a                   ; octets bruts
        ld c,a
        ld b,0
        ldir
        jr lzu_suite
lzu_copie:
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
lzu_suite:
        ld a,d
        and #7F
        or e
        jr nz,ld_unlz
        ret

noms:   LD_NOMS
nom_user: LD_USER
txt_128:     LD_128
txt_lecture: LD_LECTURE
        include 'loader_inks.asm'
loader_fin:
        assert loader_fin <= #A67C

        save 'build/loader.bin',loader,loader_fin-loader
