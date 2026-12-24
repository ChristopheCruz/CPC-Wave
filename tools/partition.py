"""partition.py : l'écriture musicale de la démo (tools/gen_noel.py la joue).

Quatre voix, plus des réglages :
    mélodie    le synthé (voie B de la puce) : ses 16 sons, ses molettes, son filtre
    basse      un carré, voie A
    batterie   voie C ; et quand elle se tait :
    accords    trois ou quatre notes jouées à tour de rôle, très vite (voie C)

Le temps s'écrit en tics : 12 par noire.  Les notes : « B4q » = si 4, une noire.
    w h q e s t x  ronde, blanche, noire, croche, double croche, croche de triolet, triple
    .              pointée (B4q.)          -q    un silence
    >              accentuée, et tenue jusqu'à la suivante
Une note dure « porte » millisecondes (un réglage), ou jusqu'à la suivante s'il vaut 0 :
les sons solistes glissent alors de l'une à l'autre.

En mémoire, trois pistes : mélodie et réglages ; basse ; batterie et accords.
"""
import re

TICS = 12
VALEURS = dict(w=48, h=24, q=12, e=6, s=3, t=4, x=2)
NOTES = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
PAIRE_MS = 0.128                              # l'unité de temps de la démo
RAMPE_MS = 11.5                               # une rampe avance à peu près toutes les 11,5 ms
PORTE_MS = 2.048                              # l'unité de la durée des notes

# --- ce que jouent les voies A et C ------------------------------------------------------------
PLUS_GRAVE, PLUS_AIGUE = 24, 103              # notes de la table des périodes
ACCORD_0 = 47                                 # un demi-ton sous la plus grave racine d'un accord
OU_ECARTS = 2 + 2 * (PLUS_AIGUE - PLUS_GRAVE + 1)      # dans la même page : les accords, les frappes
OU_FRAPPES = OU_ECARTS + 32
SORTES = {"": (0, 4, 7, 12), "m": (0, 3, 7, 12), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10), "4": (0, 5, 7, 12), "5": (0, 7, 12, 7),
          "1": (0, 0, 0, 0), "8": (24, 24, 24, 24)}
RANG_SORTE = {n: i for i, n in enumerate(SORTES)}


def periode(note):
    return int(round(62500 / (440 * 2 ** ((note - 69) / 12))))


def offset_note(note):
    """La place d'une note dans la page des périodes."""
    assert PLUS_GRAVE <= note <= PLUS_AIGUE, note
    return 2 + 2 * (note - PLUS_GRAVE)


def ton(f):
    """Une fréquence -> l'octet des tables de batterie : la période, ou 128 + sa valeur / 16."""
    p = 62500 / f
    return int(round(p)) if p < 127.5 else 128 + min(127, int(round(p / 16)))


def coup(volumes, tons=None, bruits=None, lent=False):
    """Une frappe : (volume et mélangeur, hauteur, bruit) toutes les 8 ms (33 ms : lent)."""
    r, n = [len(volumes) | lent << 7], len(volumes)
    for i, v in enumerate(volumes):
        f = tons[min(i, len(tons) - 1)] if tons else None
        b = bruits[min(i, len(bruits) - 1)] if bruits else None
        r += [v | (f is None) << 6 | (b is None) << 5, ton(f) if f else 0, b or 0]
    return r


