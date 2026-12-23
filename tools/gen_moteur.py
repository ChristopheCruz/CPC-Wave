"""gen_moteur.py : écrit src/moteur.asm, le moteur sonore.

Le principe
-----------
Toutes les 64 µs, le « noyau » (25 NOP) envoie un point de l'onde à la puce
sonore : 15 625 points par seconde.  Dans les 39 NOP qui restent, le programme
prépare l'onde suivante.  Il faut donc couper le calcul en morceaux de 39 NOP
exactement et glisser le noyau entre deux morceaux : ce que fait ce fichier.
Une « tranche » = un noyau et un morceau de calcul = 64 NOP.

Une onde a la longueur exacte de la note (M points), donc les défauts du calcul
tombent sur ses harmoniques et non à côté : pas de souffle.  Elle est recalculée
une fois par « ligne » de la partition (R tranches, voir tools/demos.py).

Le noyau vit dans l'autre jeu de registres et suit une liste chaînée :
    HL' = page LIEN + numéro du point ; LIEN[i] = numéro du point suivant ;
          l'onde est dans la page d'après (ONDE)
    E'  = atténuation (0 à 15) ; C' = #80
    D'  = les bits MIDI reçus (lus sur BUSY, un par point calculé)
Un niveau négatif met le bit 4 du registre de volume à 1 : la puce prend alors
le volume de son enveloppe, arrêtée à 0.  Le silence ne coûte donc aucun test.

Une ligne de la partition (LIGNE_T octets)
    0      atténuation de l'onde prête        1  cadence (#6E, ou #7E : moitié)
    2-15   7 écritures de la puce : registre, valeur
    16-19  onde à calculer : début (256 - M), le même pair, début dans sa
           moitié de page, instruction qui choisit la moitié (res/set 7,e)
    20-23  pas des deux oscillateurs          24-25  leurs phases
    26-27  leurs images (pages)               28-29  tables f et q du filtre
    30     attente                            31-32  pas du dessin de l'onde
    33-35  un octet à changer à l'écran : adresse, valeur (OU exclusif)
    36-37  adresse de la ligne suivante

    python tools/gen_moteur.py       (RASM=chemin de l'assembleur)
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import cpcsim  # noqa: E402
from ay_render import DAC  # noqa: E402

RASM = os.environ.get("RASM", "rasm")
SORTIE = os.path.join(ROOT, "src", "moteur.asm")

# --- la mémoire (pages de 256 octets ; #4000-#7FFF montre les banques) ----------------
PARTITION = 0x1000            # la partition en cours, lignes de LIGNE_T octets
LIGNE_T = 38
Q0 = 0x80                     # 16 tables q
SORTIE0 = 0x90                # niveau et erreur (2 pages)
FORME = 0x92                  # saturation
LIEN, ONDE = 0x93, 0x94       # la liste chaînée et l'onde (page d'après)
RAW = 0x95                    # l'onde avant le filtre
OSC = 0x96                    # dessin : adresses des 16 niveaux, anciens niveaux
COL0 = 216                    # colonnes 0 à 39 = octets 216 à 255 de cette page
ONDE_RANG = 14                # l'onde à l'écran : rangées 14 à 17 (la 1re est 0)
MAIN_REG = 9                  # le volume de la voie B : au centre en stéréo
NOYAU, TRANCHE = 25, 64
LIBRE = TRANCHE - NOYAU       # 39 NOP
RETARD_AY, RETARD_MAX = 3, 15    # retard d'un point : écriture dans la puce, clavier

ETIQ = re.compile(r"^@(\w+): ?(.*)$")
_cache = {}


def nu(i):
    """L'instruction sans son étiquette."""
    m = ETIQ.match(i)
    return m.group(2) if m else i


