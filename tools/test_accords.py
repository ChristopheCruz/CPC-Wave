"""test_accords.py : les sons à accords, dans le CPC simulé (tools/banc.py).

Un modèle écrit à part suit chaque touche et chaque réglage : après chacun, les trois
voix en mémoire et les registres de la puce doivent être les siens.  Pendant ce temps
le noyau garde sa cadence, et les banques de mémoire ne bougent pas.
S'y ajoutent, en unités de musicien : la hauteur, les durées, les motifs, le retard des
notes, le passage d'un genre de son à l'autre, l'ancien programme du Pro Micro.

    RASM=... python tools/test_accords.py [nom d'un essai...]
"""
import math
import os
import random
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import banc  # noqa: E402
import banques as B  # noqa: E402
import courbes as K  # noqa: E402
import gen_accords as A  # noqa: E402
import gen_moteur as G  # noqa: E402
import reglages as R  # noqa: E402
import sons as S  # noqa: E402
import test_moteur as TM  # noqa: E402

MS = 1000
SIMPLE = dict(nom="essai", accords=1, desac=0, amp=(1, 8000, 0, 30), vamp=0, vibmol=0)
signe = lambda x: (x & 255) - 256 * (x >> 7 & 1)                       # noqa: E731

CARRES, (XF, XH), ATTAQUE, INVERSE = K.table_carres(), K.table_x(), K.attaque(), K.inverse_attaque()
DECLIN, EXPO, LFOS, REPLI = K.declin(), K.expo(), K.formes_lfo(), K.repli()
PERIODES, DUREES = A.periodes(), A.durees()


def fois(a, b):
    a, b = signe(a), signe(b)
    assert abs(a) + abs(b) <= 127, (a, b)
    return signe(CARRES[a + b & 255] - CARRES[a - b & 255])


def avance(vitesse, logt):
    i = vitesse + logt & 255
    return XF[i] | XH[i] << 8


def duree_reglee(vitesse, bouton):
    return max(33, vitesse + 32 - (bouton >> 1))


