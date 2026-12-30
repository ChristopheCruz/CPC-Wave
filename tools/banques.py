"""banques.py : les 128 sons de la disquette, en huit banques de seize.

    1  Essentiels      les seize sons d'origine (tools/sons.py)
    2  Basses          3  Solos        4  Nappes
    5  Claviers        6  Voix et bruitages
    7  Accords         trois notes à la fois, avec les sons de la puce
    8  Perso           seize places pour l'utilisateur (USER.BNK)

Les unités et les limites sont celles de tools/sons.py.  Quelques règles :
    - dans l'aigu, les scies viennent de la banque 6 avec p_suivi=1 (une image de
      moins toutes les six notes) : rien ne dépasse la moitié de la cadence ;
    - deux sinus opposés (phase=.5) s'annulent : il ne reste que le bruit ;
    - une scie et une scie renversée (S_, I_) décalées de « phase » font une
      impulsion de cette largeur : .5 = un carré ; phlfo la fait bouger ;
    - le LFO « hasard » tire seize valeurs par tour : à 0,5 Hz, huit par seconde ;
    - orgue, cloches et DEUX sont une octave trop haut (transp=-12), RACINE et ACCORD
      deux octaves (transp=-24) ;
    - vol met tous les sons au même niveau : tools/niveaux.py le mesure.

    python tools/banques.py        les noms, dans la langue choisie (LANGUE)
"""
from ondes import ACCORD, CLOCHE, DEUX, FM, ORGUE, RACINE, SCIE, TROIS
from sons import BANDE, BANQUE_6, DOUCE, FORT, I_, MOYEN, REPLIE, S_, SATURE, SONS, bloc, fixe
from textes import t

CARRE, FINE = 23, 29                                 # dans la banque 4 : un carré, une impulsion étroite
VOIX = dict(banque=BANQUE_6, bsuit=1, forme=DOUCE, q=2, coupure=27)
SCIES_2 = dict(banque=BANQUE_6, a=S_, b=S_, p_suivi=1)
IMPULSION = dict(banque=BANQUE_6, a=S_, b=I_, p_suivi=1)                                # de largeur « phase »


def son(fr, en, es, *bases, **reglages):
    d = {}
    for b in bases:
        d.update(b)
    return dict(d, nom=t(fr, en, es), **{k: v for k, v in reglages.items()})


