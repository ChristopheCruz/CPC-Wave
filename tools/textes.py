"""textes.py : tout ce que le synthé écrit à l'écran, en trois langues, et ses lettres.

La langue ne change que des données, jamais le programme.  L'écran est celui de
SEQ-16 : 25 rangées de 40 lettres, en capitales, dessinées avec les lettres du CPC.
Au démarrage, le programme copie celles dont il a besoin depuis la ROM de la machine
(src/demarrage.asm) : la disquette ne les contient pas.

    LANGUE=en python ...       la langue de la disquette (fr par défaut)
    python tools/textes.py     vérifie que tout tient dans sa place

Un texte est une suite de lettres (leur numéro, voir LETTRES) et d'ordres :
    #80, adresse     la place de la lettre suivante à l'écran
    #81, adresse     la suite du texte est ailleurs
    #88 + n          les couleurs (voir COULEURS)
    #90 + n, #98 + n les couleurs de l'onglet n : son chiffre, son mot
    #C0 + n          n espaces
    #FF              fin
"""
import os
import re
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LANGUES = ("fr", "en", "es")
LANGUE = os.environ.get("LANGUE", "fr")
assert LANGUE in LANGUES, LANGUE

NOM = "CPC-WAVE"                              # le nom affiché : à un seul endroit
LANCEUR = "WAVE"                              # RUN"WAVE, et le mot en haut à gauche


def t(*trois):
    """Le texte de la langue choisie."""
    return trois[0] if len(trois) == 1 else trois[LANGUES.index(LANGUE)]


# --- les lettres ------------------------------------------------------------------------------
# Leur numéro : l'espace, les chiffres, A à Z ; puis, à partir de 63, le reste.  Entre les deux, les
# minuscules des disquettes V4 et V5 : le démarrage les change en capitales dans USER.BNK (ANCIENNES).
CHIFFRES, MAJUSCULES = "0123456789", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
RESTE = 63
LETTRES = " " + CHIFFRES + MAJUSCULES + "\0" * 26 + "+-*.,!>'/:" + "↑↓←→" + "#►?f"
CODE = {c: i for i, c in enumerate(LETTRES) if c != "\0"}
NB_LETTRES = len(LETTRES)
assert LETTRES[RESTE] == "+"
ROM = {"↑": 240, "↓": 241, "←": 242, "→": 243, "►": 246}      # les autres : leur code ASCII
ANCIENNES = {77 + i: c for i, c in enumerate(dict(fr="EEEAACOU", en="", es="AEIOUNAO")[LANGUE])}      # é è ê â à ç ô û ; á é í ó ú ñ Á Ó


def ordre_rom():
    """Pour le démarrage : le code, dans le jeu de lettres du CPC, de chaque numéro (0 : aucune)."""
    return bytes(0 if c == "\0" else ROM.get(c) or ord(c) for c in LETTRES)


def capitales(texte):
    """Comme à l'écran : sans accents ni minuscules (sauf f1)."""
    s = "".join(c for c in unicodedata.normalize("NFD", texte.replace("œ", "oe").replace("Œ", "OE")) if not unicodedata.combining(c))
    return s.upper()


def coder(texte, largeur=None):
    """Un nom -> ses lettres, complétées par des espaces."""
    texte = capitales(texte)
    if largeur is not None:
        assert len(texte) <= largeur, "« %s » : plus de %d lettres" % (texte, largeur)
        texte = texte.ljust(largeur)
    return bytes(CODE[c] for c in texte)


def decoder(octets):
    return "".join(LETTRES[o] if o < NB_LETTRES and LETTRES[o] != "\0" else "?" for o in octets)


def anciennes():
    """Pour le démarrage : les lettres 37 à 84 d'un ancien nom -> celles d'aujourd'hui (les signes ne changent pas)."""
    return bytes(i - 26 if i < RESTE else CODE[ANCIENNES[i]] if i in ANCIENNES else i if i < 77 else 0 for i in range(37, 85))


