"""gen_noel.py : la démo de Noël, dans les 16 Ko que le synthé n'emploie pas (#4000-#7FFF).

Le moteur (gen_moteur.py) joue la mélodie comme si quelqu'un tenait le clavier.
Après chaque onde, au lieu de dessiner l'écran du synthé, il vient ici :

    l'horloge    chaque trajet a une durée connue : le temps est compté, pas mesuré
    la partition au temps voulu, une étape : note, basse, batterie, accord, réglages
    la puce      basse sur la voie A, batterie et accords arpégés sur la voie C
    l'image      de petits travaux, tant qu'il reste du temps (tools/visuel_noel.py)

Une onde qui ne serait pas finie avant le prochain temps n'est pas commencée : la
démo dessine en attendant, et chaque note part à l'heure, à une milliseconde près.

L'unité de temps est la paire de tranches : 128 µs.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import partition as P  # noqa: E402
import tranches as T  # noqa: E402
import visuel_noel as V  # noqa: E402

DEBUT, FIN = 0x4000, 0x8000
T_ENV, T_NOTES = 0x40, 0x41                   # pages : les enveloppes ; périodes, accords, adresses des frappes
QUOTA = 5                                     # travaux par ligne, quand rien ne presse
SECURITE = 5                                  # ce qu'une ligne peut durer de plus que prévu
JAMAIS = 0x3000
VOIX = 70                                     # basse, batterie et accords : au moins toutes les 9 ms
ARPEGE = 116                                  # une note d'accord : 15 ms au moins
LENT = 2                                      # les lignes durent plus longtemps que pour le synthé seul (logT)
RETARD = 55                                   # la première onde d'une note s'entend 7 ms après celle du groupe : il attend
JAM = 24                                      # notes que le groupe laisse à qui joue sur le clavier

# --- ce que voit le moteur, et ce que la partition peut régler (page #1F) ---------------------
VARIABLES = """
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
""" + V.VARIABLES

# --- le programme -----------------------------------------------------------------------------
ENTREE = """
        ld a,(chemin) : ld c,a : ld l,a : ld h,0 : and #FC : rrca : ld e,a : ld d,h : add hl,de : ex de,hl
        ld hl,d_ligne+384 : or a : sbc hl,de     ; la durée de la ligne qui finit : trois tranches par point,
        ld a,c : or a
        .court z
          ld hl,d_silence                        ;   le silence,
        .fin
        dec a
        .court z
          ld hl,d_saute                          ;   ou une onde abandonnée
        .fin
        ld de,(horloge) : ex de,hl : add hl,de : ld (horloge),hl
        ld hl,%d : add hl,de                     ; la prochaine durera autant
        ld a,c : dec a
        .court z
          ld hl,%d                               ; (elle ne tiendrait pas)
        .fin
        ld (besoin),hl
        xor a : ld (chemin),a
        ld a,(etape) : or a : ld a,%d
        .court nz                                ; une note démarre : vite, son onde suivante
          xor a
        .fin
        ld (quota),a : xor a
""" % (SECURITE, JAMAIS, QUOTA)

# A = ce que vient de durer un travail, sans ses morceaux facultatifs (ils sont dans E')
BOUCLE = """
        exx : add a,e : ld e,0 : exx : ld e,a : ld d,0
        ld hl,(horloge) : add hl,de : ld (horloge),hl
        ex de,hl : ld hl,(prochain) : or a : sbc hl,de
        .saut_si m d_temps
        ld b,h : ld c,l : ld hl,(fait) : or a : sbc hl,de
        .saut_si m d_voix
        ld h,b : ld l,c : ld de,(besoin) : or a : sbc hl,de : ld a,(quota)
        .court m                                 ; plus le temps d'une onde : on dessine en attendant
          ld a,1
        .fin
        or a
        .saut_si z d_sortie
        dec a : ld (quota),a
        ld hl,(a_faire) : ld e,(hl) : inc hl : ld d,(hl) : inc hl : ld (a_faire),hl : ex de,hl
"""

SORTIE = """
        ld hl,(prochain) : ld de,(horloge) : or a : sbc hl,de
        ld de,d_ligne+384+%d : or a : sbc hl,de : ld (marge),hl
        .saut m_echange
