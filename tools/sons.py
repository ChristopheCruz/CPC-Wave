"""sons.py : le format d'un son, et la première banque (les autres : tools/banques.py).

Un son = LG octets, lus par le moteur (src/moteur.asm, variables s_...).
Comme dans Serum : deux oscillateurs à table d'ondes, une saturation, un filtre
résonant, deux enveloppes, un LFO, et des réglages qui agissent les uns sur les
autres.  S'y ajoutent les voies A et C de la puce : sous-basse et bruit.

Unités
    a, b       (première image, position, dernière image) ; 64 images par banque
    amp, env2  attaque, déclin (ms), maintien, relâche (ms)
    maintien   amp : dB sous le maximum (48 = rien) ; env2 : 0 à 63
    coupure    en index du filtre (0 à 27) ; un index = 2,4 demi-tons
    c_xxx      l'effet sur la coupure, en index, quand la source est au maximum
    p_xxx      l'effet sur la position des images, en images
    suivi      1 : la coupure suit la note, le timbre reste le même partout
    p_suivi    images de plus toutes les six notes, à partir du do 48 (scies : 1, pour
               rester sous la moitié de la cadence dans l'aigu)
    vib        profondeur en demi-tons ; vibmol : avec la molette à fond
    vamp       ce que la force de frappe enlève au volume (63 : beaucoup)
    vol        dB à enlever, pour que tous les sons se valent
    gliss      millisecondes par demi-ton, quand deux notes se chevauchent
    legato     1 : dans ce cas les enveloppes ne repartent pas (pour les sons qui tiennent)

Les sons à accords (accords=1) jouent trois notes avec les seuls carrés de la puce :
voir tools/gen_accords.py.  Leurs réglages propres occupent des places libres (ALIAS) :
    motif      quatre pas répétés (tools/reglages.py, MOTIFS) ; motif_hz : tours par seconde
    saut       la note part à tant de demi-tons de sa hauteur et la rejoint en saut_ms
    desac      les voix 1 et 3 s'écartent de tant de seizièmes de demi-ton
    souffle    bruit de l'attaque, pendant brd : 1 avec la note, 2 à sa place
"""
import courbes as K
from ondes import ACCORD, CLOCHE, DEUX, FM, ORGUE, RACINE, SCIE, SCIES, SCIES_INV, TROIS
from textes import t

BANQUE_4, BANQUE_6 = 0xC4, 0xC6
DROITE, DOUCE, SATURE, REPLIE = 0, 1, 2, 3            # saturations (pages de table)
FAIBLE, MOYEN, FORT = 0, 1, 2                        # gain de sortie
BAS, BANDE = 0, 1                                    # sortie du filtre : passe-bas, passe-bande

CHAMPS = """banque apage abase amax bpage bbase bmax bsuit boct derive phase phlfo forme type q gain
coupe cenv clfo cmol cvel csuivi plfo penv pmol psuivi vib vibmol trem att dec sus rel att2 dec2 sus2 rel2
lfov lfof lforet fondu vamp vol sub suboct bruit brp brd transp gliss legato""".split()
LG, LG_NOM = len(CHAMPS), 10                          # puis son nom ; 64 octets en tout
VERSION = 1                                           # du format : avant-dernier octet de la banque de l'utilisateur
GRAINE = 0xA5                                         # le dernier ajuste la somme (comme pour tous les fichiers : src/loader.asm)

DEFAUT = dict(banque=BANQUE_4, a=(0, 0, 0), b=(0, 0, 0), bsuit=0, boct=0, derive=0, phase=0, phlfo=0, forme=DROITE, type=BAS, q=2,
              gain=FORT, coupure=27, c_env=0, c_lfo=0, c_mol=0, c_vel=0, suivi=0, p_lfo=0, p_env=0, p_mol=0, p_suivi=0, vib=0, vibmol=0, trem=0,
              amp=(1, 1000, 0, 60), env2=(1, 300, 0, 100), lfo=5.0, lfo_forme="sinus", lforet=0, fondu=0, vamp=20, vol=0, sub=0, suboct=1,
              bruit=0, brp=8, brd=0, transp=0, gliss=0, legato=0)


def quantite(x):
    """Produit du moteur : source (63 au maximum) x quantité / 32, en demi-images ou demi-index."""
    return int(round(x * 2 * 32 / 63))


DEFAUT_ACCORDS = dict(motif=0, motif_hz=12.5, saut=0, saut_ms=60, desac=1, souffle=0, brp=8, brd=20, amp=(2, 3000, 6, 120), lfo=5.4, lfo_forme="sinus",
                      lforet=0, fondu=0, vib=0, vibmol=.4, trem=0, transp=0, vamp=20, vol=0)
