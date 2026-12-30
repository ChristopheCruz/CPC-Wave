"""tranches.py : coupe un programme Z80 en tranches de 64 NOP, un noyau dans chacune.

Le son demande un point toutes les 64 µs, exactement.  Ce module prend du code
ordinaire et glisse le noyau (l'envoi d'un point) entre ses instructions, au
bon instant quel que soit le chemin suivi.

Le temps est compté par paires de tranches (128 NOP) : à mi-cadence, l'onde
n'avance que dans les tranches paires.  Une même instruction doit donc toujours
s'exécuter au même endroit de la paire, sa « phase » (0 à 127).

Trois sortes de noyaux :
  simple    24 NOP ; se sert de A et F
  gardé     26 NOP : A et F sont préservés (dans AF', qui est perdu).  Dans le code
            de contrôle, il remplace le simple quand A ou F servent encore.
  appelé    33 NOP, par RST 8, gardé aussi : dans les morceaux qui changent la
            cadence, les tranches impaires passent toutes par ce seul endroit.
            RST #20 : le même pour les tranches paires.  Un octet au lieu de dix-huit :
            pour les morceaux longs où le temps ne presse pas.
Dans tous les cas la puce reçoit le point 19 NOP après le début de la tranche.

Le code de contrôle est du texte :
    ld a,b : add a,c        des instructions (un noyau peut les séparer)
    &nom ld a,0             étiquette (l'opérande est en nom+1)
    .place 26               que 26 NOP tiennent avant le prochain noyau
    .court c                petit bloc, même durée qu'il soit exécuté ou non ;
                              .sinon ; .fin.  Il tient entre deux noyaux.
    .si nz                  bloc de toute taille, exécuté si Z = 0 ; .sinon ; .fin
    .boucle                 bloc répété ; .jusqua z le termine.  .boucle 8 : toujours huit
                              tours, dont la durée est donc connue d'avance
    .min b   .max b         A = le plus petit (le plus grand) de A et B, 4 NOP
    .appel nom              sous-programme : phases fixées par sa définition
    .serre   .large         à partir d'ici, des noyaux appelés (peu d'octets, mais il faut une pile) ;
                              ou en ligne (moins de temps, et SP peut servir à autre chose)
    .saut nom               saut à un point dont la phase est connue (.saut_si z nom ; si ce
                              point n'existe pas encore, sa phase sera celle d'ici)
    .vers 40                attend la phase 40 ; .etiquette nom
    .compte nom             ajoute au temps la valeur de nom (en paires de tranches)
    .marque nom             retient l'instant, pour calculer une durée
Un bloc « si » dure un nombre entier de paires : il coûte son complément quand
il est exécuté, rien quand il est sauté.

Le temps.  Le trajet le plus court est connu d'avance.  Quand compter est vrai,
chaque bloc exécuté ajoute sa propre durée au registre E', en paires : le programme
sait ainsi l'heure exacte, quel que soit le chemin suivi.
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cpcsim  # noqa: E402

RASM = os.environ.get("RASM", "rasm")
RST_NOYAU, RST_PAIR, RST_ATTENTE = 0x08, 0x20, 0x38
PAIRE, TRANCHE = 128, 64
SIMPLE = 24                                   # durée du noyau simple
LIBRE = TRANCHE - SIMPLE                      # ce qui reste dans une tranche : 40 NOP
ENVOI = 19                                    # la puce reçoit le point après 19 NOP
APPELE, IMPAIR, PAIR, APPELE_P = 59, 63, 127, 123     # phases où commencent les noyaux gardés
APRES = (25, 28, 89, 92)                      # et où le contrôle reprend après eux

INVERSE = dict(nz="z", z="nz", nc="c", c="nc", po="pe", pe="po", p="m", m="p")
RESERVES = set("""a b c d e f h l i r af bc de hl ix iy sp ixh ixl iyh iyl nz z nc po pe p m
    ld push pop ex exx add adc sub sbc and or xor cp inc dec neg cpl scf ccf nop halt di ei im daa
    rla rra rlca rrca rl rr rlc rrc sla sra srl bit set res in out jp jr call ret rst djnz ldi ldir""".split())
_cache = {}
# Attendre en peu d'octets, sans rien changer (il faut une pile) : [(durée, instructions, octets)]
ATTENTES = [(19, ["rst #38"], 1), (12, ["ex (sp),hl", "ex (sp),hl"], 2), (7, ["push hl", "pop hl"], 2), (4, ["inc hl", "dec hl"], 2),
            (3, ["jr $+2"], 2), (1, ["nop"], 1)]
_attente = [(0, [])]


def attente(n):
    """n NOP avec le moins d'octets possible."""
    while len(_attente) <= n:
        k = len(_attente)
        _attente.append(min(((_attente[k - d][0] + o, _attente[k - d][1] + i) for d, i, o in ATTENTES if d <= k), key=lambda x: (x[0], len(x[1]))))
    return _attente[n][1]