def durees(instrs):
    """Durée en NOP de chaque instruction, lue dans son code machine."""
    neuves = [i for i in dict.fromkeys(map(nu, instrs)) if i not in _cache]
    if neuves:
        src = []
        for n, i in enumerate(neuves):
            src += ["org %d" % (n * 8), re.sub(r"@\w+(\+\d+)?", "#1234", i)]
        src += ["org %d" % (len(neuves) * 8), "nop"]
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "t.asm"), "w") as f:
                f.write("\n".join(src) + "\n")
            r = subprocess.run([RASM, "t.asm", "-o", "t"], cwd=d, capture_output=True, text=True)
            assert r.returncode == 0, r.stdout[-1500:]
            with open(os.path.join(d, "t.bin"), "rb") as f:
                mem = f.read()
        for n, i in enumerate(neuves):
            c = 3 if i.startswith("jp") else cpcsim.cpc_nops(mem, n * 8, n * 8 + 100)
            assert c, i
            _cache[i] = c
    return [_cache[nu(i)] for i in instrs]


def duree(instrs):
    return sum(durees(list(instrs)))


# Écrire dans un autre registre de la puce, ou lire le clavier, demande de quitter
# le registre du volume puis d'y revenir avant le point suivant.  Les 39 NOP d'une
# tranche n'y suffisent pas tout à fait : le point suivant part donc un peu en
# retard, de 3 NOP pour une écriture, de 15 pour une ligne du clavier.  (Sauter ce
# point, plus simple, s'entendait : un ronronnement à la cadence des lignes.)
# L'autre jeu de registres garde le port #F6 et la valeur #80 du noyau.
PREPARE_AY = ["ld bc,#F4%02X" % MAIN_REG, "ld e,c"]         # B = port A, E = registre du volume
LIT_AY = ["ld c,(hl)", "inc hl", "ld d,(hl)", "inc hl"]     # C = registre, D = valeur
ECRIT_AY = ["ld a,#C0", "out (c),c", "exx", "out (c),a", "out (c),0", "exx",
            "out (c),d", "exx", "out (c),c", "out (c),0", "exx",
            "out (c),e", "exx", "out (c),a"]                # (reste à remettre le port C à 0)
LIT_CLAVIER = ["ld a,%d" % MAIN_REG, "out (c),c", "inc b", "inc b", "out (c),l", "out (c),0",      # registre 14
               "inc b", "out (c),d", "dec b", "out (c),e", "dec b", "dec b", "in e,(c)",            # une ligne
               "ld b,#F7", "out (c),h", "ld b,#F4", "out (c),a", "inc b", "inc b", "out (c),l", "out (c),0"]