class Modele:
    """Ce que tools/gen_accords.py doit faire, en Python."""
    MONTRE = "note et phl phh vit max att force age base veut".split()

    def __init__(self):
        self.voix = [dict(note=255, et=0, ph=0, vit=None, max=None, att=64, force=0, age=0, mo=0, sa=0, br=0, base=None, piano=None, veut=0, hauteur=None, per=None)
                     for _ in range(3)]
        self.l_ph = self.f_ph = 0
        self.r6 = self.r7 = None
        self.departs = []

    def touche(self, note, code, s):
        """code : 32 + force, 64 : relâchée, 65 : tout relâcher"""
        if code >= 64:
            for v in self.voix:
                if v["et"] in (1, 2) and (code == 65 or v["note"] == note):
                    v.update(et=3, max=64, ph=4 * min(63, v["att"]) << 8, vit=duree_reglee(s["rel"], s["ctl"][7]))
            return
        rang = []
        for k, v in enumerate(self.voix):
            v["age"] = min(63, v["age"] + 1)
            rang.append((255 if v["note"] == note else v["age"] | 128 * (v["et"] == 0) | 64 * (v["et"] == 3), -k))
        if not any(v["et"] for v in self.voix):
            self.f_ph = 0
        if s["lforet"]:
            self.l_ph = 0
        v = self.voix[-max(rang)[1]]
        piano = REPLI[note]
        v.update(note=note, et=1, max=64, ph=INVERSE[v["att"]] << 8, age=0, mo=0, sa=0, br=0, piano=piano + 12 * (piano < 36),
                 base=REPLI[note + s["transp"] & 255], vit=duree_reglee(s["att"], s["ctl"][6]), force=(fois(31 - (code & 31), s["vamp"]) + s["vol"]) & 255)
        self.departs.append(note)

    def passe(self, logt, s):
        """Un réglage : les registres 0 à 10."""
        self.l_ph = self.l_ph + avance(s["lfov"], logt) & 0xFFFF
        self.f_ph = min(0xFFFF, self.f_ph + avance(s["fondu"], logt))
        lfo = fois(self.f_ph >> 10, LFOS[s["lfof"]][self.l_ph >> 8]) >> 1
        decale = signe(signe(s["ctl"][0] - 128) >> 2) + (fois(lfo, s["vibp"]) >> 3)
        volume = s["trem"] - (fois(lfo, s["trem"]) >> 1) + s["att_vol"]
        mixe = 0x38
        for k, v in enumerate(self.voix):
            if v["et"]:
                if v["et"] == 2:
                    v.update(vit=s["dec"], max=s["sus"])
                ph = v["ph"] + avance(v["vit"], logt)
                fin, v["ph"] = ph > 0xFFFF, min(0xFFFF, ph)
                if fin and v["max"] >= 63:
                    v["et"], v["ph"] = (2, 0) if v["et"] == 1 else (0, v["ph"])
                v["att"] = min(v["max"], (ATTAQUE if v["et"] == 1 else DECLIN)[v["ph"] >> 8])
                n = v["base"]
                if s["motif"]:
                    v["mo"] = v["mo"] + avance(s["motifv"], logt) & 0xFFFF
                    n += R.MOTIFS[s["motif"]][v["mo"] >> 14]
                h = 16 * n
                if s["saut"]:
                    v["sa"] = min(0xFFFF, v["sa"] + avance(s["sautv"], logt))
                    h += 8 * fois(EXPO[v["sa"] >> 8], s["saut"])
                h += decale + (k - 1) * s["desac"]
                h = max(0, min(1535, h - 16 * A.GRAVE))
                p = int.from_bytes(PERIODES[2 * (h % 192):][:2], "little") >> h // 192
                v["per"], v["hauteur"] = p + 8 >> 4, h
                if s["souffle"]:
                    v["br"] = min(0xFFFF, v["br"] + avance(s["brd"], logt))
                    if v["br"] != 0xFFFF:
                        mixe &= ~(8 << k)
                        if s["souffle"] == 2:
                            mixe |= 1 << k
            if not v["et"]:
                v["att"] = 64
            v["veut"] = 15 - (min(63, v["att"] + v["force"] + volume) >> 2)
        self.r6, self.r7 = s["brp"], mixe


class Suivi:
    """Le modèle, au pas du vrai programme."""
    def __init__(self, b):
        self.b, self.m, self.passes, self.fautes, self.dt = b, None, 0, [], []
        self.t_avant = None
        b.suivi = self
        b.suivi_voix = lambda: [dict(zip(A.CHAMPS, b.lire(A.VOIX + 32 * k, 32))) for k in range(3)] if b.v("poly") else []
        for nom, f in (("m_touche", self.touche), ("m_passe", self.passe), ("m_montre", self.montre), ("m_passage", self.entree)):
            b.arrets[b.sym[nom.upper()]] = f

    def reglages(self):
        b = self.b
        s = dict(zip(S.CHAMPS, b.lire(b.sym["S_" + S.CHAMPS[0].upper()], S.LG)))
        s = {**s, **{a: s[c] for a, c in S.ALIAS.items()}}
        s["transp"], s["saut"] = signe(s["transp"]), signe(s["saut"])
        s.update(ctl=b.lire(b.sym["CTL"], 16), vibp=b.v("vibp"), att_vol=b.v("att_vol"))
        return s

    def entree(self):
        """Le premier passage après un son riche."""
        self.m = Modele()
        self.m.l_ph, self.m.f_ph = self.b.v("l_ph", 2), self.b.v("f_ph", 2)
        self.t_avant = None

    def touche(self):
        de = self.b.c.m.de
        self.m.touche(de & 255, de >> 8, self.reglages())

    def passe(self):
        b, t = self.b, self.b.c.t
        logt = b.v("po_logt")
        if self.t_avant:                      # le temps que le programme croit écoulé
            self.dt.append(((t - self.t_avant) / MS, K.T0 * 2 ** (logt / 8)))
        self.t_avant = t
        self.m.passe(logt, self.reglages())

    def montre(self):
        b, self.passes = self.b, self.passes + 1
        for k, v in enumerate(self.m.voix):
            m = dict(zip(A.CHAMPS, b.lire(A.VOIX + 32 * k, 32)))
            m["ph"] = m["phl"] | m["phh"] << 8
            for c in "note et vit max att force age base veut piano ph".split():
                if v[c] is not None and m[c] != v[c] and not (c in ("ph", "max", "vit") and not v["et"]):
                    self.fautes.append("à %.2f ms, voix %d, %s : %d au lieu de %d" % (b.c.t / MS, k + 1, c, m[c], v[c]))
            if v["per"] is not None and (b.c.ay[2 * k] | b.c.ay[2 * k + 1] << 8) != v["per"]:
                self.fautes.append("à %.2f ms, voix %d : période %d au lieu de %d" % (b.c.t / MS, k + 1, b.c.ay[2 * k] | b.c.ay[2 * k + 1] << 8, v["per"]))
        vu, veut = b.c.ay[6:11], [self.m.r6, self.m.r7] + [v["veut"] for v in self.m.voix]
        if list(vu) != veut:
            self.fautes.append("à %.2f ms : registres 6 à 10 %s au lieu de %s" % (b.c.t / MS, list(vu), veut))