BASSES = [
    son("303 dure", "Hard 303", "303 dura", a=fixe(CARRE), b=fixe(CARRE), q=14, gain=MOYEN, forme=SATURE, coupure=6, c_env=17, c_vel=4, c_mol=8,
        suivi=.3, vol=3.75, amp=(1, 1200, 48, 40), env2=(1, 210, 0, 100), sub=6, gliss=12, vamp=16),
    son("Reese", "Reese", "Reese", a=fixe(SCIE), b=fixe(SCIE), derive=1.7, forme=DOUCE, q=4, coupure=12, c_lfo=2, c_mol=8, suivi=.4, lfo=.25,
        amp=(4, 9000, 2, 120), sub=9, gliss=4),
    son("Grognement", "Growl", "Gruñido", a=(FM + 4, FM + 16, FM + 31), b=(FM, FM + 9, FM + 24), bsuit=1, derive=.4, p_lfo=12, q=9, gain=MOYEN,
        forme=SATURE, coupure=13, c_lfo=6, c_mol=7, suivi=.3, lfo=5.6, lfo_forme="triangle", lforet=1, vol=3, amp=(2, 5000, 4, 70), sub=9),
    son("Slap FM", "FM Slap", "Slap FM", a=(FM, FM + 2, FM + 31), b=(FM, FM + 1, FM + 24), bsuit=1, p_env=26, p_mol=5, p_suivi=-.5, q=2, gain=MOYEN,
        coupure=20, c_env=6, c_vel=5, suivi=.5, amp=(1, 1000, 42, 50), env2=(1, 90, 3, 60), sub=8, bruit=8, brp=3, brd=14, vamp=26),
    son("Caoutchouc", "Rubber", "Goma", a=(8, 20, 24), b=(8, 12, 24), q=10, gain=MOYEN, coupure=8, c_env=11, c_vel=3, c_mol=6, suivi=.6,
        amp=(3, 1100, 20, 70), env2=(35, 320, 0, 90), sub=9, gliss=16, legato=1),
    son("Synthwave", "Synthwave", "Synthwave", a=fixe(SCIE), b=fixe(CARRE), derive=.8, q=5, coupure=12, c_env=9, c_vel=4, c_mol=7, suivi=.4,
        amp=(1, 1100, 18, 60), env2=(1, 280, 8, 100), sub=9, vamp=22),
    son("Médiator", "Pick Bass", "Púa", a=fixe(FINE - 2), b=fixe(SCIE), derive=.2, forme=SATURE, q=3, coupure=13, c_env=13, c_vel=5, suivi=.5, vol=2.25,
        c_mol=9, amp=(1, 1600, 48, 50), env2=(1, 130, 4, 60), bruit=8, brp=2, brd=10, sub=10, vamp=20),
    son("808", "808", "808", a=(0, 0, 10), b=(0, 0, 10), bsuit=1, p_env=7, forme=SATURE, q=0, coupure=17, suivi=.4, vol=2.25, p_mol=8, amp=(1, 2600, 48, 350),
        env2=(1, 90, 0, 60), bruit=5, brp=12, brd=8, gliss=9, vamp=14),
    son("Grasse", "Fat Bass", "Gordo", a=fixe(SCIE), b=fixe(SCIE + 3), boct=0, derive=1.1, forme=DOUCE, q=6, coupure=11, c_env=10, c_vel=3, c_mol=7,
        suivi=.4, vol=2.25, amp=(1, 2600, 8, 80), env2=(1, 420, 14, 120), sub=12, gliss=3),
    son("Carrée", "Square", "Cuadrado", a=fixe(CARRE), b=fixe(CARRE), derive=.3, q=2, coupure=14, c_env=5, c_vel=3, c_mol=6, suivi=.5,
        vol=1.5, amp=(1, 3000, 12, 60), env2=(1, 260, 8, 80), sub=6),
    son("Fuzz", "Fuzz", "Fuzz", a=fixe(SCIE), b=(0, 8, 23), phlfo=.12, forme=REPLIE, q=6, gain=MOYEN, coupure=17, c_env=5, c_mol=6, c_lfo=2, suivi=.4,
        lfo=.7, amp=(1, 4000, 5, 60), env2=(1, 350, 16, 100), sub=9),
    son("Parlante", "Talking", "Parlante", VOIX, a=(0, 1, 31), b=(0, 1, 31), p_env=27, p_mol=8, q=5, coupure=19, c_vel=3, suivi=.4,
        vol=3.75, amp=(1, 1800, 16, 70), env2=(1, 380, 4, 120), sub=10, vamp=18),
    son("PWM", "PWM Bass", "Bajo PWM", IMPULSION, phase=.5, phlfo=.24, derive=0, q=4, coupure=14, c_env=5, c_mol=6, suivi=.4, lfo=.8,
        amp=(1, 4000, 6, 80), env2=(1, 380, 14, 100), sub=9),
    son("Acoustique", "Upright", "Acústico", a=(2, 5, 16), b=(0, 1, 8), bsuit=1, p_env=5, derive=.2, q=2, coupure=9, c_env=9, c_vel=4, suivi=.6,
        c_mol=9, amp=(3, 1300, 48, 90), env2=(1, 110, 5, 80), bruit=5, brp=16, brd=22, sub=6, gliss=5, vamp=26),
    son("Robot", "Robot", "Robot", a=(FM, FM + 14, FM + 31), b=fixe(CARRE), p_lfo=14, q=11, gain=MOYEN, coupure=13, c_lfo=8, c_mol=5, suivi=.3, lfo=.5,
        lfo_forme="hasard", lforet=1, vol=2.25, amp=(1, 5000, 5, 50), sub=9),
    son("Abysse", "Abyss", "Abismo", a=(0, 7, 20), b=(0, 3, 20), bsuit=1, derive=.3, p_lfo=5, q=8, coupure=5, c_lfo=3, c_mol=8, suivi=.5, lfo=.2,
        vol=3, amp=(70, 12000, 1, 550), sub=12, gliss=20),
]