GROSSE = [225, 160, 119, 90, 74, 63, 57, 52, 50, 48, 47]
FRAPPES = {
    "K": coup([15, 15, 15, 14, 13, 12, 11, 9, 7, 4], GROSSE, [6, None]),                      # grosse caisse
    "S": coup([15, 14, 13, 12, 11, 10, 9, 8, 7, 5, 4, 3, 2, 1], [230, 185, None], [12, 9, 8, 7, 6]),   # caisse claire
    "h": coup([9, 6, 3, 1], None, [1]),                                                       # charleston fermé
    "o": coup([10, 9, 9, 8, 8, 7, 6, 6, 5, 4, 3, 2, 1], None, [1, 2]),                        # charleston ouvert
    "g": coup([8, 5, 9, 7, 5, 4, 2, 1], None, [2, 1]),                                        # grelots
    "c": coup([13, 5, 12, 4, 13, 11, 9, 8, 6, 5, 3, 2, 1], None, [5]),                        # mains
    "T": coup([14, 14, 13, 12, 11, 10, 8, 6, 4, 2], [330, 270, 225, 190, 165, 150, 140, 130], [9, None]),   # tom aigu
    "t": coup([15, 14, 13, 13, 12, 11, 9, 7, 5, 3], [210, 170, 140, 118, 102, 92, 85, 80], [9, None]),      # tom grave
    "C": coup([14, 13, 12, 11, 11, 10, 9, 9, 8, 8, 7, 7, 6, 6, 5, 5, 4, 4, 3, 3, 2, 2, 1, 1], None, [3, 4, 5], lent=True),   # cymbale
    "H": coup([5, 8, 10, 10, 9, 7, 5, 3, 1], None, [7, 6, 5]),                                # le souffle de « ho »
    "V": coup([2, 3, 4, 5, 6, 7, 7, 8, 8, 7, 7, 6, 5, 5, 4, 3, 3, 2, 2, 1], None, [24, 22, 20, 18, 17, 16, 17, 18, 20, 22, 24], lent=True),     # vent
}
RANG_FRAPPE = {n: i for i, n in enumerate(FRAPPES)}
CASES = 32                                    # une enveloppe : 32 volumes, un toutes les 16 ms ; le dernier reste


def descente(*points):
    """(case, volume)... -> 32 volumes ; entre deux points, une droite."""
    r = []
    for i in range(CASES):
        a = max((p for p in points if p[0] <= i), key=lambda p: p[0])
        b = min((p for p in points if p[0] >= i), key=lambda p: p[0], default=a)
        r.append(int(round(a[1] if a == b else a[1] + (b[1] - a[1]) * (i - a[0]) / (b[0] - a[0]))))
    return r


ENVELOPPES = {                                # basse et accords
    "muette": [0] * CASES,
    "pizz": descente((0, 13), (4, 10), (12, 3), (16, 0), (31, 0)),
    "courte": descente((0, 12), (9, 11), (12, 0), (31, 0)),
    "tenue": descente((0, 12), (6, 11), (31, 9)),
    "chant": descente((0, 13), (3, 12), (31, 8)),
    "plaque": descente((0, 10), (4, 8), (12, 4), (18, 0), (31, 0)),
    "nappe": descente((0, 9), (31, 6)),
    "harpe": descente((0, 9), (6, 7), (31, 1)),
}
RANG_ENV = {n: CASES * i for i, n in enumerate(ENVELOPPES)}
assert len(ENVELOPPES) <= 8 and RANG_ENV["muette"] == 0
FINIES = {n for n, e in ENVELOPPES.items() if e[-1] == 0}          # celles qui s'éteignent seules


# --- l'écriture ----------------------------------------------------------------------------------
def note(texte):
    """« F#4 », « Bb3 » -> numéro MIDI (do 4 = 60)"""
    m = re.fullmatch(r"([A-G])([#b]?)(-?\d)", texte)
    assert m, texte
    return NOTES[m.group(1)] + {"#": 1, "b": -1, "": 0}[m.group(2)] + 12 * (int(m.group(3)) + 1)