def preparer(*sons, version=3, silence=60 * MS):
    """Un banc où ces sons remplacent les premiers ; le programme du Pro Micro s'est annoncé."""
    b = banc.Banc(sons=[dict(SIMPLE, **s) if "accords" not in s else s for s in sons] or [SIMPLE])
    b.pm.version = version
    Suivi(b)
    b.pm.reglage(0, 8, version)
    b.jouer(silence)
    assert b.v("carte") == version and b.v("lien_ok")
    return b


def verifier(b):
    assert not b.suivi.fautes, b.suivi.fautes[:4]
    assert not b.abime(), b.abime()[:4]
    assert not b.cadence(), b.cadence()[:4]


def muette(b):
    """Le silence complet : trois volumes à zéro, trois voix libres."""
    return not any(b.c.ay[8:11]) and not any(v["et"] for v in b.suivi.m.voix)


def frequence(b, k):
    return 62500 / (b.c.ay[2 * k] | b.c.ay[2 * k + 1] << 8)


# --- les essais ---------------------------------------------------------------------------------------
def hauteurs():
    """Chaque note : la période la plus proche que la puce sache faire."""
    b, pire = preparer({}), 0
    for n in range(24, 109):
        b.pm.note(b.c.t, n, 100)
        b.jouer(b.c.t + 40 * MS)
        k = next(i for i, v in enumerate(b.suivi.m.voix) if v["note"] == n and v["et"])
        juste = K.freq(REPLI[n])
        p = 62500 / frequence(b, k)
        assert abs(p - 62500 / juste) <= .6, (n, p, 62500 / juste)
        if n < 85:
            pire = max(pire, abs(12 * math.log2(frequence(b, k) / juste)))
        b.pm.relache(b.c.t, n)
        b.jouer(b.c.t + 40 * MS)
    b.jouer(b.c.t + 100 * MS)
    assert muette(b)
    verifier(b)
    return "85 notes, au pire %.2f demi-ton d'écart sous le do 6" % pire