def remplacantes():
    """{lettre : 8 octets} : les lettres de src/police.asm, pour essayer le programme sans la ROM du CPC."""
    with open(os.path.join(ROOT, "src", "police.asm"), encoding="utf-8") as f:
        L = re.findall(r"^\s+db ((?:#[0-9a-f]{2},){7}#[0-9a-f]{2})", f.read(), re.M)
    assert len(L) == 160
    L = [bytes(int(x[1:], 16) for x in l.split(",")) for l in L]
    autres = {"↑": 0x98, "↓": 0x99, "←": 0x9A, "→": 0x9B}
    r = {c: L[(autres.get(c) or ord(c)) - 32] for c in CODE if c != "►"}
    r["►"] = bytes((0x80, 0xC0, 0xE0, 0xF0, 0xE0, 0xC0, 0x80, 0))
    assert all(any(d) for c, d in r.items() if c != " ")
    return r


def dessins():
    """{lettre : 8 octets}.  ROM_CPC=fichier : les vraies, lues dans une ROM de CPC 6128 (pour les images de la documentation)."""
    rom = os.environ.get("ROM_CPC")
    if not rom:
        return remplacantes()
    with open(rom, "rb") as f:
        f.seek(0x3800)
        m = f.read(0x800)
    return {c: m[8 * a:8 * a + 8] for c, a in ((c, ROM.get(c) or ord(c)) for c in CODE)}


DESSIN = dessins()
# Une lettre dessinée = 16 octets : ses 8 lignes dans l'ordre 0 1 3 2 6 7 5 4 (un seul bit de l'adresse change d'une ligne à la
# suivante), de gauche à droite puis de droite à gauche ; quatre points par octet, dans les deux moitiés
LIGNES = (0, 1, 3, 2, 6, 7, 5, 4)


def etirer(d):
    r = b""
    for k, l in enumerate(LIGNES):
        g, dr = 17 * (d[l] >> 4), 17 * (d[l] & 15)
        r += bytes((dr, g) if k & 1 else (g, dr))
    return r


# --- les couleurs : (fond, lettre), quatre points de chaque encre ----------------------------------
MARINE, ROSE, CYAN, JAUNE = 0x00, 0xF0, 0x0F, 0xFF
COULEURS = [(MARINE, CYAN), (MARINE, JAUNE), (MARINE, ROSE), (ROSE, MARINE), (JAUNE, MARINE), (CYAN, MARINE)]
C_CYAN, C_JAUNE, C_ROSE, C_CHOISI, C_ONGLET, C_CURSEUR = range(0x88, 0x8E)
AT, AILLEURS, CHIFFRE_ONGLET, MOT_ONGLET, BLANCS, FIN = 0x80, 0x81, 0x90, 0x98, 0xC0, 0xFF


def place(rangee, colonne):
    """L'ordre qui mène à cette lettre."""
    a = 0xC000 + 80 * rangee + 2 * colonne
    return bytes([AT, a & 255, a >> 8])


def lettres(texte):
    """Des lettres telles quelles (f1 garde sa minuscule) ; plusieurs espaces de suite n'en font qu'un ordre."""
    r = b""
    for m in re.finditer(r" {2,}|.", texte):
        r += bytes([BLANCS + len(m[0])]) if len(m[0]) > 1 else bytes([CODE[m[0]]])
    return r


def ligne(rangee, colonne, *morceaux, large=None):
    """(couleur, texte)... à partir d'une place ; large : complété par des espaces jusqu'à cette largeur."""
    r, n = place(rangee, colonne), 0
    for couleur, texte in morceaux:
        r += bytes([couleur]) + lettres(texte)
        n += len(texte)
    assert n <= (large or 40 - colonne), (morceaux, n)
    if large and n < large:
        r += bytes([BLANCS + large - n])
    return r