class Code:
    def __init__(self):
        self.l, self.tranches, self.retenues = [], 0, []

    def poser(self, instrs):
        for i in instrs:
            m = ETIQ.match(i)
            if m:
                self.l.append("@%s:" % m.group(1))
                i = m.group(2)
            if i:
                self.l.append("        " + i)

    def nops(self, n):
        assert n >= 0, n
        if n:
            self.l.append("        ds %d" % n)

    def retenue(self):
        """À mi-cadence, l'onde n'avance pas dans les tranches impaires : cette
        instruction (ld l,(hl)) devient alors ld a,(hl)."""
        e = "h%d" % len(self.retenues)
        self.retenues.append(e)
        return "@%s: ld l,(hl)" % e

    def noyau(self, top=False, lire=False, entre=True):
        """25 NOP : le point suivant, son niveau, l'écriture dans la puce.
        top  : avec #E6 au lieu de #F6 à l'étiquette strobe, l'écriture touche
               aussi le port imprimante (A12 = 0) : une impulsion sur STROBE
               pour le même prix (src/serum.asm, touche S).
        lire : 12 NOP de plus, un bit de la ligne BUSY entre dans D'.
        entre : False si l'autre jeu de registres est déjà en place."""
        impaire = self.tranches % 2
        self.tranches += 1
        k = ["exx", self.retenue() if impaire else "ld l,(hl)", "inc h", "ld a,(hl)", "dec h", "sub e",
             "ld b,#F4", "out (c),a", "@strobe: ld b,#F6" if top else "ld b,#F6", "out (c),c", "out (c),0"]
        if lire:
            k += ["ld b,#F5", "in b,(c)", "rl b", "rl b", "rl d"]
        k.append("exx")
        assert duree(k) == NOYAU + 12 * lire, duree(k)
        self.poser(k if entre else k[1:])

    def tranche(self, instrs, fin=(), top=False, lire=False):
        """Un noyau et un morceau de calcul, complété à 64 NOP."""
        self.noyau(top, lire)
        reste = LIBRE - 12 * lire - duree(instrs) - duree(fin)
        assert reste >= 0, (reste, instrs)
        self.poser(instrs)
        self.nops(reste)
        self.poser(fin)
        return reste

    def ecriture_ay(self, suite):
        """Deux tranches : C = registre, D = valeur, puis le noyau 3 NOP plus tard.
        suite : instructions du temps qui reste."""
        assert self.tranches % 2 == 0
        self.noyau()
        assert duree(ECRIT_AY) == LIBRE
        self.poser(ECRIT_AY + ["out (c),0"])
        self.noyau_entame(4, suite)

    def ligne_clavier(self, touche):
        """Deux tranches : une ligne du clavier, rangée dans touche."""
        assert self.tranches % 2 == 0
        self.noyau()
        self.poser(LIT_CLAVIER + ["exx"])
        self.noyau_entame(duree(LIT_CLAVIER) + 1 - LIBRE, ["ld a,e", "ld (@%s),a" % touche, "ld hl,(@pl)"])

    def noyau_entame(self, retard, suite):
        """La tranche qui suit : un noyau sans son premier exx, commencé en retard."""
        assert 0 < retard <= RETARD_MAX + 1, retard
        self.noyau(entre=False)
        self.poser(suite)
        self.nops(TRANCHE - retard - (NOYAU - 1) - duree(suite))

    def ranger(self, groupes, fin=()):
        """Répartit des groupes d'instructions dans des tranches.  Un groupe
        n'est jamais coupé ; une fonction pose elle-même deux tranches."""
        sorties, tas, cumul = [], [], 0
        for g in groupes:
            if callable(g):
                if tas:
                    sorties.append(tas)
                    tas, cumul = [], 0
                sorties.append(g)
                continue
            c = duree(g)
            assert c <= LIBRE, (c, g)
            if cumul + c > LIBRE:
                sorties.append(tas)
                tas, cumul = [], 0
            tas = tas + list(g)
            cumul += c
        if cumul + duree(fin) > LIBRE:
            sorties.append(tas)
            tas = []
        sorties.append(tas)
        n, plan = self.tranches, []            # une paire commence sur une tranche paire
        for s in sorties:
            if callable(s):
                if n % 2:
                    plan.append([])
                    n += 1
                n += 2
            else:
                n += 1
            plan.append(s)
        if n % 2:                              # et la suite aussi
            plan.insert(-1, [])
        for k, s in enumerate(plan):
            if callable(s):
                s()
            else:
                self.tranche(s, fin if k == len(plan) - 1 else ())


def lire(*dest):
    """Un octet de la ligne, rangé dans une ou plusieurs instructions."""
    return ["ld a,(hl)", "inc hl"] + ["ld (@%s),a" % d for d in dest]


def lire_mot(dest):
    return [["ld e,(hl)", "inc hl", "ld d,(hl)", "inc hl"], ["ld (@%s),de" % dest]]