def retard():
    """Depuis le silence, puis avec deux notes tenues : de la touche au volume de la voix."""
    b, r = preparer(dict(vib=.1)), {0: [], 2: []}
    rng = random.Random(1)

    def depart(n):
        t = b.c.t
        k0 = len(b.puce)
        b.pm.note(t, n, 100)
        b.jouer(t + 60 * MS)
        k = next(i for i, v in enumerate(b.suivi.m.voix) if v["note"] == n)
        return (next(u for u, reg, v in b.puce[k0:] if reg == 8 + k and v) - t) / MS

    for i in range(24):
        r[0].append(depart(60))
        b.pm.relache(b.c.t, 60)
        b.jouer(b.c.t + 90 * MS + rng.randrange(12 * MS))
    b.pm.note(b.c.t, 48, 100)
    b.pm.note(b.c.t, 52, 100)
    b.jouer(b.c.t + 100 * MS)
    for i in range(24):
        r[2].append(depart(72))
        b.pm.relache(b.c.t, 72)
        b.jouer(b.c.t + 60 * MS + rng.randrange(12 * MS))
    verifier(b)
    moyen = {k: sum(v) / len(v) for k, v in r.items()}
    assert moyen[0] < 14 and moyen[2] < 22 and max(r[2]) < 32, r
    return "du silence %.1f ms (%.1f au pire), sur deux notes tenues %.1f ms (%.1f au pire)" % (moyen[0], max(r[0]), moyen[2], max(r[2]))


def ensemble():
    """Trois touches à 1 ms d'écart : les trois volumes montent ensemble."""
    b, ecarts = preparer({}), []
    rng = random.Random(2)
    for i in range(20):
        t, k0 = b.c.t, len(b.puce)
        for j, n in enumerate(rng.sample(range(40, 90), 3)):
            b.pm.note(t + j * MS, n, 100)
        b.jouer(t + 60 * MS)
        montees = [next(u for u, reg, v in b.puce[k0:] if reg == r and v) for r in (8, 9, 10)]
        ecarts.append((max(montees) - min(montees)) / MS)
        for v in b.suivi.m.voix:
            b.pm.relache(b.c.t, v["note"])
        b.jouer(b.c.t + 80 * MS + rng.randrange(10 * MS))
        assert muette(b)
    verifier(b)
    assert max(ecarts) < 13, ecarts
    return "20 accords, %.1f ms entre la première et la dernière voix (%.1f au pire)" % (sum(ecarts) / len(ecarts), max(ecarts))


def durees():
    """Attaque, déclin et relâche durent ce qui est écrit ; les motifs aussi."""
    b = preparer(dict(amp=(300, 1000, 24, 400)), dict(motif=5, motif_hz=4.0), dict(lfo=5.0, lfo_forme="carre", trem=12))
    t, k0 = b.c.t, len(b.puce)
    b.pm.note(t, 60, 100)
    b.jouer(t + 1500 * MS)
    r = 8 + next(i for i, v in enumerate(b.suivi.m.voix) if v["et"])
    vol = [(u, v) for u, reg, v in b.puce[k0:] if reg == r]
    haut = next(u for u, v in vol if v == 15)
    mi = next(u for u, v in vol if v)                                   # l'amplitude monte tout droit : 3 dB avant la fin = 71 %
    attaque = (haut - t) / MS
    bas = next(u for u, v in vol if u > haut and v == 7)               # maintien 24 dB plus bas : 32 pas de 0,75 dB sur 64
    declin = (bas - haut) / MS - 300 * .29                              # (la fin de l'attaque, puis le déclin)
    assert abs(attaque - 300 * .71) < 45 and mi - t < 40 * MS, (attaque, mi)
    assert abs(declin - 1000 * 32 / 64) < 60, declin
    t, k0 = b.c.t, len(b.puce)
    b.pm.relache(t, 60)
    b.jouer(t + 600 * MS)
    fin = next(u for u, reg, v in b.puce[k0:] if reg == r and not v)
    relache = (fin - t) / MS
    assert abs(relache - 400 / 2) < 40, relache                       # il en restait la moitié
    # le motif : quatre pas par tour, quatre tours par seconde
    b.pm.reglage(b.c.t, 2, 1)
    b.jouer(b.c.t + 100 * MS)
    b.pm.note(b.c.t, 60, 100)
    b.jouer(b.c.t + 40 * MS)
    pas, avant = [], None
    while len(pas) < 13:
        n = round(69 + 12 * math.log2(frequence(b, next(i for i, v in enumerate(b.suivi.m.voix) if v["et"])) / 440))
        if n != avant:
            pas.append((b.c.t, n))
            avant = n
        b.jouer(b.c.t + MS)
    assert [n for _, n in pas[1:9]] in ([64, 67, 72, 60] * 2, [67, 72, 60, 64] * 2), pas
    tour = (pas[12][0] - pas[4][0]) / 2 / MS
    assert abs(tour - 250) < 15, tour
    # le LFO : trémolo carré à 5 Hz
    b.pm.reglage(b.c.t, 2, 2)
    b.pm.relache(b.c.t, 60)
    b.jouer(b.c.t + 100 * MS)
    t, k0 = b.c.t, len(b.puce)
    b.pm.note(t, 60, 100)
    b.jouer(t + 1200 * MS)
    r = 8 + next(i for i, v in enumerate(b.suivi.m.voix) if v["et"])
    v = [(u, x) for u, reg, x in b.puce[k0:] if reg == r and u > t + 100 * MS]
    creux = [u for (_, x), (u, y) in zip(v, v[1:]) if y < x]
    lfo = (creux[-1] - creux[0]) / (len(creux) - 1) / MS
    assert abs(lfo - 200) < 14, lfo
    verifier(b)
    d = b.suivi.dt                                                      # le temps vu par le programme et le vrai
    vrai, cru = [sum(p[k] for p in d if 4 <= p[0] < 16) for k in (0, 1)]           # (au silence, rien ne se calcule)
    assert abs(cru / vrai - 1) < .05, (vrai, cru)
    return "attaque %.0f, déclin %.0f, relâche %.0f, tour de motif %.0f, LFO %.0f ms ; horloge à %+.1f %%" % (attaque, declin, relache, tour, lfo, 100 * (cru / vrai - 1))


