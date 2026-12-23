; ============================================================================
; CPC-SERUM - Le chargeur (repris de SEQ-16 et de MIDITEST)
;
; Sur la disquette, sous le nom SERUM (sans extension) : RUN"SERUM
;
;   1. relance AMSDOS (RUN" d'un binaire a tout réinitialisé) ;
;   2. vérifie que le CPC a 128 Ko ;
;   3. toutes les encres en noir, mode 0, SERUM.SCR lu en #4000 puis
;      décompressé dans la mémoire écran : l'image apparaît avec sa palette ;
;   4. ONDES1.BIN dans la banque 4 et ONDES2.BIN dans la banque 6, à travers la
;      fenêtre #4000-#7FFF ; AMSDOS ne s'en rend pas compte : ses variables, son
;      tampon et ce chargeur sont ailleurs ;
;   5. SERUM.BIN en #3600, puis le programme démarre, interruptions coupées.
;
; Assemblé à part (build/loader.bin), en #A400 : sous la zone réservée par
; AMSDOS (#A67C).  Tampon d'AMSDOS en #1000 (libre jusqu'au lancement).
; ============================================================================

KM_WAIT_CHAR     equ #BB06
TXT_OUTPUT       equ #BB5A
KL_INIT_BACK     equ #BCCE
CAS_IN_OPEN      equ #BC77
CAS_IN_CLOSE     equ #BC7A
CAS_IN_DIRECT    equ #BC83
SCR_SET_MODE     equ #BC0E
SCR_SET_INK      equ #BC32
SCR_SET_BORDER   equ #BC38

PROG      equ #3600             ; SERUM.BIN (src/serum.asm)
FENETRE   equ #4000             ; l'écran compressé, puis les banques
TAMPON    equ #1000             ; 2 Ko de travail pour AMSDOS

        org #A400
loader:
        ld c,7                  ; AMSDOS (ROM 7)
        ld de,#0040
        ld hl,#ABFF
        call KL_INIT_BACK
        ld a,#FF                ; pas de message d'erreur disque à l'écran
        ld (#BE78),a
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
        jr nz,ld_echec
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
        ld hl,nom_scr
        ld de,FENETRE
        call charge
        jr nc,ld_ondes          ; pas d'image : on continue sans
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
ld_ondes:
        ld bc,#7FC4             ; les ondes dans les banques 4 et 6
        ld hl,nom_ondes1
        call charge_banque
        jr nc,ld_lecture
        ld bc,#7FC6
        ld hl,nom_ondes2
        call charge_banque
        jr nc,ld_lecture
        ld hl,nom_bin           ; le programme
        ld de,PROG
        call charge
        jr nc,ld_lecture
        di
        jp PROG

ld_lecture:
        ld hl,txt_lecture
ld_echec:                       ; HL = message ; une touche, puis le BASIC
        push hl
        ld a,1
        call SCR_SET_MODE
        ld bc,#0101
        push bc
        call SCR_SET_BORDER
        pop bc
        xor a
        call SCR_SET_INK
        ld bc,#1818
        ld a,1
        call SCR_SET_INK
        pop hl
ld_txt: ld a,(hl)
        inc hl
        or a
        jr z,ld_touche
        call TXT_OUTPUT
        jr ld_txt
ld_touche:
        call KM_WAIT_CHAR
        rst 0

charge_banque:                  ; BC = #7FC4 ou #7FC6, HL = nom
        out (c),c
        ld de,FENETRE
        call charge
        ld bc,#7FC0             ; (la retenue reste)
        out (c),c
        ret

charge:                         ; HL = longueur du nom, nom ; DE = adresse
        push de                 ; retenue : lu ; sinon absent ou illisible
        ld b,(hl)
        inc hl
        ld de,TAMPON
        call CAS_IN_OPEN
        pop hl
        ret nc
        call CAS_IN_DIRECT
        push af
        call CAS_IN_CLOSE
        pop af
        ret

; Décompresse HL vers DE (#C000) jusqu'au bout de la mémoire (tools/lz.py)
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
        or e
        jr nz,ld_unlz
        ret

nom_scr:    db 9,"SERUM.SCR"
nom_ondes1: db 10,"ONDES1.BIN"
nom_ondes2: db 10,"ONDES2.BIN"
nom_bin:    db 9,"SERUM.BIN"
txt_128:     db "Il faut un CPC de 128 Ko (6128).",0
txt_lecture: db "La disquette est illisible ou incomplete",0
        include 'loader_inks.asm'
loader_fin:
        assert loader_fin <= #A67C

        save 'build/loader.bin',loader,loader_fin-loader