""" % SECURITE

# Une étape de la partition :  mbdarnnn
#   nnn : la durée jusqu'à la suivante ; m, b, d, a : mélodie, basse, batterie, accord (un octet chacun)
#   r : des réglages : leur nombre, puis (adresse dans la page #1F, valeur)
# 192 + nombre d'étapes, adresse : un passage déjà écrit ; 192, n : l'air n commence
# Une piste (IX) : son prochain instant, sa lecture, les étapes qui restent d'un passage déjà écrit, où revenir.
TEMPS = ("""
        ld hl,0 : ld (besoin),hl : xor a : ld (quota),a
        ld hl,(horloge) : dec hl : ld (fait),hl
        ld ix,(piste) : ld l,(ix+2) : ld h,(ix+3) : ld a,(hl) : cp %d
        .si nc
          inc hl : ld e,(hl) : and 63
          .si nz                                 ; un passage déjà écrit
            inc hl : ld d,(hl) : inc hl : ld (ix+4),a : ld (ix+5),l : ld (ix+6),h : ex de,hl
          .sinon                                 ; un air commence
            ld (porte),a : ld (b_env),a : ld (a_env),a : ld (pistes+4),a : ld (pistes+11),a : ld (pistes+18),a : ld (fin_oui),a
            ld a,e : ld (air),a
            ld hl,d_defauts : ld b,%d : ld d,#1F
            .boucle
              ld e,(hl) : inc hl : ld a,(hl) : inc hl : ld (de),a : dec b
            .jusqua z
            ld a,(air) : add a,a : add a,a : add a,a : ld e,a : ld d,0 : ld hl,airs : add hl,de
            ld e,(hl) : inc hl : ld d,(hl) : inc hl : ld (durees),de : ld e,(hl) : inc hl : ld d,(hl) : inc hl : push de
            ld e,(hl) : inc hl : ld d,(hl) : inc hl : ld (pistes+9),de : ld e,(hl) : inc hl : ld d,(hl) : ld (pistes+16),de
            ld hl,(prochain) : ld (pistes),hl : ld de,%d : add hl,de : ld (pistes+7),hl : ld (pistes+14),hl
            pop hl
          .fin
        .fin
        ld a,(hl) : inc hl : ld iyl,a : rla
        .si c                                    ; la mélodie : 0 la relâche ; + 128 : accent, et tenue
          ld c,(hl) : inc hl : ex de,hl
          ld a,(coup) : ld hl,coup_vu : cp (hl) : ld (hl),a : ex de,hl
          .court nz                              ; quelqu'un joue : le groupe lui laisse la mélodie
            ld a,%d : ld (jam),a
          .fin
          ld a,(jam) : or a
          .si nz
            dec a : ld (jam),a
          .sinon
            ld (fin_oui),a : ld a,c : and 127
            .si nz
              ld b,a : ld a,(note) : cp b
              .court z                           ; la même note : elle repart
                ld a,3 : ld (e1_et),a
              .fin
              ld a,b : ld (note),a : ld a,c : rla : ld a,(n_velo)
              .court c
                ld a,31
              .fin
              ld (velo),a : ld a,128 : ld (porte),a : ld a,1 : ld (neuve),a
              push hl : ld a,(n_porte) : ld l,a : ld h,0 : add hl,hl : add hl,hl : add hl,hl : add hl,hl
              ld de,(prochain) : add hl,de : ld (fin_porte),hl : pop hl
              bit 7,c : ld a,(n_porte)
              .court nz
                xor a
              .fin
              ld (fin_oui),a
            .sinon
              ld (porte),a
            .fin
          .fin
        .fin
        ld a,iyl : and 64
        .si nz                                   ; la basse : 0 l'arrête
          ld a,(hl) : inc hl : ex de,hl : ld b,0 : or a
          .si nz
            ld l,a : ld h,#%02X : ld c,(hl) : inc l : ld b,(hl) : ld (b_per),bc : ld a,1 : ld (b_neuve),a : ld a,(n_basse) : ld b,a
          .fin
          ld a,b : ld (b_env),a : ld hl,(prochain) : ld (b_deb),hl : ex de,hl
        .fin
        ld a,iyl : and 32
        .si nz                                   ; la batterie
          ld a,(hl) : inc hl