def reglages(code, nb_h):
    """Le début d'une ligne : l'onde prête entre en jeu, la suivante est réglée."""
    # La liste chaînée : la fin de l'onde qui joue mène à la nouvelle, qui
    # boucle sur elle-même.  Le changement se fait donc en fin de cycle.
    g = [["ld d,#%02X" % LIEN, "ld a,(@fin1)", "ld e,a", "ld a,(@deb1)", "ld (de),a",
          "ld a,e", "xor #80", "ld e,a", "ld (@fin1),a", "ld a,(@deb1)", "ld (de),a"],
         ["ld a,(hl)", "inc hl", "exx", "ld e,a", "exx"]]
    for i in range(0, nb_h, 9):
        g.append(["ld a,(hl)"] + ["ld (@h%d),a" % j for j in range(i, min(nb_h, i + 9))])
    g += [["inc hl"], PREPARE_AY + LIT_AY]
    g += [lambda: code.ecriture_ay(LIT_AY)] * 6 + [lambda: code.ecriture_ay([])]
    # Le clavier : lignes 5 à 8 en deux passages (ESPACE, 1 à 6, S, ESC)
    for n, autre in ((1, 0x02), (2, 0x0E)):            # #45 / #47, puis #46 / #48
        g += [["ld a,(@cl%d+1)" % n, "xor %d" % autre, "ld (@cl%d+1),a" % n],
              ["ld (@pl),hl", "ld bc,#F40E", "@cl%d: ld de,#92%02X" % (n, 0x44 + n), "ld hl,#82C0"],
              lambda n=n: code.ligne_clavier("touche%d" % n)]
    g += [["ld a,(@touche1)", "ld de,@touche2", "ex de,hl", "and (hl)", "ex de,hl", "inc a", "jp nz,@sortir"],
          lire("fe+1"), lire("bx+2"), lire("deb1"), lire("moitie+1")]
    g += lire_mot("sa+1") + lire_mot("sb+1")
    g += [lire("pa+2"), lire("pb+3"), lire("fa1+1", "fa2+1"), lire("fb1+1", "fb2+1"), lire("fl1+1", "fl2+1"),
          lire("flq+1"), lire("w+1")]
    g += lire_mot("sv+1")
    g += [["ld e,(hl)", "inc hl", "ld d,(hl)", "inc hl", "ld a,(de)", "xor (hl)", "ld (de),a", "inc hl"],
          ["ld a,(hl)", "inc hl", "ld h,(hl)", "ld l,a", "ld (@pl),hl"],
          ["@bk: ld bc,#7FC4", "out (c),c"],                          # les ondes
          ["ld ixh,#%02X" % RAW, "@bx: ld ixl,0"], ["@pa: ld hl,0", "@sa: ld de,0"], ["@pb: ld iy,0", "@sb: ld sp,0"],
          ["@w: ld b,1"]]
    return g


def oscillateurs(c):
    """Deux points par tour : image A + image B, puis la saturation."""
    c.poser(["@raw: "])
    for n in (1, 2):
        c.tranche(["add hl,de", "@fa%d: ld b,0" % n, "ld c,h", "ld a,(bc)", "ld (@t%d+1),a" % n,
                   "add iy,sp", "@fb%d: ld b,0" % n, "ld c,iyh", "ld a,(bc)", "@t%d: add a,0" % n, "ld c,a",
                   "ld b,#%02X" % FORME, "ld a,(bc)", "ld (ix+0),a", "inc ixl"],
                  ["jp nz,@raw"] if n == 2 else [])


def filtre(c):
    """Un point par tour.  IX = passe-bande, IY = passe-bas (8 bits après la virgule) :
         bas += f x bande ; haut = entrée - bas - q x bande ; bande += f x haut
    puis le niveau de la puce ; l'erreur d'arrondi (A') passe au point suivant."""
    c.poser(["@flt: "])
    c.tranche(["ld a,ixh", "ld l,a", "@fl1: ld h,0", "ld c,(hl)", "inc h", "ld b,(hl)", "add iy,bc",
               "@flq: ld h,0", "ld a,(de)", "sub iyh", "add a,(hl)",
               "ld l,a", "@fl2: ld h,0", "ld c,(hl)", "inc h", "ld b,(hl)", "add ix,bc"], top=True)
    c.tranche(["ld a,iyh", "ld l,a", "ex af,af'", "add a,l", "ld l,a", "ld h,#%02X" % SORTIE0, "ld c,(hl)", "inc h", "ld a,(hl)",
               "ex af,af'", "ld a,c", "dec d", "@moitie: res 7,e", "ld (de),a", "set 7,e", "inc d"],
              ["inc e", "jp nz,@flt"], lire=True)