# --- les onglets ----------------------------------------------------------------------------------------
JEU, REGLAGES_, DISQUE = 0, 1, 5                                                            # la vue : 0, 1 à 4, 5
ONGLETS = [t(["JEU", "ONDES", "FILTRE", "VOL", "LFO", "DISQ"], ["PLAY", "WAVE", "FILTER", "VOL", "LFO", "DISK"], ["TOCAR", "ONDA", "FILT", "VOL", "LFO", "DISCO"]),
           t(["JEU", "MOTIF", "BRUIT", "VOL", "LFO", "DISQ"], ["PLAY", "ARP", "NOISE", "VOL", "LFO", "DISK"], ["TOCAR", "ARP", "RUIDO", "VOL", "LFO", "DISCO"])]
MOT_SON, MOT_MIDI = t("SON:", "SND:", "SON:"), "MIDI:"
OUI, NON = t("OUI", "ON", "SI"), t("NON", "OFF", "NO")
MIDI = [NON.ljust(3), OUI.ljust(3)]


def onglets(accords):
    """La rangée du haut : le programme met en jaune plein l'onglet de la vue."""
    mots = ONGLETS[accords]
    reste = 40 - len(LANCEUR) - sum(len(m) + 2 for m in mots)
    assert len(mots) == 6 and reste >= 0, (mots, reste)
    r = place(0, 0) + bytes([C_CHOISI]) + coder(LANCEUR)
    for i, m in enumerate(mots):
        r += bytes([CHIFFRE_ONGLET + i, 0, CODE[str(i + 1)], MOT_ONGLET + i]) + coder(m)
    return r + (bytes([C_CYAN, BLANCS + reste]) if reste else b"") + bytes([FIN])


# --- les banques, les titres ------------------------------------------------------------------------------
BANQUES = [t("Essentiels", "Essentials", "Esenciales"), t("Basses", "Basses", "Bajos"), t("Solos", "Leads", "Solos"),
           t("Nappes", "Pads", "Fondos"), t("Claviers", "Keys", "Teclados"), t("Voix FX", "Voices FX", "Voces FX"),
           t("Accords", "Chords", "Acordes"), t("Perso", "User", "Usuario")]
LIBRE = t("-- Libre", "-- Empty", "-- Libre")        # le nom d'une place vide
ONDE_A, ONDE_B = t("ONDE A", "WAVE A", "ONDA A"), t("ONDE B", "WAVE B", "ONDA B")
FILTRE, ENVELOPPE, ENVELOPPE_2 = t("FILTRE", "FILTER", "FILTRO"), t("ENVELOPPE", "ENVELOPE", "ENVOLVENTE"), t("ENVELOPPE 2", "ENVELOPE 2", "ENVOLVENTE 2")
SORTIE, VOIX = t("SORTIE", "OUTPUT", "SALIDA"), t("VOIX", "VOICE", "VOZ")
VOLUME, FORME = t("VOLUME", "VOLUME", "VOLUMEN"), t("FORME", "SHAPE", "FORMA")


def _sortie(accords, colonne):
    return ligne(15 if accords else 14, colonne, (C_ROSE, SORTIE))


def _disque():
    r = ligne(3, 17, (C_ROSE, t("ENREGISTRER LE SON", "SAVE THE SOUND", "GUARDAR EL SONIDO")))
    for i, (nom, quoi) in enumerate(((t("NOM", "NAME", "NOMBRE"), ""), (t("PLACE", "SLOT", "LUGAR"), ""), (t("FICHIER", "FILE", "ARCHIVO"), "USER.BNK"))):
        r += ligne(5 + i, 17, (C_CYAN, nom.ljust(9) if quoi else nom), *([(C_JAUNE, quoi)] if quoi else []))
    return r