""" + V.DECLENCHE.replace("%", "%%") + """
          ex de,hl : ld l,a : ld h,#%02X : ld c,(hl) : inc l : ld b,(hl) : ld (c_env),bc
          ld hl,(prochain) : ld (c_deb),hl : ex de,hl : ld a,1 : ld (c_oui),a : ld a,255 : ld (c_pas),a
        .fin
        ld a,iyl : and 16
        .si nz                                   ; un accord : note (5 bits), sorte (3 bits) ; 0 : silence
          ld a,(hl) : inc hl : ld b,a : and 7 : add a,a : add a,a : add a,%d : ld (a_sorte),a
          ld a,b : and #F8 : rrca : rrca : add a,%d : ld (a_racine),a : ld a,3 : ld (a_rang),a
          ld a,b : or a : ld a,(n_accord)
          .court z
            xor a
          .fin
          ld (a_env),a : ex de,hl : ld hl,(prochain) : ld (a_deb),hl : dec h : dec h : ld (a_der),hl : ex de,hl
        .fin
        ld a,iyl : and 8
        .si nz                                   ; des réglages
          ld b,(hl) : inc hl : ld d,#1F
          .boucle
            ld e,(hl) : inc hl : ld a,(hl) : inc hl : ld (de),a : dec b
          .jusqua z
        .fin
        ld a,(ix+4) : or a
        .si nz                                   ; dans un passage déjà écrit : après sa dernière étape, on revient
          dec a : ld (ix+4),a
          .court z
            ld l,(ix+5) : ld h,(ix+6)
          .fin
        .fin
        ld (ix+2),l : ld (ix+3),h
        ld a,iyl : and 7 : add a,a : ld e,a : ld d,0 : ld hl,(durees) : add hl,de : ld e,(hl) : inc hl : ld d,(hl)
        ld l,(ix+0) : ld h,(ix+1) : add hl,de : ld (ix+0),l : ld (ix+1),h
        ld ix,pistes : ld hl,(pistes) : ld de,(pistes+7) : or a : sbc hl,de : add hl,de      ; laquelle ensuite ?
        .court p
          ex de,hl : ld ix,pistes+7
        .fin
        ld de,(pistes+14) : or a : sbc hl,de : add hl,de
        .court p
          ex de,hl : ld ix,pistes+14
        .fin
        ld (prochain),hl : ld (piste),ix
""") % (P.RENVOI, len(P.DEFAUTS), RETARD, JAM, T_NOTES, T_NOTES, P.OU_ECARTS, P.offset_note(P.ACCORD_0))

# Le temps passé depuis le début d'une note -> le volume, dans son enveloppe de 32 cases de 16 ms
VOLUME = """
        ld hl,(instant) : ld de,(%s_deb) : or a : sbc hl,de : add hl,hl : sbc a,a : or h : ld b,31
        .min b
        ld hl,%s_env : or (hl) : ld l,a : ld h,#%02X : ld a,(hl) : ld hl,%s_vol : cp (hl)
        .si nz
          ld (hl),a : ld d,a : ld c,%d
          .appel m_ay
        .fin
"""

LES_VOIX = """
        ld hl,(instant) : ld de,%d : add hl,de : ld (fait),hl
        ld hl,(n_pas) : ld a,h : or l
        .si nz                                   ; une rampe
          ld b,h : ld c,l : ld a,(n_ou) : ld e,a : ld d,#1F : ld a,(de) : ld h,a : ld a,(n_reste) : ld l,a : add hl,bc
          sbc a,a : xor b : ld c,a : ld a,l : ld (n_reste),a      ; débordement ?
          ld a,(n_fin) : ld l,a : ld a,h : cp l : sbc a,a : xor b : cpl : or c : and 128
          .court nz                              ; arrivé
            ld h,l : ld bc,0 : ld (n_pas),bc
          .fin
          ld a,h : ld (de),a : ld a,1 : ld (regles),a
        .fin
        ld a,(fin_oui) : or a
        .si nz                                   ; la note de la mélodie est-elle finie ?
          ld hl,(instant) : ld de,(fin_porte) : or a : sbc hl,de
          .si p
            xor a : ld (fin_oui),a : ld a,(coup) : ld hl,coup_vu : cp (hl)
            .court z
              xor a : ld (porte),a
            .fin
          .fin
        .fin
        ld a,(b_neuve) : or a
        .si nz                                   ; la basse
          xor a : ld (b_neuve),a : ld hl,(b_per) : ld d,l : ld c,a
          .appel m_ay
          ld d,h : inc c
          .appel m_ay
        .fin