SOLOS = [
    son("Laser", "Laser", "Láser", IMPULSION, phase=.22, derive=0, forme=SATURE, q=11, gain=MOYEN, coupure=16, c_env=9, c_vel=3, c_mol=4, suivi=.7,
        vibmol=.6, lfo=5.8, vol=1.5, amp=(1, 4000, 5, 110), env2=(1, 650, 10, 150), gliss=7, legato=1),
    son("Hurleur", "Screamer", "Aullador", SCIES_2, derive=.5, forme=SATURE, q=14, gain=MOYEN, coupure=14, c_env=5, c_mol=8, c_lfo=1, suivi=.8, vib=.2,
        vibmol=.5, lfo=5.4, fondu=600, vol=3, amp=(3, 6000, 3, 130), env2=(60, 900, 24, 200), gliss=5, legato=1),
    son("Synchro", "Hard Sync", "Sincro", a=(FM, FM + 5, FM + 31), b=fixe(SCIE), p_env=25, p_mol=6, p_suivi=-1, q=2, gain=FORT, coupure=23, c_vel=3,
        suivi=.4, vibmol=.4, lfo=5.5, amp=(1, 5000, 4, 120), env2=(1, 1300, 6, 200), gliss=3, legato=1),
    son("Pulsation", "PWM Lead", "Pulso", IMPULSION, phase=.4, phlfo=.2, q=3, coupure=22, c_env=3, c_vel=3, suivi=.6, lfo=1.6, c_mol=-9, amp=(3, 6000, 3, 130),
        env2=(1, 500, 20, 200), gliss=3, legato=1),
    son("Chiptune", "Chiptune", "Chiptune", IMPULSION, phase=.25, q=0, coupure=27, suivi=1, vib=.28, vibmol=.5, lfo=6.0, fondu=280,
        amp=(1, 1600, 9, 40), vamp=10),
    son("Arcade", "Arcade", "Arcade", IMPULSION, phase=.16, forme=DOUCE, q=0, coupure=27, suivi=1, vib=1.0, lfo=9.0, lfo_forme="carre", lforet=1,
        c_mol=-10, amp=(1, 900, 12, 60), bruit=6, brp=3, brd=12, vamp=10),
    son("Violon", "Violin", "Violín", SCIES_2, derive=.45, q=5, coupure=19, c_env=3, c_vel=3, c_mol=4, suivi=.5, vib=.24, vibmol=.4, trem=1.5, lfo=5.7,
        fondu=450, amp=(70, 9000, 1, 130), env2=(90, 700, 30, 150), bruit=4, brp=1, brd=90, gliss=2, legato=1),
    son("Trompette", "Trumpet", "Trompeta", SCIES_2, derive=.2, q=3, coupure=12, c_env=11, c_vel=5, c_mol=4, suivi=.6, vib=.12, vibmol=.4, lfo=5.2,
        fondu=700, amp=(18, 7000, 2, 70), env2=(55, 500, 40, 90), vamp=22, legato=1),
    son("Hautbois", "Oboe", "Oboe", IMPULSION, phase=.11, forme=SATURE, q=7, coupure=21, c_env=2, c_vel=3, suivi=.4, vib=.16, vibmol=.35, lfo=5.3, fondu=500,
        amp=(28, 9000, 1, 70), env2=(40, 400, 24, 90), legato=1, gliss=2),
    son("Siffleur", "Whistle", "Silbido", a=(0, 0, 6), b=(0, 0, 6), derive=.15, q=0, coupure=27, suivi=1, vib=.2, vibmol=.4, trem=1.5, lfo=5.6, fondu=350,
        vol=1.5, amp=(55, 10000, 1, 110), bruit=6, brp=1, gliss=18, legato=1),
    son("Clarinette", "Clarinet", "Clarinete", IMPULSION, phase=.5, q=1, coupure=16, c_env=3, c_vel=4, c_mol=4, suivi=.7, vibmol=.35, lfo=5.0,
        vol=1.5, amp=(35, 9000, 1, 80), env2=(60, 500, 36, 100), bruit=4, brp=2, brd=60, legato=1),
    son("Superscie", "Supersaw", "Supersaw", SCIES_2, derive=4.3, phlfo=.2, q=2, coupure=23, c_env=4, c_vel=3, c_mol=3, suivi=.6, lfo=.9,
        amp=(3, 8000, 1.5, 260), env2=(1, 600, 24, 250)),
    son("Vocodeur", "Vocoder", "Vocoder", VOIX, a=(0, 16, 31), b=(0, 12, 31), derive=.5, p_lfo=15, forme=SATURE, q=3, coupure=24, suivi=.3, lfo=.45,
        lfo_forme="hasard", lforet=1, vol=3.75, p_mol=10, amp=(5, 8000, 2, 120), sub=5, gliss=4, legato=1),
    son("Thérémine", "Theremin", "Theremin", a=(0, 2, 8), b=(0, 0, 8), derive=.1, p_mol=5, q=0, coupure=27, suivi=1, vib=.38, vibmol=.4, trem=1.5, lfo=5.9,
        vol=1.5, amp=(90, 12000, 0, 170), gliss=48, legato=1),
    son("Guitare", "Guitar", "Guitarra", IMPULSION, phase=.3, phlfo=.03, forme=SATURE, q=5, coupure=18, c_env=6, c_vel=3, c_mol=5, suivi=.5, vibmol=.5,
        lfo=5.4, vol=3, amp=(1, 5200, 30, 140), env2=(1, 700, 12, 150), bruit=6, brp=3, brd=12, gliss=2, legato=1),
    son("Octaves", "Octaver", "Octavas", SCIES_2, boct=1, derive=.6, q=5, coupure=18, c_env=8, c_vel=3, c_mol=5, suivi=.5, amp=(1, 5000, 5, 100),
        env2=(1, 340, 14, 120), sub=9, gliss=3, legato=1),
]