ALIAS = dict(motif="abase", motifv="amax", saut="bbase", sautv="bmax", desac="phase", souffle="bruit")


def bloc_accords(son):
    """Les LG octets d'un son à accords : sa banque vaut 0."""
    s = dict(DEFAUT_ACCORDS, **{k: v for k, v in son.items() if k not in ("nom", "accords")})
    assert set(s) == set(DEFAUT_ACCORDS), set(s) - set(DEFAUT_ACCORDS)
    at, de, su, re = s["amp"]
    r = dict.fromkeys(CHAMPS, 0)
    r.update({ALIAS["motif"]: s["motif"], ALIAS["motifv"]: K.vitesse(1000 / s["motif_hz"]), ALIAS["saut"]: s["saut"], ALIAS["sautv"]: K.vitesse(s["saut_ms"]),
              ALIAS["desac"]: s["desac"], ALIAS["souffle"]: s["souffle"]})
    r.update(att=K.vitesse(at), dec=K.vitesse(de), sus=min(63, int(round(su / K.PAS_DB))), rel=K.vitesse(re), brp=s["brp"], brd=K.vitesse(s["brd"]),
             lfov=K.vitesse(1000 / s["lfo"]), lfof=K.LFO.index(s["lfo_forme"]), lforet=s["lforet"], fondu=K.vitesse(s["fondu"] or 1),
             vib=int(round(s["vib"] * 63)), vibmol=int(round(s["vibmol"] * 63)), trem=int(round(s["trem"] / K.PAS_DB / 2)), transp=s["transp"],
             vamp=s["vamp"], vol=int(round(s["vol"] / K.PAS_DB)))
    assert 0 <= s["motif"] < 8 and abs(s["saut"]) <= 24 and 0 <= s["desac"] <= 15 and 0 <= s["souffle"] <= 2 and 0 <= s["brp"] <= 31
    assert 0 <= r["vamp"] <= 63 and 0 <= r["vib"] <= 63 and 0 <= r["vibmol"] <= 63 and 0 <= r["trem"] <= 16 and abs(s["transp"]) <= 24
    return bytes(r[c] & 255 for c in CHAMPS)


def bloc(son):
    """Les LG octets d'un son."""
    if son.get("accords"):
        return bloc_accords(son)
    s = dict(DEFAUT, **{k: v for k, v in son.items() if k not in ("nom", "aide", "accords")})
    assert set(s) == set(DEFAUT), set(s) - set(DEFAUT)
    r = dict(banque=s["banque"], bsuit=s["bsuit"], boct=s["boct"], phase=int(s["phase"] * 256) & 255,
             phlfo=int(round(s["phlfo"] * 256 * 32 / 63)), forme=s["forme"], type=s["type"], q=s["q"], gain=s["gain"])
    for o in "ab":
        bas, pos, haut = s[o]
        assert 0 <= bas <= pos <= haut <= 63
        r[o + "page"], r[o + "base"], r[o + "max"] = 0x40 + bas, int(round(2 * (pos - bas))), 2 * (haut - bas)
    r["derive"] = K.vitesse(1000 / s["derive"]) if s["derive"] else 0
    r["coupe"] = int(round(2 * s["coupure"]))
    r.update(cenv=quantite(s["c_env"]), clfo=quantite(s["c_lfo"]), cmol=quantite(s["c_mol"]))
    r["cvel"] = int(round(s["c_vel"] * 4))                              # la source vaut -16 à 15
    r["csuivi"] = int(round(s["suivi"] * 32 * 2 * 30 / 5.95 / 12))
    r.update(plfo=quantite(s["p_lfo"]), penv=quantite(s["p_env"]), pmol=quantite(s["p_mol"]), psuivi=int(round(s["p_suivi"] * 32 / 3)))
    assert all(abs(r[o + "base"] + d * r["psuivi"] / 32) < 126 for o in "ab" for d in (-13, 48))
    # les sommes tiennent sur 8 bits
    assert abs(r["cenv"]) + abs(r["clfo"]) + abs(r["cmol"]) <= 63, "coupure trop modulée"
    assert abs(r["plfo"]) + abs(r["penv"]) + abs(r["pmol"]) <= 63, "position trop modulée"
    assert abs(r["phlfo"]) <= 63 and abs(r["cvel"]) <= 40 and 0 <= r["csuivi"] <= 27 and 0 <= r["coupe"] <= 54
    r.update(vib=int(round(s["vib"] * 63)), vibmol=int(round(s["vibmol"] * 63)), trem=int(round(s["trem"] / K.PAS_DB / 2)))
    at, de, su, re = s["amp"]
    r.update(att=K.vitesse(at), dec=K.vitesse(de), sus=min(63, int(round(su / K.PAS_DB))), rel=K.vitesse(re))
    at, de, su, re = s["env2"]
    r.update(att2=K.vitesse(at), dec2=K.vitesse(de), sus2=su, rel2=K.vitesse(re))
    r.update(lfov=K.vitesse(1000 / s["lfo"]), lfof=K.LFO.index(s["lfo_forme"]), lforet=s["lforet"],
             fondu=K.vitesse(s["fondu"] or 1))
    r.update(vamp=s["vamp"], vol=int(round(s["vol"] / K.PAS_DB)), sub=s["sub"], suboct=s["suboct"], bruit=s["bruit"], brp=s["brp"],
             brd=K.vitesse(s["brd"]) if s["brd"] else 0, transp=s["transp"], legato=s["legato"],
             gliss=K.vitesse(s["gliss"] * 128) if s["gliss"] else 0)
    assert set(r) == set(CHAMPS), set(r) ^ set(CHAMPS)
    assert r["boct"] in (0, 1) and r["suboct"] in (0, 1) and 0 <= r["q"] <= 14 and 0 <= r["gain"] <= 2
    assert 0 <= r["vamp"] <= 63 and 0 <= r["vib"] <= 63 and 0 <= r["vibmol"] <= 63 and 0 <= r["sub"] <= 15 and 0 <= r["bruit"] <= 15
    return bytes(r[c] & 255 for c in CHAMPS)