""" % VOIX + VOLUME % ("b", "b", T_ENV, "b", 8) + """
        ld a,(c_oui) : or a
        .si nz                                   ; la batterie : un pas toutes les 8 ms, ou 33
          ld hl,(instant) : ld de,(c_deb) : or a : sbc hl,de : ld de,(c_env) : ld a,(de) : inc de : ld b,a : rla
          .court nc
            add hl,hl : add hl,hl
          .fin
          ld a,b : and 127 : ld c,a : ld a,(c_pas) : inc a : ld a,h
          .court z                               ; (son premier pas, même en retard)
            xor a
          .fin
          cp c
          .si c
            ld hl,c_pas : cp (hl)
            .si nz
              ld (hl),a : ld c,a : add a,a : add a,c : ld l,a : ld h,0 : add hl,de
              ld a,(hl) : inc hl : ld ixl,a : ld a,(hl) : inc hl : ld ixh,a : ld d,(hl)
              ld a,ixl : and 32
              .si z                              ; du bruit
                ld c,6
                .appel m_ay
              .fin
              ld a,ixl : and 64
              .si z                              ; une hauteur
                ld a,ixh : ld l,a : ld h,0 : rla
                .court c
                  res 7,l : add hl,hl : add hl,hl : add hl,hl : add hl,hl
                .fin
                ld d,l : ld c,4
                .appel m_ay
                ld d,h : inc c
                .appel m_ay
              .fin
              ld a,ixl : and 32 : or #1A : ld d,a : ld a,ixl : and 64
              .court nz
                set 2,d
              .fin
              ld a,(c_mel) : cp d
              .si nz
                ld a,d : ld (c_mel),a : ld c,7
                .appel m_ay
              .fin
              ld a,ixl : and 15 : ld d,a : ld (a_vol),a : ld c,10
              .appel m_ay
            .fin
          .sinon                                 ; finie : la voie C revient aux accords
            xor a : ld (c_oui),a : ld d,#3A : ld a,d : ld (c_mel),a : ld c,7
            .appel m_ay
          .fin
        .fin
        ld a,(c_oui) : or a
        .si z                                    ; les accords
""" + VOLUME % ("a", "a", T_ENV, "a", 10) + """
          ld hl,(instant) : ld de,(a_der) : or a : sbc hl,de : ld de,%d : or a : sbc hl,de
          .si nc                                 ; la note suivante
            ld hl,(instant) : ld (a_der),hl : ld a,(a_rang) : inc a : and 3 : ld (a_rang),a
            ld hl,a_sorte : add a,(hl) : ld l,a : ld h,#%02X : ld a,(hl) : ld hl,a_racine : add a,(hl) : ld l,a : ld h,#%02X
            ld d,(hl) : inc l : ld h,(hl) : ld c,4
            .appel m_ay
            ld d,h : inc c
            .appel m_ay
          .fin
        .fin
""" % (ARPEGE, T_NOTES, T_NOTES)

# Entre les oscillateurs et le filtre, juste avant que la première onde d'une note se mette à
# jouer : la basse, la batterie et les accords, une seconde fois.
MILIEU = """
        ld a,(m_fe+1) : and #FC : cpl : srl a : ld e,a : ld d,0 : ld hl,(horloge) : add hl,de
        exx : ld a,e : exx : ld e,a : add hl,de : ld de,d_debut : add hl,de : ld (instant),hl
""" + """
        ld hl,(instant) : ld de,(prochain) : or a : sbc hl,de
        .si p
          .appel v_temps
        .fin
""" * 2 + """
        ld hl,(instant) : ld de,(fait) : or a : sbc hl,de
        .si p
          .appel v_voix
        .fin
        ld ix,(m_sx) : ld iy,(m_sy)
        .saut m_reprise
"""

# ESC : retour au synthé ; ESPACE : l'air suivant
CLAVIER = """
        ld e,#48
        .appel m_touches
        and 4 : jp z,d_retour
        ld e,#45
        .appel m_touches
        and 128 : ld hl,espace : cp (hl) : ld (hl),a
        .si nz
          or a
          .si z
            ld a,(air) : inc a : cp %d
            .court z
              xor a
            .fin
            ld (vers_air+1),a : ld hl,vers_air : ld (pistes+2),hl : xor a : ld (pistes+4),a
            ld hl,(horloge) : ld (prochain),hl : ld (pistes),hl : ld hl,pistes : ld (piste),hl
          .fin
        .fin