NAPPES = [
    son("Aurore", "Dawn", "Aurora", a=(0, 1, 16), b=(0, 2, 16), bsuit=1, derive=.7, p_env=11, p_mol=4, q=4, coupure=12, c_env=8, c_mol=4, suivi=.6,
        lfo=.2, amp=(700, 14000, 1, 1500), env2=(2600, 6000, 34, 1800)),
    son("Océan", "Ocean", "Océano", a=(0, 6, 16), b=(0, 3, 16), derive=.4, p_lfo=4, bsuit=1, q=3, coupure=13, c_lfo=4, suivi=.5, trem=5, lfo=.16,
        p_mol=9, amp=(900, 14000, 1, 1800), bruit=9, brp=9),
    son("Verre", "Glass", "Cristal", banque=BANQUE_6, a=(CLOCHE, CLOCHE + 1, CLOCHE + 6), b=(CLOCHE, CLOCHE, CLOCHE + 4), bsuit=1, transp=-12, derive=1.1,
        p_lfo=1.5, p_suivi=-.3, q=1, coupure=25, suivi=.3, lfo=.3, trem=2, p_mol=4, amp=(220, 9000, 3, 1600)),
    son("Cathédrale", "Cathedral", "Catedral", banque=BANQUE_6, a=(ORGUE, ORGUE + 1, ORGUE + 3), b=(ORGUE, ORGUE + 2, ORGUE + 3), transp=-12, derive=1.2,
        p_mol=2, forme=DOUCE, q=1, coupure=24, suivi=.4, trem=1.5, lfo=.6, amp=(160, 14000, 0, 1900), sub=6, suboct=0),
    son("Cuivres", "Brass Pad", "Metales", SCIES_2, derive=1.5, q=4, coupure=11, c_env=10, c_vel=4, c_mol=5, suivi=.5, vib=.05, lfo=4.6, fondu=900,
        amp=(110, 12000, 1.5, 380), env2=(380, 1700, 30, 450)),
    son("Brume", "Mist", "Bruma", VOIX, a=(18, 28, 31), b=(18, 25, 31), derive=.8, p_lfo=3, coupure=15, suivi=.4, lfo=.22, p_mol=-8, c_mol=9, amp=(1000, 14000,
        0.75, 2000), bruit=6, brp=5),
    son("Moines", "Monks", "Monjes", VOIX, a=(18, 24, 31), b=(18, 22, 31), derive=.9, p_lfo=4, transp=-12, coupure=18, suivi=.3, lfo=.18, vib=.05,
        vol=1.5, p_mol=7, amp=(280, 14000, 1, 800), sub=8, suboct=0),
    son("Cordes 84", "Strings 84", "Cuerdas 84", IMPULSION, phase=.5, phlfo=.22, derive=0, q=2, coupure=21, c_env=2, c_mol=4, suivi=.5, lfo=.55,
        amp=(95, 12000, 1.5, 420), env2=(150, 1800, 30, 400)),
    son("Marée", "Tide", "Marea", a=fixe(SCIE), b=fixe(CARRE), derive=.6, q=10, gain=MOYEN, coupure=11, c_lfo=8, c_mol=4, suivi=.6, lfo=.11,
        lfo_forme="triangle", vol=1.5, amp=(600, 14000, 1, 1300)),
    son("Comète", "Comet", "Cometa", a=(FM, FM + 2, FM + 26), b=(FM, FM + 1, FM + 20), bsuit=1, derive=.8, p_env=20, p_suivi=-.8, q=6, coupure=14, c_env=9,
        suivi=.5, vol=2.25, c_mol=8, amp=(30, 7000, 14, 1500), env2=(700, 3500, 4, 1200)),
    son("Métal doux", "Soft Metal", "Metal fino", a=(FM + 2, FM + 7, FM + 18), b=(FM, FM + 5, FM + 16), bsuit=1, derive=1.2, p_lfo=4, p_suivi=-.8, q=2,
        coupure=17, c_mol=5, suivi=.5, lfo=.24, vol=2.25, amp=(350, 12000, 1, 1100)),
    son("Orage", "Storm", "Tormenta", a=fixe(SCIE), b=fixe(CARRE), transp=-12, derive=.5, q=7, coupure=12, c_lfo=6, suivi=.4, lfo=.22, lfo_forme="hasard",
        trem=3, vol=1.5, c_mol=8, amp=(400, 14000, 1, 1700), bruit=10, brp=26, sub=9, suboct=0),
    son("Quintes", "Fifths", "Quintas", banque=BANQUE_6, a=fixe(DEUX), b=fixe(TROIS), transp=-12, derive=.7, q=5, coupure=14, c_lfo=4, c_mol=5, suivi=.5,
        lfo=.2, amp=(280, 14000, 1, 1100), sub=6, suboct=0),
    son("Majeur", "Major", "Mayor", banque=BANQUE_6, a=fixe(RACINE), b=fixe(ACCORD), transp=-24, derive=.15, forme=DOUCE, q=4, coupure=15, c_env=4,
        c_lfo=3, c_mol=4, suivi=.4, lfo=.25, amp=(240, 14000, 1, 900), env2=(500, 3000, 20, 800)),
    son("Respire", "Breathing", "Respira", VOIX, a=(0, 14, 31), b=(0, 18, 31), derive=.6, p_lfo=11, coupure=20, c_lfo=4, trem=4, lfo=.42,
        p_mol=10, amp=(400, 14000, 1, 900), bruit=6, brp=4),
    son("Glacier", "Glacier", "Glaciar", IMPULSION, boct=1, phase=.12, derive=.35, forme=DOUCE, type=BANDE, q=8, coupure=20, c_lfo=4, suivi=.6, lfo=.14,
        c_mol=6, amp=(800, 14000, 1, 1900)),
]