def dessin(c):
    """L'onde à l'écran, deux fois côte à côte : 40 colonnes, deux tranches chacune.
    Un niveau = un tiret de 4 points sur 2 lignes ; l'ancien est effacé."""
    c.poser(["@trace: "])
    c.tranche(["ld a,(bc)", "ld l,a", "ld e,(hl)", "inc l", "ld d,(hl)", "ld a,e", "add a,c", "ld e,a",
               "xor a", "ld (de),a", "set 3,d", "ld (de),a",
               "ld a,e", "add a,40", "ld e,a", "xor a", "ld (de),a", "res 3,d", "ld (de),a",
               "ld e,iyh", "add iy,sp", "ld d,#%02X" % ONDE])          # (le noyau se sert de A)
    c.tranche(["ld a,(de)", "add a,a", "ld (bc),a", "ld l,a", "ld e,(hl)", "inc l", "ld d,(hl)", "ld a,e", "add a,c", "ld e,a",
               "ld a,#F0", "ld (de),a", "set 3,d", "ld (de),a",
               "ld a,e", "add a,40", "ld e,a", "ld a,#F0", "ld (de),a", "res 3,d", "ld (de),a"],
              ["inc c", "jp nz,@trace"])


def fabriquer():
    """Le code (liste de lignes) et le nombre de tranches fixes d'une ligne."""
    c = Code()
    nb = 0
    while True:                               # le nombre de retenues dépend de lui-même
        c.l, c.tranches, c.retenues = [], 0, []
        c.poser(["@ligne: "])
        c.ranger(reglages(c, nb))
        c.poser(["@att: "])                   # attente : complète la ligne à R tranches
        c.tranche([])
        c.tranche([], ["dec b", "jp nz,@att"])
        oscillateurs(c)
        c.ranger([["ld ix,(@sx)"], ["ld iy,(@sy)"], ["ld bc,#7FC5", "out (c),c"], ["ld d,#%02X" % RAW, "@fe: ld e,0"]])
        filtre(c)
        c.ranger([["ld (@sx),ix"], ["ld (@sy),iy"], ["ld a,(@deb1)", "ld iyh,a", "ld iyl,#80"],
                  ["@sv: ld sp,0", "ld bc,#%02X%02X" % (OSC, COL0), "ld h,b"]])
        dessin(c)
        c.ranger([["ld hl,(@pl)"]], fin=["jp @ligne"])
        if len(c.retenues) <= nb:
            break
        nb = len(c.retenues)
    # fixes : tout sauf l'attente (2 tranches par tour), oscillateurs (2 par
    # paire de points), filtre (2 par point) ; le dessin en fait partie
    return c, c.tranches - 2 - 2 - 2 - 2 + 80


ENTETE = """; ============================================================================
; Fichier généré par tools/gen_moteur.py - ne pas modifier à la main.
;
; Le moteur sonore : une onde par ligne de partition, jouée à 15 625 points par
; seconde pendant que la suivante se calcule.  Le principe, les registres et le
; format des lignes sont expliqués dans tools/gen_moteur.py et docs/moteur.md.
;
;   call moteur     HL = première ligne ; interruptions coupées, tables prêtes.
;                   Revient quand une touche des lignes 5 à 8 est enfoncée.
; ============================================================================
"""

ENTREE = """moteur:
        ld (m_pile),sp
        ld (m_pl),hl
        ld hl,m_puce            ; la puce : tout fermé, enveloppe arrêtée à 0
        call puce_liste
        ld hl,0
        ld (m_sx),hl            ; le filtre au repos
        ld (m_sy),hl
        ld hl,#00FF             ; m_fin1 = 255, m_deb1 = 0
        ld (m_fin1),hl
        ld hl,#FFFF
        ld (m_touche1),hl       ; aucune touche
        ld hl,m_retenues        ; pleine cadence : chaque son part du même état
        ld b,M_NB_RET
m_e1:   ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,#6E
        ld (de),a
        djnz m_e1
        xor a
        ex af,af'
        exx
        ld hl,M_LIEN*256+128    ; le noyau commence dans une onde muette
        ld de,15
        ld c,#80
        exx
        ld bc,#F400+M_REG       ; le registre du volume reste choisi
        out (c),c
        ld bc,#F6C0
        out (c),c
        out (c),0
        ld hl,(m_pl)
"""

