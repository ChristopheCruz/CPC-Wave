"""sons.py : les seize sons du synthé.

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
    vib        profondeur en demi-tons ; vibmol : avec la molette à fond
    vamp       ce que la force de frappe enlève au volume (63 : beaucoup)
    gliss      millisecondes par demi-ton, quand deux notes se chevauchent
"""
import courbes as K

BANQUE_4, BANQUE_6 = 0xC4, 0xC6
DROITE, DOUCE, SATURE, REPLIE = 0, 1, 2, 3            # saturations (pages de table)
FAIBLE, MOYEN, FORT = 0, 1, 2                        # gain de sortie
BAS, BANDE = 0xFD, 0xDD                              # sortie du filtre

CHAMPS = """banque apage abase amax bpage bbase bmax bsuit boct derive phase phlfo forme type q gain
coupe cenv clfo cmol cvel csuivi plfo penv pmol vib vibmol trem att dec sus rel att2 dec2 sus2 rel2
lfov lfof lforet fondu vamp sub suboct bruit brp brd transp gliss legato""".split()
LG = len(CHAMPS)

DEFAUT = dict(banque=BANQUE_4, a=(0, 0, 0), b=(0, 0, 0), bsuit=0, boct=0, derive=0, phase=0, phlfo=0, forme=DROITE, type=BAS, q=2,
              gain=FORT, coupure=27, c_env=0, c_lfo=0, c_mol=0, c_vel=0, suivi=0, p_lfo=0, p_env=0, p_mol=0, vib=0, vibmol=0, trem=0,
              amp=(1, 1000, 0, 60), env2=(1, 300, 0, 100), lfo=5.0, lfo_forme="sinus", lforet=0, fondu=0, vamp=20, sub=0, suboct=1,
              bruit=0, brp=8, brd=0, transp=0, gliss=0, legato=0)


def quantite(x):
    """Produit du moteur : source (63 au maximum) x quantité / 32, en demi-images ou demi-index."""
    return int(round(x * 2 * 32 / 63))


def bloc(son):
    """Les LG octets d'un son."""
    s = dict(DEFAUT, **{k: v for k, v in son.items() if k not in ("nom", "aide")})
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
    r.update(plfo=quantite(s["p_lfo"]), penv=quantite(s["p_env"]), pmol=quantite(s["p_mol"]))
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
    r.update(vamp=s["vamp"], sub=s["sub"], suboct=s["suboct"], bruit=s["bruit"], brp=s["brp"],
             brd=K.vitesse(s["brd"]) if s["brd"] else 0, transp=s["transp"], legato=s["legato"],
             gliss=K.vitesse(s["gliss"] * 128) if s["gliss"] else 0)
    assert set(r) == set(CHAMPS), set(r) ^ set(CHAMPS)
    assert r["boct"] in (0, 1) and r["suboct"] in (0, 1) and 0 <= r["q"] <= 14 and 0 <= r["gain"] <= 2
    assert 0 <= r["vamp"] <= 63 and 0 <= r["vib"] <= 63 and 0 <= r["vibmol"] <= 63 and 0 <= r["sub"] <= 15 and 0 <= r["bruit"] <= 15
    return bytes(r[c] & 255 for c in CHAMPS)


SONS = [
    dict(nom="Acide", aide="basse, filtre résonant", a=(16, 16, 16), b=(16, 16, 16), q=11, gain=FAIBLE, coupure=6, c_env=13, c_vel=4,
         c_mol=8, amp=(1, 1500, 48, 40), env2=(1, 260, 0, 100), sub=8, legato=1, gliss=8, vamp=16),
]


if __name__ == "__main__":
    print(LG, "octets par son :", " ".join(CHAMPS))
    for s in SONS:
        print("%-14s %s" % (s["nom"], bloc(s).hex(" ")))