def _neutre(i):
    """L'instruction avec des nombres à la place des noms : la durée n'en dépend pas."""
    i = re.sub(r"#[0-9A-Fa-f]+", "#12", i)
    return re.sub(r"(?<![#\w])[A-Za-z_]\w*", lambda m: m.group(0) if m.group(0).lower() in RESERVES else "#12", i)


def durees(instrs):
    """Durée en NOP de chaque instruction, lue dans son code machine."""
    cles = [_neutre(i) for i in instrs]
    neuves = [i for i in dict.fromkeys(cles) if i not in _cache]
    if neuves:
        src = []
        for n, i in enumerate(neuves):
            src += ["org %d" % (n * 8), i]
        src += ["org %d" % (len(neuves) * 8), "nop"]
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "t.asm"), "w") as f:
                f.write("\n".join(src) + "\n")
            r = subprocess.run([RASM, "t.asm", "-o", "t"], cwd=d, capture_output=True, text=True)
            assert r.returncode == 0, r.stdout[-1500:]
            with open(os.path.join(d, "t.bin"), "rb") as f:
                mem = f.read()
        for n, i in enumerate(neuves):
            mot = i.split()[0]
            assert mot not in ("jr", "djnz", "ldir", "halt"), "durée variable : " + i
            c = {"jp": 1 if "(" in i else 3, "call": 5, "ret": 3, "rst": 4}.get(mot) \
                or cpcsim.cpc_nops(mem, n * 8, n * 8 + 100)
            assert c, i
            _cache[i] = c
    return [_cache[k] for k in cles]


def duree(instrs):
    return sum(durees(list(instrs)))


def _parties(ligne):
    """« &a ld b,1 : add a,b » -> [(a, "ld b,1"), (None, "add a,b")]"""
    r = []
    for p in re.split(r"\s+:\s+", ligne.strip()):
        m = re.match(r"&(\w+)\s+(.*)$", p)
        r.append((m.group(1), m.group(2)) if m else (None, p))
    return r


def _nus(instrs):
    return [x for i in instrs for _, x in _parties(i)]


