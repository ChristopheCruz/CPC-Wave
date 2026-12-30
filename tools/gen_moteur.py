"""gen_moteur.py : écrit src/moteur.asm, le moteur sonore joué en direct.

Le principe
-----------
Toutes les 64 µs, le « noyau » (24 NOP) envoie un point de l'onde à la puce
sonore : 15 625 points par seconde.  Dans les 40 NOP qui restent, le programme
écoute le clavier et prépare l'onde suivante.  tools/tranches.py glisse le noyau
entre les instructions.  Une « tranche » = 64 NOP.

Une « ligne » du moteur :
    échange    une impulsion sur STROBE ; si BUSY répond 0, 24 bits à lire
    contrôle   note, enveloppes, LFO, modulations, hauteur
    puce       sous-basse et bruit, si leurs réglages ont changé
    oscillateurs, filtre   une onde de M points : 3 tranches par point
    relais     la nouvelle onde prend la suite de celle qui joue
    écran et clavier du CPC, un peu à la fois
Pendant les longs calculs, le programme regarde BUSY sans arrêt : une note qui
attend interrompt tout (l'alarme).

La première onde d'une note est toujours à mi-cadence : 7 812 points par seconde.
Le filtre calcule alors un point pendant que la puce en joue un, donc la note
part dès le premier point.  Au-dessus du ré 3, la deuxième onde prend le relais à
pleine cadence, au même endroit du cycle.

Les sons à accords n'ont ni table d'ondes ni filtre : après le contrôle, le
programme part dans tools/gen_accords.py au lieu de calculer une onde.

Le noyau suit une liste chaînée, dans l'autre jeu de registres :
    HL' = page LIEN + numéro du point ; LIEN[i] = numéro du point suivant ;
          l'onde est dans la page d'après (ONDE) ; C' = #80
Deux ondes se partagent ces pages : l'une joue, l'autre se calcule.  Un niveau
négatif met à 1 le bit 4 du registre de volume : la puce prend alors le volume de
son enveloppe, arrêtée à 0.  Le silence ne coûte donc aucun test.

    python tools/gen_moteur.py       (RASM=chemin de l'assembleur)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import courbes as K  # noqa: E402
import gen_accords as A  # noqa: E402
import gen_ecran as E  # noqa: E402
import gen_fenetre as F  # noqa: E402
import tranches as T  # noqa: E402
from sons import CHAMPS, LG, LG_NOM  # noqa: E402

SORTIE = os.path.join(ROOT, "src", "moteur.asm")

# --- la mémoire, en pages de 256 octets ------------------------------------------------
SORTIE0 = 0x20                # niveaux et erreurs : 3 gains x 4 atténuations, 2 pages chacun
FORME0 = 0x38                 # 4 saturations
LIEN, ONDE, RAW = 0x3C, 0x3D, 0x3E    # la liste chaînée, les ondes, l'onde avant le filtre
Q0 = 0x80                     # 16 tables q du filtre
CRC = 0x90                    # contrôle des messages
PILE = 0xC000
# la banque 7, vue en #4000-#7FFF pendant le contrôle
SQ, X, ATTAQUE, DECLIN, EXPO, LFO0, DIVERS, REPLI = 0x40, 0x41, 0x43, 0x44, 0x45, 0x46, 0x4C, 0x4D
INVERSE, COUPURE = 0x00, 0x80 # dans la page DIVERS
RESON, RESON_G = 0x4E, 0x7E   # 16 résonances x 32 coupures -> la table d'amortissement ; _G : notes graves
HAUT_DEMI, HAUT_PLEIN = 0x5000, 0x6210        # hauteurs : 16 octets par huitième de demi-ton
SONS, NB_SONS = F.SONS, 128   # 8 banques de 16 sons, 64 octets par son ; mémoire normale
HAUT, FIN_HAUT = 0x9100, 0xA400               # la partie haute du programme
COURBES, FIN_COURBES = E.FIN, 0xBF00          # le tracé des courbes ; la pile est au-dessus
VARS = 0x1F00                 # les variables, après la partie basse

NON = "ld b,#E6"              # le noyau écrit aussi sur le port imprimante : STROBE
# un coup de plus après chaque échange, si c'est un son à accords : « donne-moi chaque touche »
ENCORE = "&m_fr%d ld b,#F6"    # (#E6 pendant les accords)
LIT_BUSY = ["ld a,#F5", "in a,(#FF)", "ld e,a"]
P_CTL = 100                   # phase où commence le contrôle


def alarme(n):
    """9 NOP : BUSY à 0 = une note attend.  Alarme coupée : jp p devient ld bc."""
    return ["ld a,#F5", "in a,(#FF)", "add a,a", "&m_al%d jp p,m_alarme%d" % (n, n)]


# --- morceaux de contrôle ----------------------------------------------------------------
def pas(vitesse):
    """DE = l'avance d'une phase à cette ligne ; C = logT (gardé)."""
    return """
        ld a,(%s) : add a,c : ld l,a : ld h,#%02X : ld e,(hl) : inc h : ld d,(hl)
    """ % (vitesse, X)


# A = D x E / 32, signé ; |D| + |E| <= 127 ; perd B et HL
FOIS = """
        ld a,d : add a,e : ld l,a : ld h,#%02X : ld b,(hl)
        ld a,d : sub e : ld l,a : ld a,b : sub (hl)