def lire(texte):
    """« B4q A4q. -e » -> [(note ou None, tics, signes)]"""
    r = []
    for mot in texte.replace("|", " ").split():
        m = re.fullmatch(r"(-|[A-G][#b]?\d)([whqestx]+)(\.?)(>?)", mot)
        assert m, mot
        d = sum(VALEURS[c] for c in m.group(2))
        r.append((None if m.group(1) == "-" else note(m.group(1)), d * 3 // 2 if m.group(3) else d, m.group(4)))
    return r


REGLAGES = dict(molette="ctl+1", volume="ctl+3", coupure="ctl+4", resonance="ctl+5")
PISTES = "mr", "b", "da"                      # ce que porte chacune


class Partie:
    """Un air : des évènements à des instants comptés en tics."""
    def __init__(self, nom, noire):
        self.nom = nom
        self.tic = int(round(noire / TICS / PAIRE_MS))
        self.noire = self.tic * TICS * PAIRE_MS       # durée de la noire, en ms : un nombre entier de paires par tic (rien ne dérive)
        self.ev, self.fin = {}, 0
        self.valeurs = {}                     # le dernier réglage connu de chaque bouton
        self.porte, self.env = 0, "tenue"

    def met(self, t, quoi, valeur):
        assert t == int(t) and t >= 0, t
        e = self.ev.setdefault(int(t), {})
        if quoi == "r":
            e.setdefault("r", {}).update(valeur)
        else:
            e[quoi] = valeur
        self.fin = max(self.fin, int(t))

    def melodie(self, t, texte, dec=0):
        """Rend la fin.  Les notes longues sont tenues, les autres durent « porte »."""
        suite = lire(texte)
        for k, (n, d, signe) in enumerate(suite):
            if n is not None:
                ms = d * self.noire / TICS
                tenue = bool(signe) or self.porte and ms > 1.7 * self.porte
                self.met(t, "m", n + dec | (128 if tenue else 0))
                libre = k + 1 == len(suite) or suite[k + 1][0] is None
                if libre and (tenue or not self.porte):
                    self.ev.setdefault(t + d, {}).setdefault("m", 0)
            t += d
        self.fin = max(self.fin, t)
        return t

    def basse(self, t, texte, dec=0):
        suite = lire(texte)
        for k, (n, d, _) in enumerate(suite):
            if n is not None:
                self.met(t, "b", n + dec)
                if (k + 1 == len(suite) or suite[k + 1][0] is None) and self.env not in FINIES:
                    self.ev.setdefault(t + d, {}).setdefault("b", 0)
            t += d
        self.fin = max(self.fin, t)
        return t

    def second(self, t, texte, dec=0):
        """La voix C joue une mélodie (entre deux frappes de batterie)."""
        for n, d, _ in lire(texte):
            if n is None:
                self.met(t, "a", 0)
            else:
                n += dec
                self.met(t, "a", (n - ACCORD_0) << 3 | RANG_SORTE["1"] if n <= ACCORD_0 + 31 else (n - 24 - ACCORD_0) << 3 | RANG_SORTE["8"])
            t += d
        self.fin = max(self.fin, t)
        return t

    def batterie(self, t, motif, pas=3, fois=1):
        """Une lettre tous les pas tics ; « . » : rien."""
        for _ in range(fois):
            for c in motif.replace(" ", ""):
                if c != ".":
                    self.met(t, "d", c)
                t += pas
        self.fin = max(self.fin, t)
        return t

    def accord(self, t, nom):
        """« G », « Am », « D7 », « - » (silence) ; « G+ » : une octave plus haut."""
        if nom == "-":
            return self.met(t, "a", 0)
        m = re.fullmatch(r"([A-G][#b]?)(m7|m|7|4|5|1|8|)(\+?)", nom)
        assert m, nom
        r = note(m.group(1) + "3") - ACCORD_0 + 12 * len(m.group(3))
        assert 0 < r < 32, nom
        self.met(t, "a", r << 3 | RANG_SORTE[m.group(2)])

    def regle(self, t, **champs):
        """Des variables du moteur : son=1..16, coupure, resonance, molette (0-127), pliage (128 = rien)..."""
        r = {}
        for k, v in champs.items():
            if k == "son":
                r["ctl+2"] = v - 1
            elif k in REGLAGES:
                r[REGLAGES[k]] = self.valeurs[REGLAGES[k]] = v
                r["regles"] = 1
            elif k == "pliage":
                r["ctl"] = self.valeurs["ctl"] = v
            elif k in ("basse", "accord"):
                r["n_" + k] = RANG_ENV[v]
                if k == "basse":
                    self.env = v
            elif k == "force":
                r["n_velo"] = v
            elif k == "porte":
                self.porte = v
                r["n_porte"] = int(round(v / PORTE_MS))
                assert r["n_porte"] < 256, v
            else:
                r[k] = v
        self.met(t, "r", r)

    def rampe(self, t, bouton, de, vers, tics):
        """Un bouton tourne tout seul : coupure, resonance, molette, volume ou pliage."""
        champ = "ctl" if bouton == "pliage" else REGLAGES[bouton]
        pas = int(round((vers - de) * 256 * RAMPE_MS / (tics * self.noire / TICS)))
        assert pas and abs(pas) < 32768, (self.nom, t, bouton)
        if de != self.valeurs.get(champ):
            self.met(t, "r", {champ: de})
        self.met(t, "r", {"n_ou": "lo(%s)" % champ, "n_pas": pas & 255, "n_pas+1": pas >> 8 & 255, "n_fin": vers})
        self.valeurs[champ] = vers

    def piste(self, quoi):
        """[(évènements, tics jusqu'au suivant)]"""
        ev = {t: {k: v for k, v in e.items() if k in quoi} for t, e in self.ev.items()}
        ev = {t: e for t, e in ev.items() if e}
        for t in [t for t in ev if t >= self.fin]:            # (l'air suivant remet tout à zéro)
            assert not any(ev[t].get(x) for x in "mbda"), (self.nom, "une note après la fin", ev[t])
            del ev[t]
        ev.setdefault(0, {})
        temps = sorted(ev)
        return [(ev[t], (temps[i + 1] if i + 1 < len(temps) else self.fin) - t) for i, t in enumerate(temps)]


# --- la mise en octets -----------------------------------------------------------------------------
def durees(partie, pistes):
    """Huit durées au plus ; les autres attentes sont coupées en aussi peu de morceaux que
    possible.  -> (la table, {durée : ses morceaux})"""
    voulues = [d for pas in pistes for _, d in pas]
    compte = {d: voulues.count(d) for d in set(voulues)}

    def couper(table):
        """Pour chaque durée, le moins de morceaux possible (ou None)."""
        mieux = {0: []}
        for d in range(1, max(compte) + 1):
            r = [mieux[d - x] + [x] for x in table if x <= d and mieux[d - x] is not None]
            mieux[d] = min(r, key=len) if r else None
        return None if any(mieux[d] is None for d in compte) else {d: sorted(mieux[d], reverse=True) for d in compte}

    def cout(table):
        m = couper(table)
        return 1e9 if m is None else sum(compte[d] * len(m[d]) for d in compte)

    limite = 32000 * PAIRE_MS / partie.noire * TICS
    possibles = [d for d in range(1, 97) if d < limite]
    table = sorted(compte, key=lambda d: (-compte[d], d))[:8]
    table = [d for d in table if d in possibles]
    while cout(table) >= 1e9:                 # il manque une petite durée : elle remplace la moins utile
        if len(table) == 8:
            table.pop()
        table.insert(0, 1 if 1 not in table else min(set(possibles) - set(table)))
    while True:                               # puis on améliore, un échange à la fois
        essais = [table[:k] + [d] + table[k + 1:] for k in range(len(table)) for d in possibles if d not in table]
        if len(table) < 8:
            essais += [table + [d] for d in possibles if d not in table]
        meilleur = min(essais, key=cout)
        if cout(meilleur) >= cout(table):
            break
        table = meilleur
    table.sort()
    return table, couper(table)


def octets_pas(e, rang):
    """Une étape : une liste d'octets, écrits comme en assembleur."""
    t = rang
    r = []
    for bit, quoi in ((7, "m"), (6, "b"), (5, "d"), (4, "a")):
        if quoi in e:
            t |= 1 << bit
            v = e[quoi]
            if quoi == "d":
                v = OU_FRAPPES + 2 * RANG_FRAPPE[v]
            elif quoi == "b" and v:
                v = offset_note(v)
            r.append("%d" % v)
    if e.get("r"):
        t |= 8
        r.append("%d" % len(e["r"]))
        for champ, v in e["r"].items():
            r += ["lo(%s)" % champ, v if isinstance(v, str) else str(int(v) & 255)]
    assert t < 192, "192 et plus annoncent un renvoi"
    return tuple(["%d" % t] + r)


DEFAUTS = {"ctl": 128, "ctl+1": 0, "ctl+3": 127, "ctl+4": 64, "ctl+5": 64, "regles": 1, "n_velo": 22, "n_basse": RANG_ENV["tenue"],
           "n_accord": RANG_ENV["plaque"], "n_pas": 0, "n_pas+1": 0, "n_porte": 0, "v_choc": 0, "v_ho": 0, "v_rideau": 25}


RENVOI = 192                                  # 192 + nombre d'étapes (63 au plus), adresse ; ou 192, l'air suivant


def renvois(etapes, seuil):
    """[(étape, None) ou (étape, d'où, longueur)] : les passages déjà écrits tels quels, quand
    on y gagne au moins « seuil » octets."""
    n, ecrit, vus, r, i = len(etapes), [False] * len(etapes), {}, [], 0
    while i < n:
        if etapes[i] is None:                 # (fin d'une piste : jamais lue)
            i += 1
            continue
        mieux, ou = 0, None
        for j in vus.get(etapes[i], []):
            l = 0
            while i + l < n and l < 63 and j + l < i and ecrit[j + l] and etapes[j + l] == etapes[i + l] and etapes[i + l] \
                    and etapes[i + l][0] != str(RENVOI):
                l += 1
            gain = sum(len(x) for x in etapes[i:i + l]) - 3
            if gain > mieux:
                mieux, ou, longueur = gain, j, l
        if mieux >= seuil:
            r.append((i, ou, longueur))
            i += longueur
        else:
            r.append((i, None))
            ecrit[i] = True
            vus.setdefault(etapes[i], []).append(i)
            i += 1
    return r


def compiler(parties):
    """Tous les airs -> (lignes d'assembleur, taille).  Les passages déjà écrits deviennent
    des renvois ; après le dernier air, le premier."""
    etapes, tables, debuts, durees_de = [], [], {}, []
    for k, p in enumerate(parties):
        pistes = [p.piste(q) for q in PISTES]
        table, morceaux = durees(p, pistes)
        ms = tuple(int(round(d * p.tic)) for d in table)
        if ms not in tables:
            tables.append(ms)
        durees_de.append(tables.index(ms))
        for i, pas in enumerate(pistes):
            debuts[len(etapes)] = k, i
            for e, d in pas:
                assert d, (p.nom, "deux étapes au même instant")
                for j, x in enumerate(morceaux[d]):
                    etapes.append(octets_pas(e if j == 0 else {}, table.index(x)))
            etapes.append((str(RENVOI), str((k + 1) % len(parties))) if i == 0 else None)       # la mélodie mène à l'air suivant

    def poids(r):
        return sum(3 if x[1] is not None else len(etapes[x[0]]) for x in r)

    sortie = min((renvois(etapes, seuil) for seuil in range(1, 40)), key=poids)
    cibles = {x[1] for x in sortie if x[1] is not None}
    lignes, taille = [], poids(sortie)
    for x in sortie:
        if x[0] in debuts:
            k, i = debuts[x[0]]
            lignes.append("air_%d_%d:                      ; %s, %s" % (k, i, parties[k].nom, ("mélodie", "basse", "batterie et accords")[i]))
        if x[0] in cibles:
            lignes.append("p_%d:" % x[0])
        if x[1] is None:
            lignes.append("        db " + ",".join(etapes[x[0]]))
        else:
            lignes.append("        db %d,lo(p_%d),hi(p_%d)" % (RENVOI + x[2], x[1], x[1]))
    for k, ms in enumerate(tables):
        lignes.append("durees_%d: dw %s" % (k, ",".join(str(v) for v in ms)))
        taille += 2 * len(ms)
    lignes.append("airs:     dw %s" % ",".join("durees_%d,%s" % (d, ",".join("air_%d_%d" % (k, i) for i in range(len(PISTES))))
                                                for k, d in enumerate(durees_de)))
    lignes.append("d_defauts: db " + ",".join("lo(%s),%d" % x for x in DEFAUTS.items()))
    return lignes, taille + 8 * len(parties) + 2 * len(DEFAUTS)


def tables(page_env, page_notes):
    """Une page d'enveloppes ; une page : périodes, accords, adresses des frappes ; puis les frappes."""
    l = ["        org #%04X" % (page_env << 8)]
    l += ["        db " + ",".join(map(str, e)) + "     ; " + n for n, e in ENVELOPPES.items()]
    l += ["        org #%04X" % (page_notes << 8), "        db 0,0"]
    l += ["        dw " + ",".join(str(periode(n)) for n in range(PLUS_GRAVE, PLUS_AIGUE + 1))]
    l += ["        db " + ",".join(str(2 * x) for s in SORTES.values() for x in s)]
    l += ["        dw " + ",".join("f_%d" % i for i in range(len(FRAPPES)))]
    return l + ["f_%d: db %s     ; %s" % (i, ",".join(map(str, f)), n) for i, (n, f) in enumerate(FRAPPES.items())]