def _effets(i):
    """Ce qu'une instruction lit et remplace, parmi A, la retenue (C) et les autres
    indicateurs (Z).  Ce qui est mal connu compte comme lu : on protège trop, jamais trop peu."""
    mot, _, reste = i.partition(" ")
    ops = [x.strip() for x in reste.split(",")] if reste else []
    d, src = (ops + ["", ""])[:2]
    if mot == "ld":
        return ("A" if src == "a" else ""), ("A" if d == "a" else "")
    if mot in ("add", "adc", "sbc") and d != "a":
        return ("" if mot == "add" else "C"), ("C" if mot == "add" else "CZ")
    if mot in ("add", "adc", "sub", "sbc", "and", "or", "xor", "cp"):
        op = src if d == "a" and src else d
        if (mot, op) == ("xor", "a"):
            return "", "ACZ"
        if (mot, op) == ("sbc", "a"):
            return "C", "ACZ"
        return "A" + "C" * (mot in ("adc", "sbc")), "CZ" + "A" * (mot != "cp")
    if mot in ("inc", "dec"):
        if d in ("bc", "de", "hl", "sp", "ix", "iy"):
            return "", ""
        return ("A" if d == "a" else ""), "Z"
    if mot in ("rlca", "rrca", "rla", "rra"):
        return "A" + "C" * (mot in ("rla", "rra")), "C"
    if mot in ("rl", "rr", "rlc", "rrc", "sla", "sra", "srl"):
        return ("A" if d == "a" else "") + "C" * (mot in ("rl", "rr")), "CZ"
    if mot == "bit":
        return ("A" if src == "a" else ""), "Z"
    if mot in ("res", "set"):
        return ("A" if src == "a" else ""), ""
    if mot == "cpl":
        return "A", ""
    if mot == "neg":
        return "A", "CZ"
    if mot == "scf":
        return "", "C"
    if mot == "out" and d == "(c)":
        return ("A" if src == "a" else ""), ""
    if mot in ("ex", "exx", "nop", "ldi") or mot in ("push", "pop") and d != "af":
        return "", ""
    return "ACZ", ""


def libres(suite):
    """Vrai si les instructions qui suivent ne lisent plus ni A ni les indicateurs actuels."""
    reste = set("ACZ")
    for i in suite:
        if not isinstance(i, str) or i.startswith("."):
            return False
        lu, ecrit = _effets(i)
        if reste & set(lu):
            return False
        reste -= set(ecrit)
        if not reste:
            return True
    return False


def lire(texte):
    """Le texte du contrôle -> arbre : instructions (str) et blocs [mot, condition, contenu, sinon]."""
    pile = [[]]
    for n, l in enumerate(texte.split("\n"), 1):
        l = l.split(";")[0].strip()
        if not l:
            continue
        mot = l.split()[0]
        if mot in (".si", ".court", ".boucle"):
            b = [mot, l.split()[1:], [], None]
            if mot == ".boucle" and b[1]:
                b[3] = int(b[1][0])
            pile[-1].append(b)
            pile.append(b[2])
        elif mot == ".sinon":
            pile.pop()
            pile[-1][-1][3] = []
            pile.append(pile[-1][-1][3])
        elif mot in (".fin", ".jusqua"):
            pile.pop()
            assert pile, "ligne %d : %s en trop" % (n, mot)
            if mot == ".jusqua":
                pile[-1][-1][1] = l.split()[1:]
        else:
            pile[-1].append(l)
    assert len(pile) == 1, "bloc non terminé"
    return pile[0]


# Une écriture dans un autre registre de la puce : quitter celui du volume, écrire,
# y revenir.  Les 40 NOP d'une tranche n'y suffisent pas : le point suivant part
# 2 NOP plus tard (14 pour une ligne du clavier).  L'autre jeu de registres garde
# le port #F6 et la valeur #80 du noyau.
ECRIT_AY = ["ld a,#C0", "out (c),c", "exx", "out (c),a", "out (c),0", "exx",
            "out (c),d", "exx", "out (c),c", "out (c),0", "exx",
            "out (c),e", "exx", "out (c),a", "out (c),0"]
LIT_TOUCHES = ["ld a,9", "out (c),c", "inc b", "inc b", "out (c),l", "out (c),0",   # registre 14 de la puce
               "inc b", "out (c),d", "dec b", "out (c),e", "dec b", "dec b", "in e,(c)",      # une ligne
               "ld b,#F7", "out (c),h", "ld b,#F4", "out (c),a", "inc b", "inc b", "out (c),l", "out (c),0", "exx"]
RETARD_AY, RETARD_TOUCHES = 2, 14