def jeu(graine, sons=None, notes=60, vite=(1, 90)):
    """Au hasard : jusqu'à six touches, molettes, tous les réglages.  À la fin, le silence."""
    rng, b = random.Random(graine), preparer(*(sons or []))
    tenues, jouees = [], 0
    while jouees < notes:
        t = b.c.t
        if tenues and (len(tenues) > 5 or rng.random() < .45):
            b.pm.relache(t, tenues.pop(rng.randrange(len(tenues))))
        else:
            n = rng.choice([x for x in range(20, 116) if x not in tenues])
            b.pm.note(t, n, rng.randrange(1, 128))
            tenues.append(n)
            jouees += 1
        if rng.random() < .3:
            k = rng.choice((0, 1, 3, 6, 7))
            b.pm.reglage(t, k, rng.choice((0, 80) if k == 7 else (0, 127 + 128 * (k == 0), rng.randrange(128))))
        if sons and len(sons) > 1 and rng.random() < .06:
            b.pm.reglage(t, 2, rng.randrange(len(sons)))
        b.jouer(t + int(rng.uniform(*vite) * MS))
    b.pm.reglage(b.c.t, 7, 0)                                          # (relâche courte)
    b.jouer(b.c.t + 100 * MS)
    for n in tenues:
        b.pm.relache(b.c.t, n)
    b.jouer(b.c.t + 200 * MS)
    assert not b.pm.attente and len(b.suivi.m.departs) == notes, (len(b.pm.attente), len(b.suivi.m.departs))
    while not muette(b) and b.c.t < t + 9000 * MS:
        b.jouer(b.c.t + 200 * MS)
    b.jouer(b.c.t + 20 * MS)
    assert muette(b), [(v["et"], v["att"]) for v in b.suivi.m.voix]
    assert b.v("muet") == 1 and b.lire(b.sym["CIBLE_N"], 3) == bytes(3)
    verifier(b)
    return "%d notes, %d réglages identiques au modèle" % (notes, b.suivi.passes)


def un_son(k):
    """Un son de la banque des accords."""
    r = jeu(500 + k, [B.ACCORDS[k]], notes=30)
    return "%-11s %s" % (B.ACCORDS[k]["nom"], r)