FIN = """m_sortir:                       ; une touche : retour au menu
        ld sp,(m_pile)
        ld bc,#7FC0
        out (c),c
        ld hl,m_muet
        jp puce_liste

m_puce:                         ; (registre, valeur)..., #FF
        db 7,#3F, 8,0, 9,0, 10,0, 11,1, 12,0, 13,0, #FF
m_muet:
        db 7,#3F, 8,0, 9,0, 10,0, #FF
m_fin1:   db 255                ; dernière case de l'onde qui joue...
m_deb1:   db 0                  ; ... et première de la suivante (dans cet ordre)
m_touche1: db #FF               ; dernières lignes lues du clavier (dans cet ordre)
m_touche2: db #FF
m_pile:   dw 0
m_pl:     dw 0
m_sx:     dw 0
m_sy:     dw 0
"""


def hauteur(n):
    """Hauteur du niveau n à l'écran, de 0 à 15 : les 16 volumes de la puce ne
    sont pas régulièrement espacés (table DAC), le dessin montre le vrai signal."""
    return int(round(15 * float(DAC[n])))


def niveaux():
    """Adresse d'écran des 16 niveaux (tirets de 2 lignes de points), moins
    COL0 : le programme n'ajoute que des octets faibles, sans retenue.  Une
    table pour le vrai signal, une à pas réguliers pour le dessin du menu."""
    txt = []
    for nom, h, quoi in (("m_niveaux", hauteur, "le dessin : adresse des 16 niveaux"),
                         ("m_reguliers", int, "la même, à pas réguliers (menu)")):
        t = []
        for n in range(16):
            y = 2 * (15 - h(n))
            a = 0xC000 + (ONDE_RANG + y // 8) * 80 + (y % 8) * 0x800
            assert (a & 255) + 79 < 256
            t.append(a & 0xFF00 | (a - COL0) & 255)
        txt.append("%-32s; %s\n" % (nom + ":", quoi))
        txt += ["        dw %s\n" % ",".join("#%04X" % a for a in t[i:i + 8]) for i in (0, 8)]
    return "".join(txt)


def ecrire():
    c, fixes = fabriquer()
    corps = "\n".join(x.replace("@", "m_") for x in c.l)
    consts = "".join("%-10s equ %s\n" % (n, v) for n, v in (
        ("PARTITION", "#%04X" % PARTITION), ("LIGNE_T", LIGNE_T), ("M_Q", "#%02X" % Q0), ("M_SORTIE", "#%02X" % SORTIE0),
        ("M_FORME", "#%02X" % FORME), ("M_LIEN", "#%02X" % LIEN), ("M_ONDE", "#%02X" % ONDE), ("M_OSC", "#%02X" % OSC),
        ("M_COL0", COL0), ("M_REG", MAIN_REG), ("M_NB_RET", len(c.retenues)), ("M_FIXES", "%d              ; tranches fixes d'une ligne" % fixes)))
    with open(SORTIE, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTETE + consts + "\n" + ENTREE + corps + "\n" + FIN + niveaux()
                + "m_retenues:                     ; les instructions changées par la mi-cadence\n"
                + "".join("        dw %s\n" % ",".join("m_" + e for e in c.retenues[i:i + 8]) for i in range(0, len(c.retenues), 8)))
    return c, fixes


def fixes():
    """Tranches fixes d'une ligne, lues dans src/moteur.asm."""
    with open(SORTIE, encoding="utf-8") as f:
        return int(re.search(r"^M_FIXES\s+equ (\d+)", f.read(), re.M).group(1))


if __name__ == "__main__":
    c, n = ecrire()
    print("OK : src/moteur.asm ; %d tranches fixes par ligne (dessin compris), %d retenues" % (n, len(c.retenues)))