def titres(vue, accords):
    """Les titres roses, à droite."""
    c = 24 if 0 < vue < DISQUE else 17
    r = _sortie(accords, c)
    if vue == DISQUE:
        return r + _disque() + bytes([FIN])
    if accords:
        r = ligne(20, 0, (C_CYAN, " " * 8)) * (vue == JEU) + r
        return r + b"".join(ligne(3 + 4 * i, c, (C_ROSE, "%s %d" % (VOIX, i + 1))) for i in range(3)) + bytes([FIN])
    if vue == JEU:                            # (rien à écrire dans la dernière rangée : le piano y est ; celle des réglages s'efface ici)
        r = ligne(20, 0, (C_CYAN, " " * 8)) + r
        ou = ((3, 17), ONDE_A), ((3, 29), ONDE_B), ((8, 17), FILTRE), ((8, 29), ENVELOPPE)
    else:
        haut, bas = [(ONDE_A, ONDE_B), (FILTRE, ENVELOPPE_2), (ENVELOPPE, VOLUME), (FORME, "LFO")][vue - 1]
        ou = ((3, c), haut), ((9, c), bas)
    return r + b"".join(ligne(*p, (C_ROSE, x)) for p, x in ou) + bytes([FIN])


# --- l'aide : trois rangées par mode (jouer, régler, écrire un nom, quitter ?, disque) ---------------------------
_PAGE, _DEL, _ESC = ("f1-f6", t("PAGE", "PAGE", "PAGINA")), ("DEL", t("REVENIR AU SON D'ORIGINE", "BACK TO ORIGINAL SOUND", "SONIDO ORIGINAL")), \
    ("ESC", t("RETOUR AU JEU", "BACK TO PLAY", "VOLVER A TOCAR"))
AIDES = [
    [[("↑↓", t("SON", "SOUND", "SONIDO")), ("←→", t("BANQUE", "BANK", "BANCO")), _PAGE],
     [("SHIFT↑↓", t("OCTAVE", "OCTAVE", "OCTAVA")), (t("ESPACE", "SPACE", "ESPACIO"), t("COUPER LE SON", "MUTE", "SILENCIO"))],
     [("ESC", t("QUITTER", "QUIT", "SALIR"))]],
    [[("↑↓", t("REGLAGE", "SETTING", "AJUSTE")), ("←→", t("VALEUR", "VALUE", "VALOR")), ("SHIFT←→", t("PAR 10", "BY 10", "DE 10"))], [_PAGE, _DEL], [_ESC]],
    [[("A-Z 0-9", t("ECRIRE LE NOM", "WRITE THE NAME", "ESCRIBIR NOMBRE"))], [("←→", t("CURSEUR", "CURSOR", "CURSOR")), ("DEL", t("EFFACER", "ERASE", "BORRAR"))],
     [("ENTER", t("FINI", "DONE", "LISTO"))]],
    [[(t("QUITTER ?", "QUIT?", "SALIR?"), "")], [("ESC", t("OUI", "YES", "SI")), (t("AUTRE TOUCHE", "ANY OTHER KEY", "OTRA TECLA"), t("NON", "NO", "NO"))], []],
    [[("↑↓", t("PLACE", "SLOT", "LUGAR")), ("COPY", t("NOM", "NAME", "NOMBRE")), ("ENTER", t("ENREGISTRER", "SAVE", "GUARDAR"))], [_PAGE, _DEL], [_ESC]]]


def _aide(i, l):
    m = []
    for k, (touche, quoi) in enumerate(l):
        m += [(C_JAUNE, "  " * bool(k) + touche)] + ([(C_CYAN, " " + quoi)] if quoi else [])
    return ligne(22 + i, 0, *m, large=40)


def aide(mode):
    r = ligne(21, 0, (C_CYAN, ""), large=8) if mode in (1, 2, 4) else b""      # (là où commence le piano)
    return r + b"".join(_aide(i, l) for i, l in enumerate(AIDES[mode])) + bytes([FIN])