CLAVIERS = [
    son("Piano", "Piano", "Piano", a=(4, 14, 16), b=(2, 8, 16), bsuit=1, p_suivi=-.8, derive=.3, q=1, coupure=11, c_env=10, c_vel=6, suivi=.7,
        c_mol=6, amp=(1, 3600, 48, 170), env2=(1, 650, 4, 170), bruit=6, brp=14, brd=16, vamp=30),
    son("Piano él.", "E-Piano", "Piano el.", a=(FM, FM + 1, FM + 18), b=(FM, FM, FM + 12), bsuit=1, derive=.5, p_env=9, p_suivi=-.5, q=0, coupure=22, c_env=3,
        c_vel=6, suivi=.5, trem=2.5, lfo=5.1, vibmol=.3, amp=(1, 3000, 48, 190), env2=(1, 260, 5, 150), vamp=30),
    son("Clavinet", "Clavinet", "Clavinet", IMPULSION, phase=.11, forme=SATURE, q=8, coupure=17, c_env=8, c_vel=6, c_mol=5, suivi=.5, amp=(1, 1300, 48, 35),
        env2=(1, 170, 3, 40), bruit=6, brp=2, brd=8, vamp=26),
    son("Clavecin", "Harpsi", "Clavecín", IMPULSION, boct=1, phase=.18, derive=.2, q=1, coupure=26, suivi=.4, vibmol=.25, amp=(1, 1900, 48, 70), bruit=7,
        brp=1, brd=8, vamp=8),
    son("Orgue jazz", "Jazz Organ", "Org. jazz", banque=BANQUE_6, a=(ORGUE, ORGUE + 1, ORGUE + 3), b=(ORGUE, ORGUE + 1, ORGUE + 3), transp=-12, derive=.8,
        p_env=1.5, p_mol=1.5, forme=DOUCE, q=1, coupure=25, vib=.1, vibmol=.2, trem=2.5, lfo=6.7, vol=1.5, amp=(1, 14000, 0, 30), env2=(1, 170, 0, 40), bruit=8,
        brp=3, brd=14, vamp=6),
    son("Grand jeu", "Church Org", "Iglesia", banque=BANQUE_6, a=fixe(ORGUE + 3), b=fixe(ORGUE + 2), boct=1, transp=-12, derive=.35, forme=DOUCE, q=0,
        coupure=27, suivi=.3, vibmol=.2, amp=(22, 14000, 0, 260), bruit=5, brp=1, brd=45, sub=7, suboct=0, vamp=0),
    son("Vibraphone", "Vibraphone", "Vibráfono", banque=BANQUE_6, a=(CLOCHE, CLOCHE, CLOCHE + 3), b=(CLOCHE, CLOCHE, CLOCHE + 2), bsuit=1, transp=-12,
        derive=.15, p_env=2.5, q=0, coupure=26, c_vel=4, suivi=.5, trem=4, lfo=5.4, vibmol=.25, amp=(1, 4600, 48, 900), env2=(1, 130, 0, 100), vamp=26),
    son("Marimba", "Marimba", "Marimba", a=(0, 1, 12), b=(0, 0, 8), bsuit=1, p_env=8, q=0, coupure=14, c_env=9, c_vel=4, suivi=.8, p_mol=8, c_mol=6, amp=(1, 700,
        48, 160), env2=(1, 45, 0, 40), bruit=8, brp=18, brd=12, vamp=26),
    son("Célesta", "Celesta", "Celesta", banque=BANQUE_6, a=(CLOCHE, CLOCHE, CLOCHE + 3), b=(CLOCHE, CLOCHE, CLOCHE + 3), bsuit=1, boct=1, transp=-12,
        derive=.2, p_env=3, p_suivi=-.2, q=0, coupure=27, suivi=.4, vibmol=.25, amp=(1, 1800, 48, 500), env2=(1, 160, 0, 120), bruit=5, brp=2, brd=8, vamp=24),
    son("Carillon", "Chimes", "Carillón", banque=BANQUE_6, a=(CLOCHE, CLOCHE + 3, CLOCHE + 7), b=(CLOCHE, CLOCHE + 2, CLOCHE + 6), bsuit=1, transp=-12,
        derive=1.0, p_env=4, p_suivi=-.5, q=0, gain=MOYEN, coupure=27, suivi=.3, vibmol=.2, amp=(1, 6000, 48, 2600), env2=(1, 1500, 0, 1200), vamp=22),
    son("Kalimba", "Kalimba", "Kalimba", banque=BANQUE_6, a=(CLOCHE, CLOCHE, CLOCHE + 6), b=(CLOCHE, CLOCHE, CLOCHE + 4), bsuit=1, transp=-12, derive=.2,
        p_env=6, p_suivi=-.3, q=1, coupure=24, c_vel=4, suivi=.4, vibmol=.3, amp=(1, 1300, 48, 260), env2=(1, 55, 0, 50), bruit=7, brp=9, brd=10, vamp=26),
    son("Accordéon", "Accordion", "Acordeón", IMPULSION, phase=.3, derive=0, phlfo=.16, q=2, coupure=22, c_mol=4, suivi=.5, trem=1.5, lfo=5.8,
        vol=1.5, amp=(32, 14000, 0, 75), bruit=4, brp=2, brd=40, vamp=14),
    son("Harpe", "Harp", "Arpa", a=(2, 9, 16), b=(0, 4, 12), bsuit=1, p_env=5, p_suivi=-.5, derive=.15, q=2, coupure=13, c_env=9, c_vel=5, suivi=.8,
        c_mol=10, amp=(1, 2600, 48, 800), env2=(1, 240, 2, 200), bruit=4, brp=3, brd=8, vamp=26),
    son("Jouet", "Toy Piano", "Juguete", banque=BANQUE_6, a=(CLOCHE, CLOCHE + 2, CLOCHE + 7), b=(CLOCHE, CLOCHE + 1, CLOCHE + 5), bsuit=1, derive=.6,
        p_env=4, p_suivi=-.6, transp=-12, q=2, coupure=24, suivi=.4, vibmol=.3, amp=(1, 900, 48, 220), env2=(1, 90, 0, 80), bruit=8, brp=6, brd=9, vamp=18),
    son("Numérique", "Digital", "Digital", a=(FM, FM + 4, FM + 24), b=(FM, FM + 2, FM + 18), bsuit=1, boct=1, derive=.9, p_env=12, p_suivi=-1, q=1,
        coupure=22, c_vel=4, c_mol=3, suivi=.4, amp=(1, 3800, 34, 420), env2=(1, 420, 8, 300), vamp=22),
    son("Xylophone", "Xylophone", "Xilófono", a=(0, 6, 16), b=(0, 2, 12), bsuit=1, boct=1, p_env=7, p_suivi=-.5, q=0, coupure=20, c_env=6, suivi=.6,
        p_mol=8, amp=(1, 420, 48, 110), env2=(1, 40, 0, 40), bruit=10, brp=5, brd=9, vamp=22),
]

