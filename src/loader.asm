; ============================================================================
; CPC-SERUM - Le chargeur (repris de SEQ-16 et de MIDITEST)
;
; Sur la disquette, sous le nom SERUM (sans extension) : RUN"SERUM
; Et une seconde fois sous le nom NOEL, un octet changé : RUN"NOEL lance la démo.
;
;   1. relance AMSDOS (RUN" d'un binaire a tout réinitialisé) ;
;   2. vérifie que le CPC a 128 Ko ;
;   3. toutes les encres en noir, mode 0, SERUM.SCR lu en #4000 puis
;      décompressé dans la mémoire écran : l'image apparaît avec sa palette ;
;   4. quatre fichiers compressés, un par banque (4 à 7) : lus en #0200, puis
;      décompressés à travers la fenêtre #4000-#7FFF.  Ils contiennent des
;      écarts d'un octet au suivant : une dernière passe rend les valeurs.
;      AMSDOS ne se rend compte de rien : ses variables, son tampon et ce
;      chargeur sont ailleurs ;
;   5. la démo de Noël compressée en #0200, puis SERUM.BIN en #4000 : le
;      programme démarre, interruptions coupées.
;
; Assemblé à part (build/loader.bin), en #A400 : sous la zone réservée par
; AMSDOS (#A67C).  Tampon d'AMSDOS en #8000 (libre jusqu'au lancement).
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

PROG      equ #4000             ; SERUM.BIN (src/serum.asm)
FENETRE   equ #4000             ; l'écran compressé, puis les banques
PAQUET    equ #0200             ; une banque compressée, ou la démo (15,5 Ko au plus)
TAMPON    equ #8000             ; 2 Ko de travail pour AMSDOS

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
        ld hl,nom_scr
        ld de,FENETRE
        call charge
        jr nc,ld_banques        ; pas d'image : on continue sans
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
ld_banques:
        ld hl,noms_banques
        ld c,#C4
ld_ba:  push bc
        push hl
        ld de,PAQUET
        call charge
        pop hl
        pop bc
        jr nc,ld_lecture
        push bc
        push hl
        ld b,#7F                ; la banque dans la fenêtre
        out (c),c
        ld hl,PAQUET
        ld de,FENETRE
        call ld_unlz
        ld hl,FENETRE           ; des écarts aux valeurs
        xor a
ld_so:  add a,(hl)
        ld (hl),a
        inc l
        jr nz,ld_so
        inc h
        jp p,ld_so
        ld bc,#7FC0
        out (c),c
        pop hl
        pop bc
        ld a,(hl)               ; le nom suivant
        inc a
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
        inc c
        ld a,c
        cp #C8
        jr nz,ld_ba
        ld hl,nom_noel          ; la démo
        ld de,PAQUET
        call charge
        jr nc,ld_lecture
        ld hl,nom_bin           ; le programme
        ld de,PROG
        call charge
        jr nc,ld_lecture
        di
ld_quoi:
        ld a,0                  ; (1 dans le fichier NOEL)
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

nom_scr:    db 9,"SERUM.SCR"
nom_noel:   db 8,"NOEL.BIN"
nom_bin:    db 9,"SERUM.BIN"
noms_banques:                   ; banques 4, 5, 6, 7
        db 10,"ONDES1.BIN", 10,"FILTRE.BIN", 10,"ONDES2.BIN", 11,"COURBES.BIN"
txt_128:     db "Il faut un CPC de 128 Ko (6128).",0
txt_lecture: db "La disquette est illisible ou incomplete",0
        include 'loader_inks.asm'
loader_fin:
        assert loader_fin <= #A67C

        save 'build/loader.bin',loader,loader_fin-loader