def rafale():
    """Dix touches d'un coup, plusieurs fois : aucune perdue, les trois dernières sonnent."""
    b, rng = preparer({}), random.Random(9)
    for _ in range(12):
        t, notes = b.c.t, rng.sample(range(36, 97), 10)
        n0 = len(b.suivi.m.departs)
        for i, n in enumerate(notes):
            b.pm.note(t + i * 640, n, 100)
        b.jouer(t + 150 * MS)
        assert b.suivi.m.departs[n0:] == notes, (b.suivi.m.departs[n0:], notes)
        assert {v["note"] for v in b.suivi.m.voix if v["et"] in (1, 2)} == set(notes[-3:])
        rng.shuffle(notes)
        for i, n in enumerate(notes):
            b.pm.relache(b.c.t + i * 640, n)
        b.jouer(b.c.t + 200 * MS)
        assert muette(b)
    verifier(b)
    return "12 rafales de 10 touches"


def ancien():
    """Avec la version 2 du Pro Micro : une seule voix, la dernière touche, et rien ne reste coincé."""
    b, rng = preparer({}, version=2), random.Random(4)
    for _ in range(40):
        n = rng.randrange(36, 97)
        b.pm.note(b.c.t, n, 100)
        b.jouer(b.c.t + rng.randrange(20, 90) * MS)
        assert [v["note"] for v in b.suivi.m.voix if v["et"] in (1, 2)] == [n]
        if rng.random() < .4:
            b.pm.relache(b.c.t)
            b.jouer(b.c.t + 60 * MS)
            assert not [v for v in b.suivi.m.voix if v["et"] in (1, 2)]
    b.pm.relache(b.c.t)
    b.jouer(b.c.t + 120 * MS)
    assert muette(b)
    verifier(b)
    return "40 notes"


def passages():
    """D'un son riche à un son à accords et retour, notes tenues ou non."""
    riche = dict(TM.FRANCHE, nom="riche", accords=0)
    b, rng, n = preparer(riche, SIMPLE, dict(riche, sub=9, bruit=5)), random.Random(5), 0
    for tour in range(14):
        son = (0, 1, 2, 1)[tour % 4]
        b.pm.reglage(b.c.t, 2, son)
        b.jouer(b.c.t + rng.randrange(70, 140) * MS)
        assert bool(b.v("poly")) == (son == 1) == b.pm.accords, (tour, b.v("poly"), b.pm.accords)
        if tour:                                                       # une note tenue d'un genre à l'autre ne reste pas
            assert not b.v("porte") and not any(b.c.ay[r] & 15 for r in (8, 10)), b.c.ay
        b.points.clear(), b.ondes.clear()
        notes = rng.sample(range(40, 90), 3)
        for x in notes:
            b.pm.note(b.c.t, x, 110)
            b.jouer(b.c.t + 70 * MS)
        if son == 1:
            assert sorted(v["note"] for v in b.suivi.m.voix if v["et"] in (1, 2)) == sorted(notes)
        else:
            assert b.v("porte") and b.v("note") == notes[-1] and b.v("e1_et") in (1, 2)
            ecart = TM.hauteur(b, b.c.t - 50 * MS, b.c.t, K.freq(K.repli()[notes[-1]]))
            assert abs(ecart) < 15, ecart                              # (mesuré sur 50 ms seulement)
            TM.verifier(b)
            n += len(b.ondes)
        if rng.random() < .5:                                          # la moitié du temps, on lâche avant de changer
            for x in notes if son == 1 else notes[-1:]:
                b.pm.relache(b.c.t, x if son == 1 else None)
            b.jouer(b.c.t + 80 * MS)
    verifier(b)
    return "14 changements, %d ondes riches justes" % n