VOIX_FX = [
    son("Aah", "Aah", "Aah", VOIX, a=(0, 1, 8), b=(0, 2, 8), derive=.9, p_lfo=1, suivi=.2, vib=.12, vibmol=.3, lfo=5.1, fondu=700,
        vol=3.75, amp=(130, 12000, 1, 380), bruit=3, brp=2),
    son("Ouh", "Ooh", "Uuh", VOIX, a=(20, 29, 31), b=(20, 28, 31), derive=.7, coupure=22, suivi=.3, vib=.12, vibmol=.3, lfo=4.9, fondu=800,
        vol=1.5, amp=(160, 12000, 1, 420), bruit=3, brp=3),
    son("Wah-wah", "Wah-Wah", "Wah-Wah", VOIX, a=(0, 15, 31), b=(0, 15, 31), derive=.4, p_lfo=15, q=4, coupure=23, suivi=.3, lfo=2.4, lforet=1,
        vol=3, p_mol=10, amp=(3, 9000, 2, 160), sub=5),
    son("Alien", "Alien", "Alien", VOIX, a=(0, 14, 31), b=(0, 6, 31), derive=1.6, p_lfo=9, p_env=12, vib=.8, lfo=7.5, q=6, coupure=20, c_lfo=4,
        p_mol=12, vol=3.75, amp=(20, 9000, 2, 400), env2=(900, 1800, 10, 500), gliss=30, legato=1),
    son("Automate", "Robot Vox", "Autómata", VOIX, a=(0, 15, 31), b=(0, 15, 31), phase=.5, phlfo=.2, p_lfo=16, forme=SATURE, q=8, coupure=22, lfo=.55,
        lfo_forme="hasard", lforet=1, vol=3.75, p_mol=10, amp=(1, 9000, 2, 60), bruit=5, brp=8),
    son("Sirène", "Siren", "Sirena", IMPULSION, phase=.5, q=6, coupure=19, c_lfo=5, suivi=.4, vib=1.0, lfo=.55, lfo_forme="triangle",
        vol=1.5, c_mol=8, amp=(60, 14000, 0, 300), gliss=40, legato=1),
    son("Vent", "Wind", "Viento", a=fixe(0), b=fixe(0), phase=.47, phlfo=.06, q=0, coupure=20, vib=1.0, trem=6, lfo=.15,
        vol=6.75, amp=(1200, 14000, 0, 1800), bruit=14, brp=17),
    son("Mer", "Sea", "Mar", a=fixe(0), b=fixe(0), phase=.5, q=0, trem=9, lfo=.14, vol=10.5, amp=(1500, 14000, 0, 2200), bruit=15, brp=7),
    son("Hélico", "Chopper", "Hélice", a=fixe(FINE), b=fixe(FINE), transp=-24, q=4, gain=MOYEN, coupure=9, trem=20, lfo=10.5, lfo_forme="descend",
        c_mol=9, vol=3.75, amp=(250, 14000, 0, 700), bruit=14, brp=27, sub=8),
    son("Pluie", "Rain", "Lluvia", a=fixe(0), b=fixe(0), phase=.5, q=0, trem=6, lfo=1.3, lfo_forme="hasard",
        vol=2.25, amp=(700, 14000, 0, 1200), bruit=13, brp=1),
    son("Soucoupe", "UFO", "OVNI", a=(FM, FM + 5, FM + 24), b=(FM, FM + 2, FM + 24), bsuit=1, derive=2.2, p_lfo=8, p_suivi=-.8, vib=1.0, lfo=6.5, q=8,
        coupure=19, c_lfo=4, suivi=.4, vol=2.25, p_mol=10, amp=(120, 12000, 1, 700), gliss=35, legato=1),
    son("Insecte", "Insect", "Insecto", IMPULSION, boct=1, phase=.12, forme=SATURE, type=BANDE, q=9, coupure=23, trem=20, lfo=21.0, lfo_forme="carre", vib=.3,
        vibmol=.7, amp=(20, 12000, 2, 200), bruit=6, brp=0),
    son("Moteur", "Engine", "Motor", a=fixe(FINE), b=fixe(SCIE), transp=-24, derive=3.0, forme=SATURE, q=7, coupure=11, c_lfo=3, c_mol=9, trem=4, lfo=13.0,
        lfo_forme="descend", amp=(120, 14000, 0, 400), bruit=9, brp=30, sub=11),
    son("Téléphone", "Telephone", "Teléfono", banque=BANQUE_6, a=(CLOCHE, CLOCHE + 1, CLOCHE + 7), b=(CLOCHE, CLOCHE + 3, CLOCHE + 7), transp=0,
        phase=.3, forme=SATURE, trem=20, lfo=16.0, lfo_forme="carre", lforet=1, q=1, coupure=27, suivi=.3, vol=1.5, vibmol=1, amp=(1, 9000, 2, 250),
        bruit=6, brp=1, vamp=10),
    son("Impact", "Hit", "Impacto", a=(FM, FM + 1, FM + 31), b=(FM, FM + 1, FM + 31), bsuit=1, transp=-24, p_env=30, forme=SATURE, q=3, coupure=12, c_env=14,
        p_mol=14, vol=8.25, amp=(1, 1400, 48, 400), env2=(1, 170, 0, 150), bruit=15, brp=13, brd=420, sub=13, vamp=30),
    son("Machine", "Machine", "Máquina", a=(FM, FM + 12, FM + 31), b=fixe(CARRE), p_lfo=11, q=11, gain=MOYEN, coupure=13, c_lfo=9, trem=5, suivi=.3, lfo=4.2,
        lfo_forme="descend", lforet=1, vol=2.25, c_mol=8, amp=(1, 9000, 1, 60), sub=9, bruit=8, brp=5, brd=40),
]