"""

class Demo:
    """Les morceaux de la démo ; chaque travail compte sa propre durée."""
    def __init__(self, c, nb_airs):
        self.c, self.nb_airs, self.travaux = c, nb_airs, []

    def poser(self):
        c, d = self.c, self.c.durees
        c.appels, c.compter, c.tasse = 2, True, True
        c.sous("v_voix", 33, LES_VOIX)
        c.sous("v_temps", 33, TEMPS)
        for nom, texte in V.SOUS:
            c.sous(nom, 33, texte)
        t = c.entree("d_ecran", c.points["d_ecran"][0])
        c.controle(ENTREE)
        c.point("d_boucle")
        d["entree"], self.t0 = c.t - t, c.t
        c.controle(BOUCLE)
        c.instr("jp (hl)")
        self.p, self.tour = c.phase, c.t - self.t0
        self.morceau("d_temps", ".appel v_temps")
        self.morceau("d_voix", "ld hl,(horloge) : ld (instant),hl\n.appel v_voix")
        t = c.entree("d_milieu", c.points["d_milieu"][0])
        c.controle(MILIEU)
        milieu = c.t - t - d["t_milieu"] - d["court"]      # ce que ce détour ajoute à une ligne
        t = c.entree("d_sortie", c.points["d_sortie"][0])
        c.controle(SORTIE)
        d["sortie"] = c.marques["d_sortie"] - self.t0 + c.t - t
        self.travail("j_clavier", CLAVIER % self.nb_airs)
        for nom, texte in V.TRAVAUX.items():
            self.travail(nom, texte)
        fixe = d["entree"] + d["sortie"] + d["porte"]
        c.durer("q_perdu1", d["debut"] + d["perdu"])       # une note du clavier MIDI interrompt une onde (gen_moteur.py)
        c.durer("q_perdu2", d["filtre"] + milieu + d["perdu"] + 2 * T.PAIRE)
        d["ligne"] += milieu
        d["debut"] = (d["sortie"] + d["debut"]) // T.PAIRE + 1
        for nom in "silence", "saute", "ligne":
            n = fixe + d[nom]
            assert n % T.PAIRE == 0, (nom, n)
            d[nom] = n // T.PAIRE

    def morceau(self, nom, texte):
        """Une suite de la boucle, atteinte par un saut."""
        c = self.c
        t = c.entree(nom, c.points[nom][0])
        c.controle(texte + "\nld a,q_%s\n.saut d_boucle" % nom)
        c.durer("q_" + nom, c.marques[nom] - self.t0 + c.t - t)

    def travail(self, nom, texte):
        """Un travail de la liste, atteint par jp (hl)."""
        c = self.c
        t = c.entree(nom, self.p)
        c.controle(texte + "\nld a,q_%s\n.saut d_boucle" % nom)
        c.durer("q_" + nom, self.tour + c.t - t)
        self.travaux.append(nom)


def noel(c):
    import musique
    c.demo = Demo(c, len(musique.AIRS))
    c.demo.poser()


ETAT = """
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
""" + V.ETAT + """
etat_fin:
          assert etat>>8 == etat_fin>>8
"""
INITIAL = {"piste": "lo(pistes)", "piste+1": "hi(pistes)", "pistes+2": "lo(vers_air)", "pistes+3": "hi(vers_air)", "vers_air": P.RENVOI,
           "a_faire": "lo(travaux)", "a_faire+1": "hi(travaux)", "b_vol": 255, "a_vol": 255, **V.INITIAL}

# ce que la démo change dans le moteur : des sauts vers elle, et des lignes un peu plus longues
ECHANGES = [("noel", 1)] + [("%s+%d" % (ou, k), x) for ou, vers in (("m_porte", "m_noel"), ("m_mil", "m_milieu"))
                            for k, x in enumerate(("#C3", "lo(%s)" % vers, "hi(%s)" % vers))] + [
    ("m_ja%d+%d" % (n, k + 1), "%s(m_perdu)" % x) for n in (1, 2) for k, x in enumerate(("lo", "hi"))] + [
    ("m_puce", "#AF"), ("m_brp+1", 11), ("m_lent+1", LENT)]


PAGE_EN_BAS = 17          # la page de texte qui occupe les derniers octets libres de la partie basse


def en_bas():
    import musique
    return V.page(PAGE_EN_BAS, musique.PAGES[PAGE_EN_BAS])


def tout(c):
    """Le contenu de la mémoire #4000-#7FFF, en assembleur."""
    import musique
    lignes, taille = P.compiler(musique.AIRS)
    d = c.durees
    r = ["; --- la démo de Noël : tables, programme, partition, images (tools/gen_noel.py) ---"]
    r += ["%-9s equ %d" % ("d_" + n, d[n]) for n in ("ligne", "saute", "silence", "debut")]
    t, k = P.tables(T_ENV, T_NOTES), len(P.FRAPPES)
    r += t[:-k] + ["initial:  db " + ",".join("lo(%s),%s" % x for x in INITIAL.items()) + ",#FF", "        assert $ <= #%04X" % (V.T_VIS << 8)]
    pages, reste = V.tables(V.listes(ECHANGES))
    r += pages + ETAT.split("\n") + t[-k:] + reste
    r += ["m_noel_code:"] + c.noel + ["m_noel_prog:"] + V.programme(ECHANGES) + ["m_noel_part:"] + lignes
    return "\n".join(r + ["m_noel_donnees:"] + V.donnees(musique.PAGES, PAGE_EN_BAS) + ["m_noel_fin:"])