def somme(d):
    """La somme des fichiers, contrôlée par le chargeur (src/loader.asm, lire)."""
    s = GRAINE
    for x in d:
        s = s + x & 255
        s = (s << 1 | s >> 7) & 255
    return s


def signer(d):
    """Le fichier et son dernier octet : la somme tombe à zéro."""
    return d + bytes([-somme(d) & 255])


# Les scies de la banque 6 : à l'endroit, à l'envers
S_, I_ = (SCIES, SCIES, SCIES + 7), (SCIES_INV, SCIES_INV, SCIES_INV + 7)


def fixe(i):
    return i, i, i


SONS = [
    dict(nom=t("Acide", "Acid", "Ácido"), a=fixe(SCIE), b=fixe(SCIE), q=12, gain=MOYEN, coupure=8, c_env=13, c_vel=4, c_mol=8, suivi=.3,
         amp=(1, 1500, 48, 40), env2=(1, 260, 0, 100), sub=8, gliss=8, vamp=16),
    dict(nom=t("Basse FM", "FM Bass", "Bajo FM"), a=(FM, FM + 3, FM + 28), b=(FM, FM + 2, FM + 20), bsuit=1, p_env=20, p_suivi=-.5, q=1, gain=MOYEN, coupure=19, c_env=4,
         c_vel=5, c_mol=6, suivi=.5, amp=(1, 900, 30, 60), env2=(1, 200, 6, 80), sub=9, vamp=24),
    dict(nom=t("Wobble", "Wobble", "Wobble"), a=(FM + 3, FM + 17, FM + 30), b=fixe(SCIE), derive=.35, p_lfo=13, q=10, gain=MOYEN, vol=2.25, forme=DOUCE, coupure=10, c_lfo=8,
         c_mol=6, suivi=.3, amp=(2, 5000, 4, 80), lfo=3.0, lforet=1, sub=10),
    dict(nom=t("Basse sub", "Sub Bass", "Subgrave"), a=(8, 11, 16), b=(8, 9, 16), derive=.3, q=4, gain=FORT, coupure=9, c_env=6, c_vel=3, c_mol=6, suivi=.5,
         amp=(1, 1400, 14, 60), env2=(1, 350, 8, 100), sub=11, vamp=24),
    dict(nom=t("Solo scie", "Saw Lead", "Sierra"), banque=BANQUE_6, a=S_, b=S_, p_suivi=1, derive=1.1, q=5, gain=FORT, coupure=19, c_env=4, c_vel=3, suivi=.6, vib=.22,
         vibmol=.5, lfo=5.6, fondu=700, amp=(4, 4000, 4, 120), env2=(1, 500, 20, 200), gliss=4, legato=1),
    dict(nom=t("Solo carré", "Square Ld", "Cuadrada"), banque=BANQUE_6, a=S_, b=I_, p_suivi=1, phase=.5, phlfo=.1, q=3, gain=FORT, coupure=21, c_env=4, c_vel=3, suivi=.5,
         vibmol=.5, lfo=4.5, amp=(2, 4000, 5, 100), env2=(1, 400, 16, 200), gliss=3, legato=1),
    dict(nom=t("Quinte", "Fifth", "Quinta"), banque=BANQUE_6, a=fixe(DEUX), b=fixe(TROIS), transp=-12, derive=.3, q=4, gain=MOYEN, forme=SATURE, coupure=22, c_env=4,
         c_vel=3, c_mol=5, suivi=.5, amp=(1, 5000, 4, 90), env2=(1, 400, 10, 100), sub=8, suboct=0, gliss=3, legato=1),
    dict(nom=t("Pincé", "Pluck", "Pulsado"), banque=BANQUE_6, a=S_, b=S_, boct=1, p_suivi=1, derive=.5, q=6, gain=FORT, coupure=9, c_env=15, c_vel=4, c_mol=8, suivi=1,
         amp=(1, 900, 48, 250), env2=(1, 170, 0, 170), vamp=24),
    dict(nom=t("Voix", "Voice", "Voz"), banque=BANQUE_6, a=(0, 4, 31), b=(0, 4, 31), bsuit=1, derive=.45, p_env=16, p_mol=10, forme=DOUCE, gain=FORT, vol=.75, q=2,
         coupure=27, vib=.16, vibmol=.4, lfo=5.2, fondu=500, amp=(40, 8000, 3, 180), env2=(250, 1200, 24, 300), sub=6, gliss=3, legato=1),
    dict(nom=t("Chœur", "Choir", "Coro"), banque=BANQUE_6, a=(16, 27, 31), b=(8, 20, 31), derive=1.3, p_lfo=4, p_mol=-10, forme=DOUCE, gain=FORT, q=2, coupure=21,
         c_lfo=1, suivi=.3, lfo=.35, amp=(250, 10000, 2, 600), bruit=2, brp=3),
    dict(nom=t("Cordes", "Strings", "Cuerdas"), banque=BANQUE_6, a=S_, b=S_, p_suivi=1, derive=2.3, phlfo=.08, q=2, gain=FORT, coupure=19, c_env=3, c_mol=6, suivi=.5,
         vib=.07, lfo=4.8, fondu=300, amp=(130, 10000, 2, 450), env2=(200, 2000, 30, 400)),
    dict(nom=t("Nappe", "Pad", "Fondo"), a=(0, 12, 31), b=(0, 16, 31), derive=.6, p_lfo=11, q=8, gain=FORT, coupure=13, c_env=6, c_lfo=5, c_mol=6, suivi=.5, lfo=.18,
         amp=(500, 12000, 1.5, 1200), env2=(900, 4000, 40, 1000)),
    dict(nom=t("Orgue", "Organ", "Órgano"), banque=BANQUE_6, a=(ORGUE, ORGUE + 2, ORGUE + 3), b=(ORGUE, ORGUE + 2, ORGUE + 3), transp=-12, derive=.9, p_mol=2, q=1,
         gain=FORT, forme=DOUCE, coupure=27, vib=.06, vibmol=.3, trem=2, lfo=6.2, amp=(1, 12000, 0, 25), bruit=6, brp=6, brd=30, sub=5, suboct=0,
         vamp=6),
    dict(nom=t("Cloche", "Bell", "Campana"), banque=BANQUE_6, a=(CLOCHE, CLOCHE + 1, CLOCHE + 7), b=(CLOCHE, CLOCHE, CLOCHE + 5), bsuit=1, transp=-12, derive=.7,
         p_env=6, p_suivi=-.4, q=1, gain=MOYEN, coupure=27, c_vel=3, vibmol=.3, amp=(1, 2600, 48, 1400), env2=(1, 1100, 0, 900), vamp=24),
    dict(nom=t("Accord", "Chord", "Acorde"), banque=BANQUE_6, a=fixe(RACINE), b=fixe(ACCORD), transp=-24, q=7, gain=FORT, coupure=17, c_env=13, c_vel=3, c_mol=6,
         suivi=.5, amp=(1, 1500, 24, 180), env2=(1, 280, 4, 200), sub=8, suboct=0),
    dict(nom=t("Flûte", "Flute", "Flauta"), a=(0, 3, 12), b=(0, 0, 8), derive=.25, p_env=3, q=1, gain=FORT, coupure=21, c_vel=3, suivi=.8, vib=.13, vibmol=.4, trem=1.5,
         lfo=5.0, fondu=600, amp=(45, 10000, 2, 120), env2=(20, 250, 0, 100), bruit=8, brp=2, brd=180),
]


if __name__ == "__main__":
    print(LG, "octets par son :", " ".join(CHAMPS))
    for s in SONS:
        print("%-14s %s" % (s["nom"], bloc(s).hex(" ")))