# Trois notes à la fois : des carrés, que l'enveloppe, le bruit et le motif transforment
ACCORDS = [
    son("Trio", "Trio", "Trío", accords=1, vol=10.5),
    son("Harmonium", "Harmonium", "Armonio", accords=1, desac=2, vol=12.75, amp=(1, 12000, 0, 30), trem=2, lfo=6.3, vib=.05, vamp=8),
    son("Piano puce", "Chip Piano", "Piano chip", accords=1, vol=9, amp=(1, 1300, 40, 130), souffle=1, brp=1, brd=6, vamp=28),
    son("Virginale", "Virginal", "Virginal", accords=1, motif=1, motif_hz=25, vol=12.75, amp=(1, 900, 45, 80), vamp=10),
    son("Quatuor", "Quartet", "Cuarteto", accords=1, desac=2, vol=10.5, amp=(180, 10000, 3, 500), vib=.09, lfo=5.2, fondu=300),
    son("Velours", "Velvet", "Terciopelo", accords=1, desac=2, vol=10.5, amp=(700, 12000, 2, 1400), trem=5, lfo=.6, lfo_forme="triangle"),
    son("Fanfare", "Fanfare", "Fanfarria", accords=1, saut=-2, saut_ms=90, vol=9, amp=(35, 1200, 7, 110), vib=.05, fondu=600, vamp=26),
    son("Bandonéon", "Bandoneon", "Bandoneón", accords=1, desac=4, vol=11.25, amp=(30, 9000, 1, 80), trem=2.5, lfo=7.0),
    son("Lyre", "Lyre", "Lira", accords=1, vol=9.75, amp=(1, 1500, 48, 700), vamp=30),
    son("Manège", "Carousel", "Carrusel", accords=1, transp=24, vol=12, amp=(1, 1100, 48, 900), souffle=1, brp=0, brd=4, vamp=24),
    son("Galop", "Gallop", "Galope", accords=1, motif=1, motif_hz=6.0, vol=11.25, amp=(1, 1500, 9, 120)),
    son("Médiéval", "Medieval", "Medieval", accords=1, motif=3, motif_hz=12.5, vol=11.25, amp=(1, 2500, 9, 150)),
    son("Arp mineur", "Minor Arp", "Arp menor", accords=1, motif=4, motif_hz=12.5, vol=11.25, amp=(1, 3000, 8, 150)),
    son("Arp majeur", "Major Arp", "Arp mayor", accords=1, motif=5, motif_hz=12.5, vol=11.25, amp=(1, 3000, 8, 150)),
    son("Rave", "Rave Stab", "Rave", accords=1, desac=3, saut=12, saut_ms=45, souffle=1, brp=4, brd=25, vol=13.5, amp=(1, 330, 30, 160), vamp=14),
    son("Tambours", "Tom-toms", "Tambores", accords=1, transp=-12, saut=20, saut_ms=160, souffle=2, brp=12, brd=18, vol=10.5, amp=(1, 320, 48, 200), vamp=30),
]

# Une place libre : un son simple, bon point de départ pour l'éditeur
LIBRE = son("-- Libre", "-- Empty", "-- Libre", SCIES_2, derive=.6, q=4, coupure=18, c_env=6, c_vel=3, c_mol=4, suivi=.5, vibmol=.4, lfo=5.0, amp=(3, 4000, 8, 150),
            env2=(1, 400, 14, 150))

RICHES = [SONS, BASSES, SOLOS, NAPPES, CLAVIERS, VOIX_FX]                    # les banques à tables d'ondes
BANQUES = RICHES + [ACCORDS, [LIBRE] * 16]
assert all(len(b) == 16 for b in BANQUES)
assert len({s["nom"] for b in BANQUES[:7] for s in b}) == 112, "un nom sert deux fois"


def tous():
    """Les 128 sons, dans l'ordre de la mémoire."""
    return [s for b in BANQUES for s in b]


if __name__ == "__main__":
    import textes as X
    for n, b in zip(X.BANQUES, BANQUES):
        for s in b:
            X.coder(s["nom"], 10), bloc(s)
        print("%-11s %s" % (n, ", ".join(s["nom"] for s in b)))
