"""textes.py : tout ce que le synthé écrit à l'écran, en trois langues, et sa police.

La langue ne change que des données, jamais le programme : chaque texte a une
place fixe (LARGEUR lettres, 5 pour une valeur, 7 pour le nom d'un réglage).  Le
code de la machine est donc le même sur les trois disquettes.

    LANGUE=en python ...       la langue de la disquette (fr par défaut)
    python tools/textes.py     vérifie que tout tient dans sa place

Dans la mémoire, une lettre est son numéro dans la police (LETTRES) : seulement
celles dont cette langue a besoin.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LANGUES = ("fr", "en", "es")
LANGUE = os.environ.get("LANGUE", "fr")
assert LANGUE in LANGUES, LANGUE

NOM = "CPC-WAVE"                              # le nom affiché : à un seul endroit
LANCEUR = "WAVE"                              # RUN"WAVE

LARGEUR = 13                                  # lettres d'une ligne du panneau
ESPAGNOL = {"á": "08107c067ec67e00", "í": "0810003818187e00", "ó": "08107cc6c6c67c00", "ú": "0810c6c6c6c67e00", "ñ": "3458fcc6c6c6c600",
            "Á": "0810386cc6fec600", "Ó": "08107cc6c6c67c00"}
FLECHES = dict(zip("↑↓←→", (0x98, 0x99, 0x9A, 0x9B)))

# Les lettres, dans l'ordre de leurs numéros : l'espace, les chiffres, A à Z, a à z, puis le reste
CHIFFRES, MAJUSCULES, MINUSCULES = "0123456789", "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz"
ACCENTS = dict(fr="éèêâàçôû", en="", es="áéíóúñÁÓ")
NB_LETTRES = 86                               # (la même place dans les trois langues)


# --- la police ------------------------------------------------------------------------------
def dessins():
    """{lettre : 8 octets}, lu dans src/police.asm (codes 32 à 191)."""
    with open(os.path.join(ROOT, "src", "police.asm"), encoding="utf-8") as f:
        L = re.findall(r"^\s+db ((?:#[0-9a-f]{2},){7}#[0-9a-f]{2})", f.read(), re.M)
    assert len(L) == 160
    L = [bytes(int(x[1:], 16) for x in l.split(",")) for l in L]
    r = {}
    for c in LETTRES:
        r[c] = bytes.fromhex(ESPAGNOL[c]) if c in ESPAGNOL else L[(FLECHES.get(c) or c.encode("utf-8")[-1]) - 32]
        assert any(r[c]) or c == " ", "la lettre %s n'a pas de dessin" % c
    return r


LETTRES = " " + CHIFFRES + MAJUSCULES + MINUSCULES + "+-*.,!>'/:" + "↑↓←→" + ACCENTS[LANGUE]
CODE = {c: i for i, c in enumerate(LETTRES)}
DESSIN = dessins()
assert len(LETTRES) <= NB_LETTRES, len(LETTRES)
POLICE = b"".join(DESSIN[c] for c in LETTRES).ljust(8 * NB_LETTRES, b"\0")


def coder(texte, largeur):
    """Le texte en numéros de lettres, complété par des espaces."""
    texte = texte.replace("œ", "oe")
    assert len(texte) <= largeur, "« %s » : plus de %d lettres" % (texte, largeur)
    return bytes(CODE[c] for c in texte.ljust(largeur))


def decoder(octets):
    return "".join(LETTRES[o] if o < len(LETTRES) else "?" for o in octets)


def t(*trois):
    """Le texte de la langue choisie."""
    return trois[0] if len(trois) == 1 else trois[LANGUES.index(LANGUE)]


# --- les couleurs d'une ligne : une sorte (x 16) et une place --------------------------------
#     deux couleurs : la seconde commence à cette place
CYAN_BLANC, BLANC_CYAN, INVERSE, JAUNE, CURSEUR = 0x00, 0x10, 0x20, 0x30, 0x40


class Ligne:
    """13 lettres, un style, et combien de lettres peuvent changer (la place jusqu'au texte voisin)."""
    def __init__(self, texte, style=CYAN_BLANC, large=LARGEUR):
        self.texte, self.style, self.large = texte, style, large
        assert len(texte) <= large, "« %s » : plus de %d lettres" % (texte, large)

    def octets(self):
        return coder(self.texte, LARGEUR) + bytes([self.style])


# --- les banques ------------------------------------------------------------------------------
BANQUES = [t("Essentiels", "Essentials", "Esenciales"), t("Basses", "Basses", "Bajos"), t("Solos", "Leads", "Solos"),
           t("Nappes", "Pads", "Fondos"), t("Claviers", "Keys", "Teclados"), t("Voix et FX", "Voices, FX", "Voces y FX"),
           t("Accords", "Chords", "Acordes"), t("Perso", "User", "Usuario")]
LIBRE = t("- libre -", "- empty -", "- libre -")


def titres():
    return [Ligne("%d %s" % (i + 1, n), CYAN_BLANC | 2) for i, n in enumerate(BANQUES)]


# --- l'aide, en bas : quatre morceaux par mode (jouer, régler, écrire un nom, quitter ?) --------
AIDE_LARGE = 7, 12, 13, 7


def aides():
    modes = [
        [("↑↓", t("son", "snd", "son")), ("f1-8", t("banque", "bank", "banco")), ("RETURN", t("régler", "edit", "editar")),
         ("ESC", t("fin", "end", "fin"))],
        [("↑↓←→", ""), ("", t("régler", "edit", "ajustar")), ("TAB", t("page", "page", "página")), ("ESC", t("fin", "end", "fin"))],
        [("←→", ""), ("A-Z 0-9", ""), ("RETURN", "ok"), ("", "")],
        [("ESC", ""), ("", t("quitter", "quit", "salir")), (t("ESPACE", "SPACE", "ESPACIO"), t("rester", "stay", "no")), ("", "")]]
    r = []
    for m in modes:
        for (touche, quoi), large in zip(m, AIDE_LARGE):
            r.append(Ligne((touche + " " + quoi).strip(), CYAN_BLANC | len(touche), large))
    return r


# --- les titres des cadres : son riche, puis accords ----------------------------------------------
def cadres():
    riche = [("Osc A", BLANC_CYAN | 13), ("Osc B", BLANC_CYAN | 13), (t("Filtre", "Filter", "Filtro"), BLANC_CYAN | 13),
             ("Vol", JAUNE), ("Env", CYAN_BLANC | 13), ("LFO", BLANC_CYAN | 13)]
    v = t("Voix", "Voice", "Voz")
    accords = [(v + " 1", JAUNE), (v + " 2", CYAN_BLANC | 13), (v + " 3", BLANC_CYAN | 13), ("1", JAUNE), ("2", CYAN_BLANC | 13), ("3", BLANC_CYAN | 13)]
    return [Ligne(x, s, 13 if i % 6 < 3 else 4) for i, (x, s) in enumerate(riche + accords)]


SORTIE = t("Sortie", "Output", "Salida")

# --- les pages de l'éditeur ----------------------------------------------------------------------
PAGES_RICHE = [t("Ondes", "Waves", "Ondas"), t("Mouvement", "Motion", "Movimiento"), t("Filtre", "Filter", "Filtro"),
               t("Enveloppes", "Envelopes", "Envolv."), t("LFO, note", "LFO, note", "LFO, nota"), t("Niveaux", "Levels", "Niveles"),
               t("Son", "Sound", "Sonido")]
PAGES_ACCORDS = [t("Voix", "Voices", "Voces"), t("Enveloppe", "Envelope", "Envolv."), "LFO", t("Niveaux", "Levels", "Niveles"),
                 t("Son", "Sound", "Sonido")]


def titres_pages():
    return [Ligne("%d %s" % (i + 1, n), JAUNE) for p in (PAGES_RICHE, PAGES_ACCORDS) for i, n in enumerate(p)]


# --- les réglages : nom (7 lettres), voir tools/reglages.py ------------------------------------------
REGLAGES = dict(
    onde_a=t("Onde A", "Wave A", "Onda A"), image_a=t("Image A", "Frame A", "Cuadr.A"), onde_b=t("Onde B", "Wave B", "Onda B"),
    image_b=t("Image B", "Frame B", "Cuadr.B"), bsuit=t("B suit", "B link", "B sigue"), boct="Oct. B", derive=t("Désac.", "Detune", "Desaf."),
    phase=t("Phase B", "Phase B", "Fase B"), phlfo=t("LFO>Ph.", "LFO>Ph.", "LFO>Fa."), forme=t("Satur.", "Drive", "Satur."),
    plfo=t("LFO", "LFO", "LFO"), penv=t("Env. 2", "Env. 2", "Env. 2"), pmol=t("Molette", "Wheel", "Rueda"), psuivi=t("Note", "Note", "Nota"),
    type=t("Type", "Type", "Tipo"), coupe=t("Coupure", "Cutoff", "Corte"), q=t("Réson.", "Reson.", "Reson."),
    cenv=t("Env. 2", "Env. 2", "Env. 2"), clfo=t("LFO", "LFO", "LFO"), cmol=t("Molette", "Wheel", "Rueda"), cvel=t("Force", "Veloc.", "Fuerza"),
    csuivi=t("Suivi", "Track", "Seguim."),
    att=t("Attaque", "Attack", "Ataque"), dec=t("Déclin", "Decay", "Caída"), sus=t("Tenue", "Sustain", "Sostén"),
    rel=t("Relâche", "Release", "Relaj."), att2=t("Attaq.2", "Attack2", "Ataque2"), dec2=t("Déclin2", "Decay 2", "Caída 2"),
    sus2=t("Tenue 2", "Sust. 2", "Sosten2"), rel2=t("Relâch2", "Releas2", "Relaj.2"),
    lfov=t("LFO Hz", "LFO Hz", "LFO Hz"), lfof=t("Forme", "Shape", "Forma"), lforet=t("Repart", "Retrig", "Reinic."),
    fondu=t("Fondu", "Fade in", "Entrada"), vib="Vibrato", vibmol=t("Vib.mol", "Vib.whl", "Vib.rue"), trem=t("Trémolo", "Tremolo", "Trémolo"),
    transp="Transp.", gliss=t("Glissé", "Glide", "Glide"), legato=t("Lié", "Legato", "Ligado"),
    vol=t("Volume", "Volume", "Volumen"), vamp=t("Force", "Veloc.", "Fuerza"), gain=t("Gain", "Gain", "Ganan."),
    sub=t("S-basse", "Sub", "Sub"), suboct=t("Oct. SB", "Sub oct", "Sub oct"), bruit=t("Bruit", "Noise", "Ruido"),
    brp=t("Grain", "Grain", "Grano"), brd=t("Durée", "Length", "Duración"[:7]),
    motif=t("Motif", "Pattern", "Motivo"), motifv=t("Mot. Hz", "Pat. Hz", "Mot. Hz"), saut=t("Saut", "Jump", "Salto"),
    sautv=t("Durée", "Length", "Duración"[:7]), desac=t("Désac.", "Detune", "Desaf."), souffle=t("Souffle", "Noise", "Soplo"),
    place=t("Place", "Slot", "Lugar"))

# --- les valeurs qui sont des mots (5 lettres) ----------------------------------------------------------
NON, OUI = t("non", "off", "no"), t("oui", "on", "sí")
FAMILLES = [t("base", "basic", "base"), "FM", t("voix", "voice", "voz"), t("scie", "saw", "sierr"), t("scie-", "saw-", "sier-"),
            t("4 cyc", "4 cyc", "4 cic"), t("acc.", "chord", "acor."), t("2 cyc", "2 cyc", "2 cic"), t("3 cyc", "3 cyc", "3 cic"),
            t("orgue", "organ", "órgan"), t("cloch", "bell", "campa")]
FORMES = [t("non", "off", "no"), t("douce", "soft", "suave"), t("forte", "hard", "dura"), t("repli", "fold", "plieg")]
TYPES = [t("grave", "low", "grave"), t("bande", "band", "banda")]
LFO = [t("sinus", "sine", "seno"), t("trian", "tri", "trian"), t("monte", "up", "sube"), t("desc.", "down", "baja"),
       t("carré", "squar", "cuadr"), t("hasar", "rand", "azar")]
GAINS = [t("bas", "low", "bajo"), t("moyen", "mid", "medio"), t("fort", "high", "alto")]
OCTAVES = ["0", "+1"]
SOUS_OCTAVES = ["0", "-1"]
MOTIFS = [t("non", "off", "no"), "8", "8 8", "5 8", t("mineu", "minor", "menor"), t("majeu", "major", "mayor"), "8 -8", t("trill", "trill", "trino")]
SOUFFLES = [NON, t("avec", "with", "con"), t("seul", "only", "solo")]
RIEN = "-"

# --- la page du son : des actions (12 lettres) et des messages (13) ------------------------------------------
ACTIONS = [t("Enregistrer", "Save", "Guardar"), t("Rétablir", "Undo edits", "Deshacer")]
MESSAGES = ["", t("Disque...", "Disk...", "Disco..."), t("Enregistré !", "Saved!", "¡Guardado!"[1:]), t("Pas de disque", "No disk", "Sin disco"),
            t("Protégé", "Protected", "Protegido"), t("Sans ", "No ", "Sin ") + "USER.BNK", t("Erreur disque", "Disk error", "Error disco")]
RIEN_MSG, ECRIT_MSG, BON_MSG, ABSENT_MSG, PROTEGE_MSG, FICHIER_MSG, ERREUR_MSG = range(7)

# --- l'image de chargement (20 lettres) ---------------------------------------------------------------------------
IMAGE_HAUT = t("TABLES D'ONDES", "WAVETABLE SYNTH", "TABLAS DE ONDAS")
IMAGE_BAS = t("AU CLAVIER MIDI", "MIDI KEYBOARD", "TECLADO MIDI")

# --- le chargeur (il écrit avec le jeu de lettres du CPC : pas d'accents) ----------------------------------------
TXT_128 = t("Il faut un CPC de 128 Ko (6128).", "This program needs a 128K CPC (6128).", "Hace falta un CPC de 128 KB (6128).")
TXT_LECTURE = t("Fichier illisible ou abime.", "This file cannot be read or is damaged.", "Archivo ilegible o danado.")
TXT_GOTEK = t("Gotek : choisir a nouveau l'image.", "Gotek: select the image again.", "Gotek: elegir la imagen otra vez.")


def signes():
    """Pour le démarrage : (ce qu'écrit une touche, son numéro de lettre), sans les lettres ni les chiffres."""
    return b"".join(bytes([ord(c), CODE[c]]) for c in "+-*.,!'/:")


def decimal(texte):
    return texte.replace(".", ",") if LANGUE != "en" else texte


def duree(ms):
    """5 lettres au plus."""
    if ms < 9.95:
        return decimal("%.1fms" % ms) if ms < 9.5 else "10ms"
    if ms < 995:
        return "%dms" % round(ms)
    return decimal("%.1fs" % (ms / 1000)) if ms < 9950 else "%ds" % round(ms / 1000)


def hertz(f):
    return decimal("%.2f" % f if f < 1 else "%.1f" % f if f < 9.95 else "%.0f" % f)


if __name__ == "__main__":
    for l in titres() + aides() + cadres() + titres_pages():
        l.octets()
    for n, x in REGLAGES.items():
        coder(x, 7)
    for l in (FAMILLES, FORMES, TYPES, LFO, GAINS, OCTAVES, SOUS_OCTAVES, MOTIFS, SOUFFLES, [NON, OUI, RIEN]):
        for x in l:
            coder(x, 5)
    for x in ACTIONS:
        coder(x, 12)
    for x in MESSAGES:
        coder(x, LARGEUR)
    print("OK : textes (%s), %d lettres dans la police" % (LANGUE, len(LETTRES)))