# --- les réglages : leur nom (14 lettres), voir tools/reglages.py ------------------------------------------------
_FAM, _IMA, _MOL, _FOR = t("FAMILLE", "FAMILY", "FAMILIA"), t("IMAGE", "FRAME", "IMAGEN"), t("MOLETTE", "WHEEL", "RUEDA"), t("FORCE", "VELOCITY", "FUERZA")
_ATT, _DEC, _TEN, _REL = t("ATTAQUE", "ATTACK", "ATAQUE"), t("DECLIN", "DECAY", "CAIDA"), t("TENUE", "SUSTAIN", "SOSTEN"), t("RELACHE", "RELEASE", "RELAJACION")
_OCT, _DES, _PRO, _DUR = t("OCTAVE", "OCTAVE", "OCTAVA"), t("DESACCORD", "DETUNE", "DESAFINADO"), t("PROFONDEUR", "DEPTH", "PROFUNDIDAD"), t("DUREE", "LENGTH", "DURACION")
_VIT, _GRA, _TRA = t("VITESSE", "SPEED", "VELOCIDAD"), t("GRAIN", "GRAIN", "GRANO"), t("TRANSPOSITION", "TRANSPOSE", "TRANSPOSICION")
REGLAGES = dict(
    onde_a=_FAM, image_a=_IMA, onde_b=_FAM, image_b=_IMA, bsuit=t("SUIT A", "FOLLOW A", "SIGUE A A"), boct=_OCT, derive=_DES,
    phase=t("PHASE", "PHASE", "FASE"), phlfo=t("LFO > PHASE", "LFO > PHASE", "LFO > FASE"), forme=t("SATURATION", "DRIVE", "SATURACION"),
    plfo="LFO", penv=ENVELOPPE_2, pmol=_MOL, psuivi=t("NOTE", "NOTE", "NOTA"),
    type=t("TYPE", "TYPE", "TIPO"), coupe=t("COUPURE", "CUTOFF", "CORTE"), q=t("RESONANCE", "RESONANCE", "RESONANCIA"), cenv=ENVELOPPE_2, clfo="LFO", cmol=_MOL,
    cvel=_FOR, csuivi=t("SUIVI", "TRACKING", "SEGUIMIENTO"),
    att=_ATT, dec=_DEC, sus=_TEN, rel=_REL, att2=_ATT, dec2=_DEC, sus2=_TEN, rel2=_REL,
    lfov=_VIT, lfof=FORME, lforet=t("REPART", "RETRIGGER", "REINICIO"), fondu=t("FONDU", "FADE IN", "ENTRADA"),
    vib=_PRO, vibmol=_MOL, trem=_PRO, transp=_TRA, gliss=t("GLISSE", "GLIDE", "GLIDE"), legato=t("LIE", "LEGATO", "LIGADO"),
    vol=VOLUME, vamp=_FOR, gain=t("GAIN", "GAIN", "GANANCIA"), sub=VOLUME, suboct=_OCT, bruit=VOLUME, brp=_GRA, brd=_DUR,
    motif=t("NOTES", "NOTES", "NOTAS"), motifv=_VIT, saut=t("DEPART", "START", "INICIO"), sautv=_DUR, desac=_DES, souffle=t("MODE", "MODE", "MODO"))
# Les titres, à gauche
SECTIONS = dict(onde_a=ONDE_A, onde_b=ONDE_B, mouvement=t("MOUVEMENT", "MOTION", "MOVIMIENTO"), filtre=FILTRE, env2=ENVELOPPE_2, env=ENVELOPPE,
                niveau=t("NIVEAU", "LEVEL", "NIVEL"), sub=t("SOUS-BASSE", "SUB BASS", "SUBGRAVE"), bruit=t("BRUIT", "NOISE", "RUIDO"), lfo="LFO", vibrato="VIBRATO",
                tremolo="TREMOLO", note=t("NOTE", "NOTE", "NOTA"), motif=t("MOTIF", "ARPEGGIO", "ARPEGIO"), saut=t("SAUT", "JUMP", "SALTO"))
LARGE_NOM, LARGE_VALEUR = 15, 7               # (un nom : 14 au plus, puis un espace)