def clavier():
    """Le clavier du CPC : trois touches, trois voix ; chacune se relâche."""
    b = preparer({})
    T_, tenues = {**G.E.BASSES, **G.E.HAUTES}, []
    for nom in ("Z", "C", "B", "Q", "E", "T"):
        tenues.append(nom)
        b.c.keys = {8 * T_[x][0] + T_[x][1] for x in tenues[-3:]}
        b.jouer(b.c.t + 140 * MS)
    notes = {G.E.DO_HAUT + i for i, x in enumerate(G.E.HAUTES) if x in "QET"}
    assert {v["note"] for v in b.suivi.m.voix if v["et"] in (1, 2)} == notes, [(v["note"], v["et"]) for v in b.suivi.m.voix]
    b.c.keys = {8 * T_["E"][0] + T_["E"][1]}
    b.jouer(b.c.t + 160 * MS)
    assert [v["note"] for v in b.suivi.m.voix if v["et"] in (1, 2)] == [64]
    esp = G.E.COMMANDES["ESPACE"]
    b.pm.note(b.c.t, 80, 100)
    b.jouer(b.c.t + 60 * MS)
    b.c.keys = {8 * esp[0] + esp[1]}                                   # ESPACE : silence
    b.jouer(b.c.t + 200 * MS)
    assert muette(b)
    verifier(b)
    return "accord, relâche, ESPACE"


def branchement():
    """Le Pro Micro disparaît pendant un accord, puis revient : les notes d'avant s'arrêtent."""
    b = preparer({})
    for n in (60, 64, 67):
        b.pm.note(b.c.t, n, 100)
    b.jouer(b.c.t + 100 * MS)
    b.pm.branche = False
    b.jouer(b.c.t + 800 * MS)
    b.pm.branche, b.pm.synthe, b.pm.suite, b.pm.attente = True, False, 0, []
    t = b.c.t
    while not b.pm.synthe:
        b.jouer(b.c.t + 5 * MS)
        assert b.c.t < t + 3000 * MS, "le Pro Micro n'a pas reconnu le synthé"
    appel = (b.c.t - t) / MS
    b.jouer(b.c.t + 300 * MS)
    assert muette(b) and b.pm.accords
    b.pm.note(b.c.t, 72, 100)
    b.jouer(b.c.t + 60 * MS)
    assert [v["note"] for v in b.suivi.m.voix if v["et"]] == [72]
    verifier(b)
    return "reconnu en %.0f ms, silence, puis une note" % appel


VARIES = [{}, dict(motif=5, motif_hz=12.5, desac=3), dict(saut=-12, saut_ms=80, souffle=1, brd=40, vib=.3, vibmol=.7), dict(trem=6, lfo_forme="hasard", lforet=1, amp=(80, 700, 48, 300), vamp=60), dict(souffle=2, brd=300, transp=-24, saut=24, saut_ms=300, amp=(5, 400, 20, 900))]
ESSAIS = dict([(f.__name__, f) for f in (hauteurs, retard, ensemble, durees, rafale, ancien, passages, clavier, branchement)]
              + [("jeu %d" % k, lambda k=k: jeu(k, [dict(x) for x in VARIES], vite=(1, 90) if k & 1 else (1, 30))) for k in range(4)]
              + [("son %d" % k, lambda k=k: un_son(k)) for k in range(16)])


def lancer(nom):
    t = time.time()
    try:
        return nom, True, ESSAIS[nom](), time.time() - t
    except Exception as e:                             # noqa: BLE001
        import traceback
        return nom, False, "".join(traceback.format_exception(e)[-3:]).strip(), time.time() - t


if __name__ == "__main__":
    noms = [n for n in ESSAIS if not sys.argv[1:] or any(n == a or n.startswith(a + " ") for a in sys.argv[1:])]
    bons = 0
    with Pool(min(12, len(noms))) as p:
        for nom, bon, texte, duree in p.imap_unordered(lancer, noms, chunksize=1):
            bons += bon
            print("%-5s %-12s %s (%.0f s)" % ("OK" if bon else "FAUTE", nom, texte, duree), flush=True)
    print("%d essais sur %d" % (bons, len(noms)))
    sys.exit(bons != len(noms))