class Tranches:
    def __init__(self):
        self.l, self.t = [], 0
        self.retenues, self.netiq = [], 0
        self.points = {}                      # étiquettes et sous-programmes : (phase d'entrée, de sortie)
        self.appels = 0                       # 1 : noyaux impairs appelés (RST 8) ; 2 : les pairs aussi
        self.longueurs = {}                   # durée des sous-programmes, en NOP
        self.tasse = False                    # True : attentes en peu d'octets (il faut une pile)
        self.compter = False                  # True : les blocs ajoutent leur durée à E'
        self.comptes, self.marques = {}, {}   # durées (paires), instants retenus
        self.prevus, self.longs = {}, set()   # celles du passage précédent ; celles qu'on n'abrège pas

    # --- les briques --------------------------------------------------------------
    @property
    def phase(self):
        return self.t % PAIRE

    def poser(self, instrs):
        for i in instrs:
            for nom, x in _parties(i):
                if nom:
                    self.l.append(nom + ":")
                self.l.append("        " + x)

    def dire(self, instrs):
        """Pose et compte."""
        self.poser(instrs)
        self.t += duree(_nus(instrs))

    def nops(self, n):
        assert n >= 0, n
        self.t += n
        if self.tasse:
            self.poser(attente(n))
        elif n:
            self.l.append("        ds %d" % n)

    def etiquette(self, nom):
        self.l.append(nom + ":")

    def point(self, nom):
        """Une étiquette où l'on saute : sa phase est retenue."""
        assert self.points.get(nom, (self.phase,))[0] == self.phase, (nom, self.points[nom], self.phase)
        self.points[nom] = (self.phase, None)
        self.etiquette(nom)

    def nouvelle(self):
        self.netiq += 1
        return "m_x%d" % self.netiq

    def _retenue(self):
        """À mi-cadence, l'onde n'avance pas dans les tranches impaires : cette
        instruction devient alors ld a,(hl)."""
        e = "m_h%d" % len(self.retenues)
        self.retenues.append(e)
        return "&%s ld l,(hl)" % e

    def _noyau(self, impair, strobe=None, entre=True):
        k = ["exx"] * entre + [self._retenue() if impair else "ld l,(hl)", "inc h", "ld a,(hl)", "dec h",
                               "ld b,#F4", "out (c),a", strobe or "ld b,#F6", "out (c),c", "out (c),0", "exx"]
        self.poser(k)
        self.t += SIMPLE - 1 + entre

    def compte(self, nom):
        """E' += nom, sans toucher aux registres (AF' est perdu).  D'un passage à l'autre, les
        durées sont connues : rien pour 0, des inc e pour les petites."""
        n = self.prevus.get(nom, 99)
        if nom in self.longs or n > 3:
            i = ["ld a,e", "add a," + nom, "ld e,a"]
        else:
            i = ["inc e"] * n
        if i:
            i = ["ex af,af'", "exx"] + i + ["exx", "ex af,af'"]
            self._place(duree(i))
            self.dire(i)

    def _compte(self):
        nom = "q_%d" % len(self.comptes)
        self.comptes[nom] = 0
        self.compte(nom)
        return nom

    def durer(self, nom, nops):
        assert nops >= 0 and nops % PAIRE == 0, (nom, nops)
        self.comptes[nom] = nops // PAIRE

    # --- les boucles réglées à la main ----------------------------------------------
    def noyau(self, strobe=None):
        """Noyau simple, au début exact d'une tranche.  strobe : l'instruction qui charge
        le port ; #E6 : l'écriture touche aussi le port imprimante (A12 = 0), une
        impulsion sort sur STROBE."""
        assert self.t % TRANCHE == 0, self.phase
        self._noyau(self.phase == TRANCHE, strobe)

    def tranche(self, instrs, fin=(), strobe=None):
        """Un noyau et un morceau de calcul, complété à 64 NOP avant « fin »."""
        self.noyau(strobe)
        reste = LIBRE - duree(_nus(instrs)) - duree(_nus(fin))
        assert reste >= 0, (reste, instrs, fin)
        self.dire(instrs)
        self.nops(reste)
        self.dire(fin)
        return reste

    # --- le code de contrôle ----------------------------------------------------------
    def _borne(self, libre=False):
        """NOP jusqu'au prochain noyau ; libre : A et F ne servent plus, il sera simple."""
        p = self.phase
        if p in (0, TRANCHE):                 # (on y est déjà : c'est le noyau de cette tranche)
            return 0
        if p <= TRANCHE:
            fin = APPELE if self.appels else IMPAIR + libre
        else:
            fin = APPELE_P if self.appels == 2 else PAIR + libre
        assert SIMPLE <= p <= fin and not TRANCHE < p < TRANCHE + SIMPLE, "phase %d" % p
        return fin - p

    def _garde(self, libre=False):
        """Le noyau, à son heure."""
        if self.appels and self.phase == APPELE or self.appels == 2 and self.phase == APPELE_P:
            self.poser(["rst #%02X" % (RST_NOYAU if self.phase == APPELE else RST_PAIR)])
            self.t += 4 + 1 + SIMPLE + 1 + 3
        elif libre:
            self._noyau(self.phase == TRANCHE)
        else:
            assert self.phase in (IMPAIR, PAIR), self.phase
            impair = self.phase == IMPAIR
            self.poser(["ex af,af'"])
            self.t += 1
            self._noyau(impair)
            self.poser(["ex af,af'"])
            self.t += 1

    def serrer(self, oui):
        """Peu d'octets (tous les noyaux appelés, attentes courtes ; il faut une pile), ou peu de temps."""
        if oui and self.appels != 2 and (APPELE < self.phase <= TRANCHE or APPELE_P < self.phase):
            self.passe()                      # (l'heure du noyau appelé est passée : encore un en ligne)
        self.appels, self.tasse = (2, True) if oui else (0, False)

    def passe(self, libre=False):
        """Attend et pose le prochain noyau."""
        libre = libre and not (self.appels == 2 or self.appels and 0 < self.phase <= TRANCHE)
        self.nops(self._borne(libre))
        self._garde(libre)

    def _place(self, d, suite=None):
        """Que d NOP tiennent avant le prochain noyau.  suite : ce qui vient après."""
        libre = suite is not None and libres(suite)
        apres = suite is not None and libres(suite[1:])
        if d > self._borne(apres):
            self.passe(libre)
            assert d <= self._borne(), (d, self.phase)

    def instr(self, i, suite=()):
        """Une instruction ; suite : les suivantes, pour savoir si A et F servent encore."""
        self._place(duree(_nus([i])), [_parties(i)[0][1]] + list(suite))
        self.dire([i])

    def vers(self, phase, saut=False):
        """Avance jusqu'à une phase donnée.  saut : pour partir ailleurs, où un noyau en
        ligne prendra la suite (un noyau appelé partirait plus tôt)."""
        phase %= PAIRE
        for _ in range(4):
            p = self.phase
            borne = self._borne()
            if saut and self.appels and p not in (0, TRANCHE):
                borne = (IMPAIR if p <= TRANCHE else PAIR) - p
            if p <= phase and (phase - p) <= borne:
                return self.nops(phase - p)
            self.passe()
        raise AssertionError((self.phase, phase))

    def vers_debut(self, impair=None):
        """Jusqu'au début d'une tranche, où la suite commence par un noyau simple."""
        if impair is not None and (self.phase <= TRANCHE) != impair:      # la tranche d'après
            self.passe()
        self.nops(-self.phase % TRANCHE)

    def _court(self, b):
        """Deux chemins de même durée, sans noyau au milieu."""
        _, (cond, *_), oui, non = b
        non = non or []
        assert all(isinstance(x, str) for x in oui + non), "un bloc court ne contient que des instructions"
        d1, d2 = duree(_nus(oui)), duree(_nus(non))
        jr = cond in ("z", "nz", "c", "nc")
        if d1 == 1 and not non and jr:
            self._place(3)
            e = self.nouvelle()
            self.poser(["jr %s,%s" % (INVERSE[cond], e)] + oui)
            self.etiquette(e)
            self.t += 3
            return
        tete = 2 if jr else 3
        T = max(tete + d1 + 3, 3 + d2)
        self._place(T)
        e, f = self.nouvelle(), self.nouvelle()
        self.poser([("jr %s,%s" if jr else "jp %s,%s") % (INVERSE[cond], e)] + oui)
        n = T - tete - d1 - 3
        self.poser(["ds %d" % n] * (n > 0) + ["jr " + f])
        self.etiquette(e)
        self.poser(non)
        n = T - 3 - d2
        self.poser(["ds %d" % n] * (n > 0))
        self.etiquette(f)
        self.t += T

    def _bloc(self, b):
        mot, args, contenu, sinon = b
        if mot == ".court":
            return self._court(b)
        if mot == ".boucle":
            self._place(5)                    # la place du saut, à la même phase en fin de tour
            for bas in APRES:                 # (et ce saut vient après un noyau)
                if bas - 1 <= self.phase < bas + 3:
                    self.nops(bas + 3 - self.phase)
            e, debut, t0 = self.nouvelle(), self.phase, self.t
            self.etiquette(e)
            self.controle(contenu)
            q = self._compte() if self.compter and not sinon else None      # (chaque tour)
            self.vers(debut - 3)
            self.dire(["jp %s,%s" % (INVERSE[args[0]], e)])
            if q:
                self.durer(q, self.t - t0)
                self.t = t0
            elif sinon:
                self.t = t0 + sinon * (self.t - t0)
            return
        self._place(3)
        e, t0 = self.nouvelle(), self.t
        self.dire(["jp %s,%s" % (INVERSE[args[0]], e)])
        debut = self.phase
        self.controle(contenu)
        if sinon is None:
            fin = contenu[-1]
            if not (isinstance(fin, str) and fin.startswith(".saut ")):       # (sinon la suite est inaccessible)
                q = self._compte() if self.compter else None
                self.vers(debut)
                if q:
                    self.durer(q, self.t - t0 - 3)
            self.etiquette(e)
            self.t = t0 + 3                   # (le temps compté est celui du chemin court)
            return
        f = self.nouvelle()
        q1 = self._compte() if self.compter else None
        self._place(3)
        self.dire(["jp " + f])
        t1, fin = self.t, self.phase
        self.etiquette(e)
        self.t = t0 + 3
        self.controle(sinon)
        q2 = self._compte() if self.compter else None
        self.vers(fin)
        self.etiquette(f)
        if q1:                                # (la branche la plus courte ne compte rien)
            court = min(self.t, t1)
            self.durer(q1, t1 - court)
            self.durer(q2, self.t - court)
            self.t = court
        else:
            self.t = max(self.t, t1)

    def controle(self, arbre):
        """Du texte, ou un arbre rendu par lire()."""
        if isinstance(arbre, str):
            arbre = lire(arbre)
            self._precharger(arbre)
        atomes = []                           # instructions une à une, directives et blocs
        for x in arbre:
            if isinstance(x, list) or x.startswith("."):
                atomes.append(x)
            else:
                atomes += [("&%s " % n if n else "") + i for n, i in _parties(x)]
        nues = [x if isinstance(x, list) or x.startswith(".") else _parties(x)[0][1] for x in atomes]
        for k, x in enumerate(atomes):
            if isinstance(x, list):
                self._bloc(x)
                continue
            mot, *args = x.split()
            if mot in (".min", ".max"):                   # 2 chemins de même durée
                self._place(4)
                e = self.nouvelle()
                self.poser(["cp " + args[0], "jr %s,%s" % ("c" if mot == ".min" else "nc", e), "ld a," + args[0]])
                self.etiquette(e)
                self.t += 4
            elif mot == ".place":
                self._place(int(args[0]))
            elif mot == ".vers":
                self.vers(int(args[0]))
            elif mot in (".serre", ".large"):
                self.serrer(mot == ".serre")
            elif mot == ".etiquette":
                self.etiquette(args[0])
            elif mot == ".compte":
                self.compte(args[0])
            elif mot == ".marque":
                self.marques[args[0]] = self.t
            elif mot == ".appel":
                entree, sortie = self.points[args[0]]
                self.vers(entree - 5, saut=True)
                self.dire(["call " + args[0]])
                self.t += self.longueurs[args[0]]
                assert self.phase == sortie, args[0]
            elif mot in (".saut", ".saut_si"):
                if mot == ".saut_si" and args[-1] not in self.points:
                    self._place(3)
                    self.points[args[-1]] = ((self.t + 3) % PAIRE, None)
                    self.marques[args[-1]] = self.t + 3
                phase = self.points[args[-1]][0]
                self.vers(phase - 3, saut=mot == ".saut")
                self.dire(["jp " + ",".join(args)])
            else:
                assert not mot.startswith("."), x
                self.instr(x, nues[k + 1:k + 24])

    def sous(self, nom, entree, corps, sortie=None):
        """Un sous-programme : corps = du texte, ou une fonction qui pose le code."""
        self.t = self.t - self.phase + PAIRE + entree
        self.etiquette(nom)
        t = self.t
        if callable(corps):
            corps()
        else:
            self.controle(corps)
        if sortie is None:
            self._place(3)
        else:
            self.vers(sortie - 3)
        self.dire(["ret"])
        self.points[nom] = (entree % PAIRE, self.phase)
        self.longueurs[nom] = self.t - t
        return self.t - t

    def _precharger(self, arbre):
        """Toutes les durées d'un coup (un seul appel de l'assembleur)."""
        v = []

        def visite(a):
            for x in a:
                if isinstance(x, list):
                    visite(x[2])
                    visite(x[3] if isinstance(x[3], list) else [])
                elif not x.startswith("."):
                    v.extend(p for _, p in _parties(x))
        visite(arbre)
        durees(v)

    # --- la puce et le clavier -----------------------------------------------------------
    def poser_sous_puce(self, reg=9):
        """m_ay : registre C de la puce <- D (perd A, B, E, F).
        m_touches : E = #40 + ligne -> A = la ligne E du clavier (perd B à L).
        Tous deux reviennent au registre où écrit le noyau : m_ayr+1 et m_tor+1."""
        def ay():
            self.dire(["ld b,#F4", "&m_ayr ld e,%d" % reg])
            self.vers_debut(impair=False)
            self.noyau()
            self.dire(ECRIT_AY)
            assert self.t % TRANCHE == RETARD_AY + 1
            self._noyau(True, entre=False)
        self.sous("m_ay", 119, ay)

        def touches():
            self.dire(["ld d,#92", "ld hl,#82C0", "ld bc,#F40E"])
            self.vers_debut(impair=False)
            self.noyau()
            self.dire(["&m_tor " + LIT_TOUCHES[0]] + LIT_TOUCHES[1:])
            assert self.t % TRANCHE == RETARD_TOUCHES + 1
            self._noyau(True, entre=False)
            self.dire(["ld a,e"])
        self.sous("m_touches", 117, touches)


def noyau_rst(impair=True):
    """Le noyau gardé des tranches impaires, à placer à l'adresse RST_NOYAU ; ou
    des tranches paires, à l'adresse RST_PAIR."""
    return ["ex af,af'", "exx", "&m_impair ld l,(hl)" if impair else "ld l,(hl)", "inc h", "ld a,(hl)", "dec h",
            "ld b,#F4", "out (c),a", "ld b,#F6", "out (c),c", "out (c),0", "exx", "ex af,af'", "ret"]


# À l'adresse RST_ATTENTE : 19 NOP en un octet, appel et retour compris.
ATTENTE = ["ex (sp),hl", "ex (sp),hl", "ret"]