# --- les valeurs qui sont des mots (7 lettres) ----------------------------------------------------------
FAMILLES = [t("BASE", "BASIC", "BASE"), "FM", t("VOIX", "VOICE", "VOZ"), t("SCIE", "SAW", "SIERRA"), t("SCIE -", "SAW -", "SIERRA-"),
            t("4 CYC", "4 CYC", "4 CIC"), t("ACCORD", "CHORD", "ACORDE"), t("2 CYC", "2 CYC", "2 CIC"), t("3 CYC", "3 CYC", "3 CIC"),
            t("ORGUE", "ORGAN", "ORGANO"), t("CLOCHE", "BELL", "CAMPANA")]
FORMES = [NON, t("DOUCE", "SOFT", "SUAVE"), t("FORTE", "HARD", "FUERTE"), t("REPLI", "FOLD", "PLIEGUE")]
TYPES = [t("GRAVE", "LOW", "GRAVE"), t("BANDE", "BAND", "BANDA")]
LFO = [t("SINUS", "SINE", "SENO"), t("TRIANG.", "TRIANG.", "TRIANG."), t("MONTE", "UP", "SUBE"), t("DESCEND", "DOWN", "BAJA"),
       t("CARRE", "SQUARE", "CUADR."), t("HASARD", "RANDOM", "AZAR")]
GAINS = [t("BAS", "LOW", "BAJO"), t("MOYEN", "MEDIUM", "MEDIO"), t("FORT", "HIGH", "ALTO")]
OCTAVES = ["0", "+1"]
SOUS_OCTAVES = ["0", "-1"]
MOTIFS = [NON, "8", "8 8", "5 8", t("MINEUR", "MINOR", "MENOR"), t("MAJEUR", "MAJOR", "MAYOR"), "8 -8", t("TRILLE", "TRILL", "TRINO")]
SOUFFLES = [NON, t("AVEC", "WITH", "CON"), t("SEUL", "ONLY", "SOLO")]
RIEN = "-"

# --- les messages du disque (17 lettres) -----------------------------------------------------------------------
MESSAGES = ["", t("DISQUE...", "DISK...", "DISCO..."), t("ENREGISTRE !", "SAVED!", "GUARDADO"), t("PAS DE DISQUE", "NO DISK", "SIN DISCO"),
            t("DISQUE PROTEGE", "DISK PROTECTED", "DISCO PROTEGIDO"), t("SANS ", "NO ", "SIN ") + "USER.BNK", t("ERREUR DISQUE", "DISK ERROR", "ERROR DE DISCO")]
RIEN_MSG, ECRIT_MSG, BON_MSG, ABSENT_MSG, PROTEGE_MSG, FICHIER_MSG, ERREUR_MSG = range(7)
LARGE_MESSAGE = 17


# --- les textes tout prêts, par numéro (tools/gen_fenetre.py) ------------------------------------------------------
N_ONGLETS, N_TITRES, N_AIDES, N_MIDI, N_MESSAGES, N_BANQUES = 0, 2, 14, 19, 21, 28


def chaines():
    """([le nom du texte de chaque numéro], {nom : octets, ou (octets, nom de la suite)})"""
    d = {"ong%d" % a: onglets(a) for a in (0, 1)}
    noms = ["ong0", "ong1"]
    for a in (0, 1):
        for v in range(6):
            nom = "tit%d%d" % (a, 1 if a and 0 < v < DISQUE else v)
            d[nom] = (_sortie(a, 17), "disque") if v == DISQUE else titres(v, a)
            noms.append(nom)
    d["disque"] = _disque() + bytes([FIN])
    assert AIDES[1][1:] == AIDES[4][1:]
    d["aide_fin"] = b"".join(_aide(i, l) for i, l in enumerate(AIDES[1]) if i) + bytes([FIN])
    for m in range(5):
        d["aide%d" % m] = (ligne(21, 0, (C_CYAN, ""), large=8) + _aide(0, AIDES[m][0]), "aide_fin") if m in (1, 4) else aide(m)
    noms += ["aide%d" % m for m in range(5)]
    for i, m in enumerate(MIDI):
        d["midi%d" % i] = ligne(1, 19, (C_CYAN, MOT_MIDI), (C_JAUNE, m)) + bytes([FIN])
    noms += ["midi0", "midi1"]
    for i, m in enumerate(MESSAGES):
        d["msg%d" % i] = lettres(m.ljust(LARGE_MESSAGE)) + bytes([FIN])
        noms.append("msg%d" % i)
    for i, m in enumerate(BANQUES):
        d["bnq%d" % i] = lettres(capitales(m).ljust(12)) + bytes([FIN])
        noms.append("bnq%d" % i)
    assert [noms.index(x) for x in ("ong0", "tit00", "aide0", "midi0", "msg0", "bnq0")] == [N_ONGLETS, N_TITRES, N_AIDES, N_MIDI, N_MESSAGES, N_BANQUES]
    assert len(noms) == N_BANQUES + 8
    return noms, d