""" % SQ


def fois(source, quantite):
    return """
        ld a,(%s) : ld d,a : ld a,(%s) : ld e,a
    """ % (source, quantite) + FOIS


def somme(champs):
    """C = la somme de trois modulations (elle tient sur 8 bits : tools/sons.py)."""
    e, l, m = champs
    return fois("e2", e) + "ld c,a" + fois("lfo", l) + "add a,c : ld c,a" + fois("mol", m) + "add a,c : ld c,a"


# après une addition : 127 si elle déborde vers le haut, 0 vers le bas
SATURE = """
        .court pe
          add a,a : sbc a,a : and #7F
        .fin
"""


def duree_reglee(champ, reglage):
    """A = la vitesse du son, corrigée par le clavier MIDI (64 = rien)."""
    return """
        ld a,(ctl+%d) : srl a : ld b,a : ld a,(%s) : add a,32 : sub b : ld b,33
        .max b
    """ % (reglage, champ)


def image(o):
    """La page de l'image de l'oscillateur o : sa position + C, entre 0 et le maximum."""
    return """
        ld a,(n_%sbase) : add a,c
    """ % o + SATURE + """
        .court m
          xor a
        .fin
        ld b,a : ld a,(s_%smax)
        .min b
        srl a : ld hl,s_%spage : add a,(hl)
        ld (m_f%s1+1),a : ld (m_f%s2+1),a : ld (m_f%s3+1),a : ld (m_f%s4+1),a
    """ % ((o,) * 6)


BANQUE7 = "ld bc,#7FC7 : out (c),c"

RECU = """                              ; un message juste : C = octet 1, H = octet 2
        ld a,c : ld b,h : add a,a
        .si c                           ; un réglage (molette, volume, programme...)
          ld a,c : and 15 : ld l,a : ld h,ctl/256 : ld (hl),b
          %s
          .appel m_reglages
        .sinon                          ; une note : 0nnnnnnn gttvvvvv
          ld a,(poly) : or a
          .si nz                        ; son à accords : chaque touche compte
            ld hl,(ev_dit) : ld (ev_dit),bc : or a : sbc hl,bc
            .si nz                      ; (la même deux fois : l'accusé de réception s'est perdu)
              ld a,b : and 31 : or 32 : bit 7,b
              .court z
                ld a,64
              .fin
              ld d,a : ld e,c : ld (ev_midi),de : ld (po_lu),a
              ld a,(carte) : cp 3
              .si c                     ; (l'ancien Pro Micro ne dit que la dernière note : une seule voix)
                ld a,d : and 32 : ld hl,ev_tout : or (hl) : ld (hl),a
              .fin
            .fin
            .saut m_ctl
          .fin
          ld a,b : and #60 : ld hl,coup : ld e,(hl) : ld (hl),a
          xor e : ld e,a                ; change à chaque note enfoncée, mais ne compte que
          ld a,(note) : xor c : or e : ld e,a       ;   jusqu'à quatre : une autre hauteur est neuve aussi
          ld a,b : and 128 : ld (porte),a
          .si nz
            ld a,e : or a
            .si nz
              ld a,c : ld (note),a
              ld a,b : and 31 : ld (velo),a
              ld a,1 : ld (neuve),a
            .fin
          .fin
        .fin
        .saut m_ctl
""" % BANQUE7

RIEN = """
        .saut m_ctl
"""

RATE = """                              ; contrôle faux : on réessaiera à la ligne suivante
        ld a,(m_masque+1) : or a
        .si nz                          ; (un appel à l'aveugle a le droit d'échouer)
          ld a,1 : ld (rate),a
          ld hl,echecs : inc (hl) : ld a,(hl) : cp 20
          .court nc
            xor a : ld (lien_ok),a : ld (hl),a
          .fin
        .fin
        .saut m_ctl
"""

# Les réglages du clavier MIDI : recalculés seulement quand ils changent.
REGLAGES = """
        ld a,(ctl+8) : or a
        .court nz                       ; le Pro Micro vient d'arriver : aucune note tenue,
          ld (carte),a : ld (ev_tout),a : xor a : ld (ctl+8),a : ld (porte),a : dec a : ld (coup),a       ; la prochaine sera neuve
        .fin
        ld a,(ctl+1) : srl a : ld (mol),a : ld d,a       ; molette de modulation
        ld a,(s_vibmol) : ld e,a
""" + FOIS + """
        srl a : ld b,a : ld a,(s_vib) : add a,b : ld b,63
        .min b
        ld (vibp),a
        ld a,(ctl+4) : srl a : sub 32 : ld (coupe_m),a   ; coupure
        ld a,(ctl+5) : sub 64 : sra a : sra a : sra a : ld hl,s_q : add a,(hl)       ; résonance
        .court m
          xor a
        .fin
        ld b,14
        .min b
        rrca : rrca : rrca : ld l,a : and 1 : add a,#%02X : ld h,a : ld a,l : and #E0 : ld l,a
        ld a,(demi) : neg : and #%02X : or h : ld h,a : ld (reson_p),hl
        ld a,(ctl+3) : cpl : and 127 : srl a : srl a : ld (att_vol),a                 ; volume
""" % (RESON, RESON_G - RESON)
assert (RESON | 1) & (RESON_G - RESON) == 0

# De temps en temps, deux échanges de suite vont au bout quoi que réponde BUSY :
# le Pro Micro reconnaît ainsi le synthé, au démarrage ou s'il a été débranché.
# Et le temps que l'écran a pris à la ligne d'avant, en paires de tranches : IYL a compté à rebours depuis « budget ».
VEILLE = """
        ld a,(budget) : sub iyl : ld (passe),a
        ld hl,veille : dec (hl) : ld a,(hl) : cp 2
        ld a,#40
        .court c
          xor a
        .fin
        ld (m_masque+1),a
        %s
""" % BANQUE7


def son_nouveau():
    return """
        ld a,(ctl+2) : and #%02X : ld hl,son : cp (hl)
        .si nz                          ; un autre son : le voici
          ld (hl),a
          ld h,a : ld l,0 : srl h : rr l : srl h : rr l
          ld de,#%04X : add hl,de : ld de,s_%s : ld bc,#7FC0 : out (c),c
          %s
          xor a : ld (modif),a : ld (edite),a : ld h,a : ld l,a : inc a : ld (maj),a
          ld (m_sx),hl : ld (m_sy),hl   ; (le filtre repart de zéro : celui d'avant pouvait être bien plus fermé)
          ld a,#40 : ld (m_masque+1),a : ld hl,veille : set 2,(hl)      ; pas de lecture à l'aveugle tout de suite : le Pro Micro doit savoir si ce son est à accords
          %s
        .fin
        ld a,(maj) : or a
        .si nz                          ; ses réglages ont changé (tools/gen_fenetre.py en modifie aussi)
          xor a : ld (maj),a
          ld a,(s_lfof) : add a,#%02X : ld (m_lfo+1),a
          .appel m_reglages
        ld a,(s_banque) : or a
        .si nz
          ld (m_bk+1),a
          ld a,(s_forme) : add a,#%02X
          ld (m_fo1+1),a : ld (m_fo2+1),a : ld (m_fo3+1),a : ld (m_fo4+1),a
          ld a,(s_type) : rrca : rrca : rrca : xor #FD : ld (m_type),a              ; ld a,iyh ou ld a,ixh
          ld a,(s_brp) : ld d,a : ld c,6
          .appel m_ay
          ld a,(s_abase) : srl a : ld hl,s_apage : add a,(hl) : ld (m_fa1+1),a      ; au silence rien ne se calcule :
          ld a,(s_bbase) : srl a : ld hl,s_bpage : add a,(hl) : ld (m_fb1+1),a      ;   de quoi montrer ce son
          ld a,(s_coupe) : ld hl,dcad : add a,(hl) : ld b,63
          .min b
          or #%02X : ld l,a : ld h,#%02X : ld b,(hl)
          ld a,b : and #FE : add a,#40 : ld (m_fl2+1),a
          srl b : ld hl,(reson_p) : ld a,l : add a,b : ld l,a : ld a,(hl) : ld (m_flq+1),a
          ld a,(porte) : or a
          .si nz                        ; une note est tenue : elle suit
            ld a,1 : ld (neuve),a
            ld a,(e1_et) : cp 2
            .si z
              ld hl,(s_dec) : ld a,l : ld (e1_vit),a : ld a,h : ld (e1_max),a
            .fin
            ld a,(e2_et) : cp 2
            .si z
              ld a,(s_dec2) : ld (e2_vit),a : ld a,(s_sus2) : ld (e2_cible),a : ld b,a : ld a,63 : sub b : ld (e2_ecart),a
            .fin
          .fin
        .fin
        .fin
        ld a,(s_banque) : or a
        .saut_si z m_poly               ; un son à accords : la suite est dans tools/gen_accords.py
    """ % (NB_SONS - 1, SONS, CHAMPS[0], "\n".join(["ldi"] * (LG + LG_NOM)), BANQUE7, LFO0, FORME0, COUPURE, DIVERS)


def note_neuve():
    demi, plein = [(((t - 128 * (n[0] - K.MARGE)) & 0xFFFF), 2 * n[1] << 8 | 2 * n[0])
                   for t, n in ((HAUT_DEMI, K.DEMI), (HAUT_PLEIN, K.PLEIN))]
    return """
        ld a,(neuve) : or a
        .si nz
          xor a : ld (neuve),a : ld (muet),a : ld (gr_k),a : ld (passe),a : inc a : ld (etape),a
          ld a,8 : ld (premiere),a : ld a,10 : ld (dcad),a
          ld a,(note) : ld (v_note),a
          ld hl,s_transp : add a,(hl) : ld l,a : ld h,#%02X : ld a,(hl) : ld (nf),a
          add a,a : ld d,a : ld e,0 : ld (cible),de
          cp %d
          ld hl,#%04X : ld bc,#%04X : ld a,1          ; mi-cadence
          .court nc
            ld hl,#%04X : ld bc,#%04X : ld a,0         ; pleine cadence
          .fin
          ld (bornes),bc
          ld (p_table),hl : ld (demi),a
          neg : and #%02X : ld b,a : ld a,(reson_p+1) : and #%02X : or b : ld (reson_p+1),a : ld bc,(bornes)
          ld a,(e1_et) : dec a : cp 2 : sbc a,a : ld (liee),a     ; #FF : une note était tenue
          ld hl,s_gliss : and (hl) : ld hl,(haut)
          .court z                      ; pas de glissé : tout de suite à la hauteur
            ld h,d : ld l,e
          .fin
          ld a,h : cp c
          .court c                      ; (dans la table)
            ld h,c : ld l,0
          .fin
          ld a,h : cp b
          .court nc
            ld h,b : ld l,0
          .fin
          ld (haut),hl
          ld a,(velo) : ld b,a : ld a,31 : sub b : ld d,a : ld a,(s_vamp) : ld e,a
    """ % (REPLI, 2 * K.BASCULE, *demi, *plein, RESON_G - RESON, 255 & ~(RESON_G - RESON)) + FOIS + """
          ld hl,s_vol : add a,(hl) : ld (att_note),a
          ld a,(nf) : sub 48 : ld d,a : ld a,(s_psuivi) : ld e,a
    """ + FOIS + """
          ld b,a : ld hl,s_abase : add a,(hl) : ld (n_abase),a
          ld a,b : ld hl,s_bbase : add a,(hl) : ld (n_bbase),a
          ld a,(nf) : sub 60 : ld d,a : ld a,(s_csuivi) : ld e,a
    """ + FOIS + """
          ld c,a
          ld a,(velo) : sub 16 : ld d,a : ld a,(s_cvel) : ld e,a
    """ + FOIS + """
          add a,c : ld hl,s_coupe : add a,(hl) : ld (coupe_n),a
          ld a,(s_legato) : ld hl,edite : or (hl) : ld (hl),0 : ld hl,liee : and (hl)
          .si z                         ; les enveloppes repartent (sauf si on règle le son)
            ld a,(e1_et) : or a : ld a,(e1_att)
            .court z
              ld a,64
            .fin
            ld l,a : ld h,#%02X : ld h,(hl) : ld l,0 : ld (e1_ph),hl
            ld a,1 : ld (e1_et),a : ld (e2_et),a
            ld a,#%02X : ld (m_e1+1),a
            ld a,64 : ld (e1_max),a
    """ % (DIVERS, ATTAQUE) + duree_reglee("s_att", 6) + """
            ld (e1_vit),a
            ld a,(s_att2) : ld (e2_vit),a
            ld a,(e2) : sub 63 : ld (e2_ecart),a : ld a,63 : ld (e2_cible),a
            ld hl,0 : ld (e2_ph),hl : ld (br_ph),hl : ld (f_ph),hl
            ld a,(s_lforet) : or a
            .court nz
              ld (l_ph),hl
            .fin
            ld a,(s_derive) : or a
            .court z                    ; oscillateurs calés : même départ à chaque note
              ld (derive),hl
            .fin
          .fin
        .fin
    """


def relache():
    return """
        ld a,(porte) : or a
        .si z
          ld a,(e1_et) : dec a : cp 2
          .si c                         ; la touche vient d'être relâchée
            ld a,3 : ld (e1_et),a
            ld a,#%02X : ld (m_e1+1),a
            ld a,(e1_att) : add a,a : add a,a : ld h,a : ld l,0 : ld (e1_ph),hl
            ld a,64 : ld (e1_max),a
    """ % DECLIN + duree_reglee("s_rel", 7) + """
            ld (e1_vit),a
            ld a,(e2) : ld (e2_ecart),a
            xor a : ld (e2_cible),a : ld l,a : ld h,a : ld (e2_ph),hl
            ld a,2 : ld (e2_et),a
            ld a,(s_rel2) : ld (e2_vit),a
          .fin
        .fin
        ld a,(e1_et) : or a
        .si z                           ; silence, et l'onde muette joue déjà : plus de calcul
          ld a,(muet) : or a
          .saut_si nz m_ecran
        .fin
    """


def enveloppes():
    return """
        ld a,(veille) : cp 11           ; (ces lignes-là sont longues)
        .court nc
          sub 8
        .fin
        ld (veille),a
        """ + K.TEMPS_PASSE + """
        srl a : add a,#%02X : ld l,a : ld h,#%02X : ld a,(hl) : add a,8 : ld (logt),a : ld c,a       ; (la table compte par 256 µs : une octave de plus)
    """ % (A.DUREES & 255, A.DUREES >> 8) + pas("e1_vit") + """
        ld hl,(e1_ph) : add hl,de
        .si c                           ; fin d'un segment
          ld a,(e1_et) : dec a
          .si z                         ; attaque -> déclin
            ld a,2 : ld (e1_et),a
            ld a,#%02X : ld (m_e1+1),a
            ld hl,(s_dec) : ld a,l : ld (e1_vit),a : ld a,h : ld (e1_max),a
            ld hl,0
          .sinon                        ; maintien, ou silence
            ld hl,#FFFF
            ld a,(e1_max) : cp 63
            .court nc
              xor a : ld (e1_et),a
            .fin
          .fin
        .fin
        ld (e1_ph),hl : ld l,h : &m_e1 ld h,#%02X : ld b,(hl)
        ld a,(e1_max)
        .min b
        ld (e1_att),a
    """ % (DECLIN, ATTAQUE) + pas("e2_vit") + """
        ld hl,(e2_ph) : add hl,de
        .si c
          ld a,(e2_et) : dec a : ld hl,#FFFF
          .si z                         ; attaque -> déclin
            ld a,2 : ld (e2_et),a
            ld a,(s_dec2) : ld (e2_vit),a
            ld a,(s_sus2) : ld (e2_cible),a : ld b,a : ld a,63 : sub b : ld (e2_ecart),a
            ld hl,0
          .fin
        .fin
        ld (e2_ph),hl : ld l,h : ld h,#%02X : ld d,(hl) : ld a,(e2_ecart) : ld e,a
    """ % EXPO + FOIS + """
        ld hl,e2_cible : add a,(hl) : add a,(hl) : srl a : ld (e2),a
        .appel m_lfos
    """


def lfo():
    """Le LFO et son fondu, pour les deux sortes de sons.  C = logT"""
    return pas("s_lfov") + """
        ld hl,(l_ph) : add hl,de : ld (l_ph),hl
        ld l,h : &m_lfo ld h,#%02X : ld a,(hl) : ld (tmp),a
    """ % LFO0 + pas("s_fondu") + """
        ld hl,(f_ph) : add hl,de
        .court c
          ld hl,#FFFF
        .fin
        ld (f_ph),hl
        ld a,h : srl a : srl a : ld d,a : ld a,(tmp) : ld e,a
    """ + FOIS + """
        sra a : ld (lfo),a
    """


def hauteur():
    return """
        ld hl,(cible) : ld de,(haut) : or a : sbc hl,de
        .si nz                          ; glissé
          ld (ecart),hl
    """ + pas("s_gliss") + """
          ld hl,(ecart) : bit 7,h
          .court z                      ; ce qui restera : 0 si on y est
            or a : sbc hl,de : ld a,h : cpl
          .sinon
            add hl,de : ld a,h
          .fin
          add a,a
          .court nc
            ld hl,0
          .fin
          ex de,hl : ld hl,(cible) : or a : sbc hl,de : ld (haut),hl
        .fin
    """ + fois("lfo", "vibp") + """
        ld l,a : add a,a : sbc a,a : ld h,a
        ld a,(ctl) : sub 128 : ld e,a : add a,a : sbc a,a : ld d,a
        add hl,de : add hl,de : add hl,hl : add hl,hl      ; molette x 8 + vibrato x 4
        ld de,(haut) : add hl,de
        srl h : rr l : srl h : rr l
        ld a,l : and #F0 : ld l,a : ld de,(p_table) : add hl,de
        ld a,(etape) : cp 2
        .court z                        ; la deuxième onde a la hauteur de la première
          ld hl,(entree)
        .fin
        ld (entree),hl
        ld a,(premiere) : or l : ld l,a                    ; + 8 : pour la première onde
        ld a,(hl) : inc l : ld (m_fe+1),a : and #FC : ld (m_bx+2),a
        ld e,(hl) : inc l : ld d,(hl) : inc l : ld (m_sa+1),de
        ld c,(hl) : inc l : ld b,(hl) : inc l : ld (m_pa+1),bc
        ld a,(hl) : inc l : ld (per),a : ld a,(hl) : inc l : ld (per+1),a
        ld a,(hl) : ld (base),a
        ld a,(s_boct) : rra
        .court c                        ; oscillateur B une octave plus haut
          sla e : rl d : sla c : rl b
        .fin
        ld (m_sb+1),de : ld (tmp_h),bc
        ld a,(logt) : ld c,a
    """ + pas("s_derive") + """
        ld hl,(derive) : add hl,de : ld (derive),hl : ld a,h : ld (tmp),a
    """ + fois("lfo", "s_phlfo") + """
        ld hl,tmp : add a,(hl) : ld hl,s_phase : add a,(hl) : ld h,a
        ld a,(derive) : ld l,a : ld bc,(tmp_h) : add hl,bc : ld (m_pb+2),hl
    """


def filtre_reglages():
    return somme(("s_cenv", "s_clfo", "s_cmol")) + """
        ld a,(coupe_n) : ld hl,dcad : add a,(hl) : ld hl,coupe_m : add a,(hl)
    """ + SATURE + "add a,c" + SATURE + """
        .court m
          xor a
        .fin
        or #%02X : ld l,a : ld h,#%02X : ld b,(hl)                    ; ce que le filtre peut faire
        ld a,b : inc a : and #FE : add a,#40 : ld (m_fl1+1),a      ; demi-index : deux tables voisines
        ld a,b : and #FE : add a,#40 : ld (m_fl2+1),a
        srl b : ld hl,(reson_p) : ld a,l : add a,b : ld l,a : ld a,(hl) : ld (m_flq+1),a
    """ % (COUPURE, DIVERS) + somme(("s_penv", "s_plfo", "s_pmol")) + image("a") + """
        ld a,(s_bsuit) : or a
        .court z
          ld c,a
        .fin
    """ + image("b")


def volumes():
    return """
        ld a,(logt) : ld c,a
    """ + pas("s_brd") + """
        ld hl,(br_ph) : add hl,de
        .court c
          ld hl,#FFFF
        .fin
        ld (br_ph),hl
        ld a,h : rrca : rrca : rrca : rrca : and 15 : ld ixl,a
        ld a,(e1_att) : ld b,a : ld a,(e1_et) : or a
        .court z
          ld b,64
        .fin
        ld a,(att_note) : add a,b : ld b,a : ld a,(att_vol) : add a,b : ld c,a
    """ + fois("lfo", "s_trem") + """
        sra a : ld b,a : ld a,e : sub b : add a,c : ld b,64
        .min b
        ld c,a : srl a : srl a : ld (m_n+1),a : ld e,a             ; E : pas de 3 dB
        ld a,c : and 3 : add a,a : ld b,a
        ld a,(s_gain) : add a,a : add a,a : add a,a : add a,b : add a,#%02X : ld (m_so+1),a
        ld a,(s_sub) : sub e            ; la sous-basse suit le volume
        .court c
          xor a
        .fin
        ld c,a
        ld a,ixl : add a,e : ld b,a : ld a,(s_bruit) : sub b
        .court c
          xor a
        .fin
        ld b,a
        ld hl,(per) : ld a,(s_suboct) : rra
        .court nc
          srl h : rr l
        .fin
        ld de,(e_ay) : ld (e_ay),hl : or a : sbc hl,de : ld a,h : or l : ld d,a
        ld hl,(e_ay+2) : ld (e_ay+2),bc : or a : sbc hl,bc : ld a,h : or l : or d
        .si nz                          ; quelque chose a changé
          .appel m_salve
        .fin
    """ % SORTIE0


def reglage_boucles():
    """Ce que les boucles ont besoin de savoir de cette ligne."""
    return """
        ld a,(m_fin) : ld c,a           ; la fin de la moitié qui joue : 127 ou 255
        and #80 : rrca : xor #FB : ld (m_moitie+1),a
        ld a,c : cpl : and #80 : ld b,a
        ld a,(m_fe+1) : and #7F : or b : ld (m_deb),a : ld (m_dep3+1),a
        ld a,c : xor #80 : ld (m_dep1+1),a : ld (m_dep2+1),a
        ld a,(lien_ok) : ld b,a : ld a,(rate) : cpl : and b : ld a,#01
        .court nz
          ld a,#F2                      ; l'alarme : ld bc,nn devient jp p,nn
        .fin
        ld (m_al1),a : ld c,a
        xor a : ld (rate),a
        ld a,(m_flq+1) : and 15 : sub 15 : ld d,a : ld a,(etape) : dec a : or d
        .court z                        ; une note commence, le filtre grand ouvert : ce qui restait dedans pourrait déborder
          ld h,a : ld l,a : ld (m_sx),hl : ld (m_sy),hl
        .fin
        ld hl,m_flt
        ld a,(etape) : dec a
        .court z                        ; première onde : elle part au premier point,
          ld hl,m_depart : ld c,#01     ;   et rien ne l'interrompt
        .fin
        ld (m_suite+1),hl : ld a,c : ld (m_al2),a
    """


# --- le programme --------------------------------------------------------------------------
class Moteur(T.Tranches):
    def __init__(self, connues, fenetre=()):
        super().__init__()
        self.connues = connues                # les retenues du passage précédent
        self.fenetre = fenetre                #   celles qui habitent la fenêtre #4000
        self.bas, self.fen, self.haut, self.courbes = self.l, [], [], []       # quatre morceaux de mémoire
        self.phases = {}

    def patchs(self, liste, code):
        met = lambda l: "\n".join("ld (%s),a" % e for e in l)                 # noqa: E731
        t = "ld a,#%02X\n" % code + met(e for e in liste if e not in self.fenetre)
        dedans = [e for e in liste if e in self.fenetre]
        if dedans:                            # (pour les atteindre : la mémoire normale)
            t += "\nld bc,#7FC0 : out (c),c\n" + met(dedans) + "\n" + BANQUE7
        return t

    def entree(self, nom, phase):
        """Commence un morceau à une phase donnée."""
        self.t += (phase - self.phase) % T.PAIRE + T.PAIRE
        self.etiquette(nom)

    def echange(self):
        """25 impulsions au plus, une par tranche ; la réponse est lue 40 µs après."""
        bit = ["rl e", "rl e", "adc hl,hl", "rl c"]
        self.point("m_echange")
        self.tranche([], LIT_BUSY, strobe=NON)
        self.noyau()
        self.dire(["ld d,12", "ld a,e", "&m_masque and #40", "jp nz,m_rien"])
        self.phases["m_rien"] = self.phase
        self.nops(T.PAIRE - self.phase)
        self.etiquette("m_bits")
        self.tranche(bit, LIT_BUSY, strobe=NON)
        self.tranche(bit + ["dec d"], LIT_BUSY + ["jp nz,m_bits"], strobe=NON)
        self.tranche(bit + ["ld a,c", "xor #5A", "ld e,a", "ld d,#%02X" % CRC, "ld a,(de)", "xor h", "ld e,a",
                            "ld a,(de)", "cp l"], ["jp nz,m_rate"])
        self.tranche(["ld a,1", "ld (lien_ok),a", "dec a", "ld (echecs),a"], strobe=NON)      # l'accusé de réception
        self.noyau(strobe=ENCORE % 2)
        self.serrer(True)
        self.controle(RECU)
        self.serrer(False)
        self.entree("m_rate", T.TRANCHE)
        self.noyau()
        self.serrer(True)
        self.controle(RATE)
        self.serrer(False)
        self.entree("m_rien", self.phases["m_rien"])
        self.vers_debut()
        self.noyau(strobe=ENCORE % 1)
        self.controle(RIEN)

    def oscillateurs(self):
        """Quatre points en quatre tranches : image A + image B, puis la saturation."""
        def p(n):
            return ["add hl,de", "&m_fa%d ld b,0" % n, "ld c,h", "ld a,(bc)", "ld (m_t%d+1),a" % n,
                    "add iy,sp", "&m_fb%d ld b,0" % n, "ld c,iyh", "ld a,(bc)", "&m_t%d add a,0" % n, "ld c,a",
                    "&m_fo%d ld b,0" % n, "ld a,(bc)", "ld (ix+0),a", "inc ixl"]
        self.etiquette("m_raw")
        self.tranche(p(1) + p(2)[:1])
        self.tranche(p(2)[1:] + p(3)[:3])
        self.tranche(p(3)[3:], alarme(1))
        self.tranche(p(4), ["jp nz,m_raw"])

    def filtre(self):
        """Un point en deux tranches.  IX = passe-bande, IY = passe-bas (8 bits après la virgule) :
             bas += f x bande ; haut = entrée - bas - q x bande ; bande += f x haut
        puis le niveau de la puce ; une part de l'erreur d'arrondi (A') passe au point suivant (ondes.table_sortie)."""
        self.etiquette("m_flt")
        self.tranche(["ld a,ixh", "ld l,a", "&m_fl1 ld h,0", "ld c,(hl)", "inc h", "ld b,(hl)", "add iy,bc",
                      "&m_flq ld h,0", "ld a,(de)", "sub iyh", "add a,(hl)",
                      "ld l,a", "&m_fl2 ld h,0", "ld c,(hl)", "inc h", "ld b,(hl)", "add ix,bc"])
        self.urgent = [len(self.retenues)]
        self.tranche(["&m_type ld a,iyh", "ld l,a", "ex af,af'", "add a,l", "ld l,a", "&m_so ld h,0", "ld c,(hl)",
                      "inc h", "ld a,(hl)", "ex af,af'", "ld a,c", "&m_n sub 0", "dec d", "&m_moitie res 7,e",
                      "ld (de),a", "set 7,e", "inc d"] + alarme(2), ["inc e", "&m_suite jp nz,m_flt"])
        self.phases["m_alarme2"] = 64 + T.SIMPLE + 23 + 2 + 9

    def alarmes(self):
        """Une note attend : on abandonne l'onde en cours de calcul."""
        self.entree("m_alarme1", T.TRANCHE)
        self.tranche(["ld sp,#%04X" % PILE, "ld a,(budget)", "ld iyl,a"], ["jp m_echange"])
        self.entree("m_alarme2", self.phases["m_alarme2"])
        self.nops(T.PAIRE - self.phase)
        self.tranche(["ld a,(budget)", "ld iyl,a"])       # (IY servait au filtre)
        self.tranche([], ["jp m_echange"])

    def depart(self):
        """Le premier point d'une note est prêt : elle joue tout de suite, à mi-cadence."""
        self.entree("m_depart", 0)
        ici = len(self.retenues)
        self.tranche(["ld a,#7E", "ld (m_impair),a"] + ["ld (m_h%d),a" % n for n in self.urgent + [ici]])
        self.tranche(["exx", "&m_dep1 ld l,0", "exx", "ld hl,m_flt", "ld (m_suite+1),hl",
                      "&m_dep2 ld hl,#%02X00" % LIEN, "&m_dep3 ld (hl),0", "ld a,l", "ld (m_fin),a"], ["jp m_flt"])
        self.urgent.append(ici)

    def salve(self):
        """R0, R1 (période de la sous-basse), R8 (son volume), R10 (bruit) <- e_ay :
        une écriture par paire de tranches."""
        def corps():
            for k, reg in enumerate((0, 1, 8, 10)):
                self.dire(["ld hl,e_ay"] * (k == 0) + ["ld c,%d" % reg, "ld d,(hl)", "inc hl", "ld b,#F4", "ld e,9"])
                if k:
                    self.nops(T.PAIRE - self.phase)
                else:
                    self.vers_debut(impair=False)
                self.noyau()
                self.dire(T.ECRIT_AY)
                self._noyau(True, entre=False)
        self.sous("m_salve", 104, corps)

    def relais(self):
        """L'onde est calculée : l'état du filtre, puis la nouvelle onde prend la suite."""
        autres = [e for n, e in enumerate(self.connues) if n not in self.urgent]
        toutes = self.connues
        self.appels = True                    # (ici la cadence change : un seul noyau impair)
        self.noyau()
        self.dire(["ex af,af'", "ld (m_err),a", "ex af,af'"])
        self.controle("""
        ld (m_sx),ix : ld (m_sy),iy
        ld bc,#7FC7 : out (c),c
        ld a,(e1_et) : or a
        .court z                        ; tout s'est éteint : cette onde est muette
          ld a,1 : ld (muet),a
        .fin
        ld a,(etape) : or a
        .si z                           ; la règle : la fin de l'onde qui joue mène à la nouvelle
          ld h,#%02X : ld a,(m_deb) : ld b,a : ld (m_debj),a
          ld a,(m_fin) : ld c,a : xor #80 : ld l,a : ld (m_fin),a
          ld (hl),b                     ; (qui boucle sur elle-même)
          ld l,c : ld (hl),b
        .sinon
          dec a
          .si z                         ; la première onde d'une note : elle joue déjà
            ld a,(m_deb) : ld (m_debj),a
            ld a,(demi) : dec a : and 2 : ld (etape),a    ; une deuxième si pleine cadence
            xor a : ld (premiere),a
            ld a,(demi) : neg : and 10 : ld (dcad),a      ; à mi-cadence, le filtre tourne deux
            %s
          .sinon                        ; la deuxième : même endroit du cycle, pleine cadence
            xor a : ld (etape),a
            ld h,#%02X : ld a,(m_deb) : ld b,a
            ld a,(m_fin) : xor #80 : ld l,a : ld (m_fin),a : ld (hl),b
            ld a,(m_debj) : ld (m_r1+1),a
            ld a,b : ld (m_debj),a : ld (m_r4+1),a
            ld a,(m_fe+1) : neg : ld (m_r2+1),a : ld (m_r3+1),a
            .vers 30
            .place 27
            exx : ld a,l : exx : &m_r1 sub 0 : add a,a : &m_r2 cp 0
            .court nc
              &m_r3 sub 0
            .fin
            &m_r4 add a,0 : exx : ld l,a : exx : ld a,#6E : ld (m_impair),a
            %s
          .fin
        .fin
        """ % (LIEN, self.patchs(autres, 0x7E), LIEN, self.patchs(toutes, 0x6E)))

    def tout(self, ecran):
        self.poser_sous_puce()
        self.salve()
        self.serrer(True)
        self.sous("m_reglages", 100, REGLAGES)
        self.sous("m_lfos", 40, lfo())
        self.serrer(False)
        self.points["m_ctl"] = (P_CTL, None)
        self.points["m_echange"] = (0, None)
        self.points["m_ecran"] = (P_CTL, None)
        self.l = self.haut
        self.entree("m_ligne0", 0)            # (la suite commence sur une tranche paire)
        self.echange()
        self.entree("m_ctl", P_CTL)
        self.serrer(True)                     # (peu souvent, ou peu à faire : le moins d'octets possible)
        for bloc in (VEILLE, son_nouveau(), A.SORTIR % A.valeurs(sys.modules[__name__]), note_neuve(), relache()):
            self.controle(bloc)
        self.serrer(False)
        self._place(3)
        self.dire(["jp m_vie"])
        self.l = self.bas
        self.entree("m_vie", self.phase)      # (la même phase : aucune attente)
        self.serrer(True)
        self.controle(enveloppes())           # (quatre cents octets de moins, et pas plus long)
        self.serrer(False)
        for bloc in (hauteur(), filtre_reglages(), volumes(), reglage_boucles()):
            self.controle(bloc)
        self.vers_debut(impair=True)
        self.tranche(["&m_bk ld bc,#7FC4", "out (c),c", "ld ixh,#%02X" % RAW, "&m_bx ld ixl,0", "&m_pa ld hl,0", "&m_sa ld de,0",
                      "&m_pb ld iy,0", "&m_sb ld sp,0"])      # (SP n'est plus la pile : plus de noyau gardé)
        self.etiquette("m_raw0")
        self.oscillateurs()
        self.tranche(["ld sp,#%04X" % PILE, "ld ix,(m_sx)", "ld iy,(m_sy)", "ld bc,#7FC5", "out (c),c",
                      "ld a,(m_err)", "ex af,af'"])
        self.tranche(["ld d,#%02X" % RAW, "&m_fe ld e,0"])
        self.filtre()
        self.etiquette("m_onde1")
        self.relais()
        self.controle(".saut m_ecran")
        self.appels = False
        self.alarmes()
        self.depart()
        A.accords(self, sys.modules[__name__])
        self.entree("m_ecran", P_CTL)
        ecran(self)


VARIABLES = """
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
logt:     db 20                 ; la durée de la ligne d'avant, à l'échelle des vitesses (tools/courbes.py) :
base:     db 60                 ;   sans l'écran, en pas de 256 µs ;
budget:   db 0                  ;   de quoi l'écran disposait,
passe:    db 0                  ;   et ce qu'il a pris, en paires de tranches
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
"""


def variables_son():
    l = ["; le son en cours (tools/sons.py)"]
    for ch in CHAMPS:
        l.append("%-10s db 0" % ("s_%s:" % ch))
    return "\n".join(l) + "\ns_nom:     ds %d\n" % LG_NOM


ENTETE = """; ============================================================================
; Fichier généré par tools/gen_moteur.py - ne pas modifier à la main.
; Le moteur sonore joué en direct : voir ce programme et docs/moteur.md.
;
;   jp moteur       interruptions coupées, tables prêtes, puce muette
; ============================================================================
"""

ENTREE = """moteur:
        ld sp,#%04X
        ld hl,#%02X00            ; la liste chaînée : chacun mène au suivant,
mo_1:   ld a,l                  ;   et une onde muette
        inc a
        ld (hl),a
        inc h
        ld (hl),#F0
        dec h
        inc l
        jr nz,mo_1
        ld h,#%02X
        ld l,127
        ld (hl),0
        ld a,127
        ld (m_fin),a
        xor a                   ; (après un enregistrement, la puce est à refaire)
        ld (poly),a
        exx
        ld hl,#%02X00
        ld bc,#F680
        exx
        ld bc,#F409             ; le registre du volume reste choisi
        out (c),c
        ld bc,#F6C0
        out (c),c
        out (c),0
        jp m_echange
"""


def fabriquer(ecran=E.ecran):
    connues, dedans = [], set()
    while True:
        c = Moteur(connues, dedans)
        c.tout(ecran)
        vues = set(re.findall(r"\bm_h\d+\b(?=:)", "\n".join(lignes(c.fen).split("\n")))) & set(c.retenues)
        if len(c.retenues) == len(connues) and vues == dedans:
            return c
        connues, dedans = list(c.retenues), vues


def lignes(instrs):
    return "\n".join(l for i in instrs for nom, x in T._parties(i) for l in ([nom + ":"] if nom else []) + ["        " + x])


def ecrire(ecran=E.ecran):
    c = fabriquer(ecran)
    with open(SORTIE, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTETE + F.equ() + lignes(T.noyau_rst()) + "\n        assert $ <= #%02X\n        ds #%02X-$\n" % (T.RST_PAIR, T.RST_PAIR)
                + lignes(T.noyau_rst(False)) + "\n        assert $ <= #%02X\n        ds #%02X-$\n" % (T.RST_ATTENTE, T.RST_ATTENTE)
                + lignes(T.ATTENTE) + "\n        ds #40-$\n"
                + ENTREE % (PILE, LIEN, LIEN, LIEN) + "\n".join(c.bas) + "\nm_fin_bas:\n        assert $ <= #%04X\n        org #%04X\n" % (VARS, VARS)
                + VARIABLES + A.VARIABLES + E.VARIABLES + variables_son() + "        assert $ <= #%04X\n        org #%04X\n" % (VARS + 0x100, F.FENETRE)
                + "\n".join(c.fen) + "\nm_fin_fen:\n        assert $ <= #%04X\n        org #%04X\nm_haut:\n" % (F.TEXTES, HAUT)
                + "\n".join(c.haut) + "\nm_fin_haut:\n        assert $ <= #%04X\n        org #%04X\n" % (FIN_HAUT, COURBES)
                + "\n".join(c.courbes) + "\nm_fin_courbes:\n        assert $ <= #%04X\n" % FIN_COURBES)
    return c


if __name__ == "__main__":
    c = ecrire()
    print("OK : src/moteur.asm, %d lignes, %d retenues, dont %d dans la fenêtre" % (
        len(c.bas) + len(c.fen) + len(c.haut) + len(c.courbes), len(c.retenues), len(c.fenetre)))