# --- l'image de chargement (20 lettres) ---------------------------------------------------------------------------
IMAGE_HAUT = t("TABLES D'ONDES", "WAVETABLE SYNTH", "TABLAS DE ONDAS")
IMAGE_BAS = t("AU CLAVIER MIDI", "MIDI KEYBOARD", "TECLADO MIDI")

# --- le chargeur (il écrit avec le jeu de lettres du CPC : pas d'accents) ----------------------------------------
TXT_128 = t("Il faut un CPC de 128 Ko (6128).", "This program needs a 128K CPC (6128).", "Hace falta un CPC de 128 KB (6128).")
TXT_LECTURE = t("Fichier illisible ou abime.", "This file cannot be read or is damaged.", "Archivo ilegible o danado.")
TXT_GOTEK = t("Gotek : choisir a nouveau l'image.", "Gotek: select the image again.", "Gotek: elegir la imagen otra vez.")

NOTES = ["C ", "C#", "D ", "D#", "E ", "F ", "F#", "G ", "G#", "A ", "A#", "B "]


def note(n, serre=False):
    """Une note MIDI : « D 3 », ou « D3 » ; 60 = C 3."""
    return (NOTES[n % 12].strip() if serre else NOTES[n % 12]) + str(n // 12 - 2)


def signes():
    """Pour le démarrage : (ce qu'écrit une touche, son numéro de lettre), sans les lettres ni les chiffres."""
    return b"".join(bytes([ord(c), CODE[c]]) for c in "+-*.,!'/:#?")


def decimal(texte):
    return texte.replace(".", ",") if LANGUE != "en" else texte


def duree(ms):
    """(le nombre, 4 lettres au plus ; l'unité)"""
    if ms < 9.95:
        return decimal("%.1f" % ms), "MS"
    if ms < 995:
        return "%d" % round(ms), "MS"
    return (decimal("%.1f" % (ms / 1000)) if ms < 9950 else "%d" % round(ms / 1000)), "S"


def hertz(f):
    return decimal("%.2f" % f if f < 1 else "%.1f" % f if f < 9.95 else "%.0f" % f)


if __name__ == "__main__":
    for a in (0, 1):
        onglets(a)
        for v in range(6):
            titres(v, a)
    for m in range(5):
        aide(m)
    for x in list(REGLAGES.values()) + list(SECTIONS.values()):
        assert 0 < len(coder(x)) < LARGE_NOM, x
    for i, x in enumerate(BANQUES):
        coder("%d %s" % (i + 1, x), 14)
    for l in (FAMILLES, FORMES, TYPES, LFO, GAINS, OCTAVES, SOUS_OCTAVES, MOTIFS, SOUFFLES, [NON, OUI, RIEN]):
        for x in l:
            coder(x, LARGE_VALEUR)
    for x in MESSAGES:
        coder(x, LARGE_MESSAGE)
    coder(LIBRE, 10)
    print("OK : textes (%s), %d lettres" % (LANGUE, len(CODE)))
