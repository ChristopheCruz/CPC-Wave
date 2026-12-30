"""gen_site.py : le site web (docs/), en anglais, français et espagnol.

    python tools/gen_site.py                      les pages (rien à installer)
    RASM=... python tools/gen_site.py --captures  refait d'abord les captures d'écran, puis tout le reste
    python tools/gen_site.py --images             aussi l'image de partage, les icônes et les schémas en PNG
    python tools/gen_site.py --voisins <dossier>  aussi les images des projets voisins (dossier où CPC-SEQ-16, CPC-MIDI et CPC-DISK sont clonés)

**Après un changement de l'écran du synthé** : build.sh, puis --captures.  Toutes les
captures viennent de docs/img/ : celles des pages du synthé sont prises par tools/vues.py
dans le CPC simulé (ROM_CPC = une ROM de CPC 6128, pour ses vraies lettres), chargement
par build.sh.
**Après un changement du son** : RASM=... python tools/gen_audio.py refait les 112 extraits.

Trois pages par langue.  L'accueil est écrit ici, dans les trois langues au même endroit,
par tr(français, anglais, espagnol).  Le mode d'emploi et les réglages sont docs/guide*.md
et docs/settings*.md, mis en page : on ne corrige que les .md.  Les noms des sons et
l'effet de la molette viennent de docs/sounds*.md (tools/gen_docs.py), les airs de
tools/gen_audio.py, les schémas de tools/site/, les noms et les adresses des fichiers à
télécharger de tools/gen_release.py.
tools/test_site.py vérifie que les pages sont à jour.

GitHub Pages sert le dossier docs/ de la branche main : le site est en ligne quelques
minutes après une fusion.
"""
import html
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, "docs")
sys.path.insert(0, HERE)
import gen_audio  # noqa: E402
import gen_release as R  # noqa: E402

BASE = "https://cpc-wave.slr-ai.com/"                       # l'adresse du site (et docs/CNAME)
GH = R.GH
FICHIER = GH + "/blob/main/"                                 # voir un fichier (les télécharger : R.lien)
MIDI = {"en": "https://cpc-midi.slr-ai.com/tutorial.html", "fr": "https://cpc-midi.slr-ai.com/fr/tutoriel.html", "es": "https://cpc-midi.slr-ai.com/es/tutorial.html"}

# Ce qui changera avec le moteur (mesuré par tools/test_ensemble.py et tools/test_accords.py, en simulation)
RETARD_RICHE, RETARD_ACCORDS = (11, 14), (4, 6)              # ms, valeurs médianes, de la touche au son
POINTS = 15625                                               # par seconde

PAGES = {   # langue : accueil, mode d'emploi, réglages
    "en": ("index.html", "guide.html", "settings.html"),
    "fr": ("fr/index.html", "fr/guide.html", "fr/reglages.html"),
    "es": ("es/index.html", "es/guia.html", "es/ajustes.html"),
}
LOCALES = {"en": "en_US", "fr": "fr_FR", "es": "es_ES"}
NOMS = {"en": "English", "fr": "Français", "es": "Español"}
L = "fr"                                                     # langue en cours


# --- les textes -------------------------------------------------------------------------------
def tr(fr, en, es):
    """Le texte dans la langue en cours, avec ses espaces insécables."""
    return typo({"fr": fr, "en": en, "es": es}[L])


def typo(s):
    out, code = [], 0
    for bout in re.split(r"(<[^>]+>)", s):
        if bout.startswith("<"):
            if re.match(r"<(code|pre|kbd)\b", bout):
                code += 1
            elif re.match(r"</(code|pre|kbd)>", bout):
                code -= 1
        elif not code:
            bout = re.sub(r"(?<=\w)'(?=\w)", "’", bout)
            if L == "fr":
                bout = re.sub(r" ([:;?!»])", "\u00a0\\1", bout).replace("« ", "«\u00a0")
            bout = re.sub(r"(\d) (V|k?Ω|µs|ms|s|MHz|k?Hz|%|dB|Ko|KB|K)(?![\w])", "\\1\u00a0\\2", bout)
            bout = re.sub(r"(\d) (?=\d{3}\b)", "\\1\u00a0", bout)
        out.append(bout)
    return "".join(out)


def nombre(n):
    return "{:,}".format(n).replace(",", {"en": ",", "fr": "\u00a0", "es": "\u00a0"}[L])


def entre(a_b, unite="ms"):
    return ("%d–%d\u00a0%s" if L == "en" else "%d à %d\u00a0%s" if L == "fr" else "%d a %d\u00a0%s") % (a_b + (unite,))


def E(s):
    """Pour un attribut."""
    return html.escape(html.unescape(re.sub(r"<[^>]+>", "", s)), quote=True)


def lire(*chemin):
    with open(os.path.join(ROOT, *chemin), encoding="utf-8") as fh:
        return fh.read()


def source(nom, langue=None):
    """docs/guide.md, docs/guide.fr.md..."""
    langue = langue or L
    return nom + (".md" if langue == "en" else ".%s.md" % langue)


def taille(image):
    """(largeur, hauteur) d'un PNG de docs/."""
    with open(os.path.join(DOCS, image), "rb") as fh:
        return struct.unpack(">II", fh.read(24)[16:24])


# --- les morceaux de page ------------------------------------------------------------------------
def lien(url, texte):
    return '<a href="%s">%s</a>' % (url, texte)


def table(tetes, lignes, classe=""):
    th = "".join('<th scope="col">%s</th>' % t for t in tetes)
    corps = "".join("<tr>" + "".join('<td data-label="%s" class="wrapok">%s</td>' % (E(t), c)
                                     for t, c in zip(tetes, li)) + "</tr>\n" for li in lignes)
    return ('<div class="table-wrap%s"><table>\n<thead><tr>%s</tr></thead>\n<tbody>\n%s</tbody></table></div>\n'
            % (classe and " " + classe, th, corps))


def section(sid, titre, corps):
    return ('<section id="%s" aria-labelledby="%s-h">\n<div class="wrap">\n<h2 id="%s-h">%s</h2>\n%s</div>\n</section>\n\n'
            % (sid, sid, sid, titre, corps))


def etapes(*lignes):
    return '<ol class="steps">\n' + "".join("<li>%s</li>\n" % li for li in lignes) + "</ol>\n"


def liste(*lignes):
    return "<ul>\n" + "".join("<li>%s</li>\n" % li for li in lignes) + "</ul>\n"


def cartes(*lignes):
    return '<ul class="grid">\n' + "".join('<li class="card">%s</li>\n' % li for li in lignes) + "</ul>\n"


def ecran(p, nom, alt, titre="", texte="", tot=False):
    """Une capture de docs/img/, dans son cadre."""
    legende = "<figcaption>%s%s</figcaption>" % (titre and "<strong>%s</strong>" % titre, texte) if titre or texte else ""
    image = "img/%s-%s.png" % (nom, L)
    return ('<figure class="crt-fig"><div class="crt"><img src="%s%s" width="%d" height="%d" alt="%s"%s decoding="async"></div>%s</figure>\n'
            % ((p, image) + taille(image) + (E(alt), ' fetchpriority="high"' if tot else ' loading="lazy"', legende)))


# --- les schémas ----------------------------------------------------------------------------------
MOTS = {    # texte des schémas : (anglais, espagnol)
    "CLAVIER MIDI": ("MIDI KEYBOARD", "TECLADO MIDI"), "câble MIDI": ("MIDI cable", "cable MIDI"),
    "OUT vers IN": ("OUT to IN", "OUT a IN"), "MODULE 6N138": ("6N138 MODULE", "MÓDULO 6N138"),
    "chargeur USB": ("USB charger", "cargador USB"), "prise imprimante": ("printer port", "puerto impresora"),
    "34 contacts": ("34 contacts", "34 contactos"), "19-26 masse": ("19-26 ground", "19-26 masa"),
    "notes du": ("keyboard", "notas del"), "clavier": ("notes", "teclado"), "demande": ("request", "petición"), "réponse": ("answer", "respuesta"),
    "CE QUI BOUGE": ("WHAT MOVES", "LO QUE SE MUEVE"),
    "2 enveloppes, LFO, molettes, force de frappe": ("2 envelopes, LFO, wheels, key velocity", "2 envolventes, LFO, ruedas, fuerza al tocar"),
    "table d'ondes": ("wavetable", "tabla de ondas"), "SATURATION": ("DRIVE", "SATURACIÓN"), "quatre formes": ("four shapes", "cuatro formas"),
    "FILTRE": ("FILTER", "FILTRO"), "résonant": ("resonant", "resonante"), "16 NIVEAUX": ("16 LEVELS", "16 NIVELES"),
    "de volume": ("of volume", "de volumen"), "SOUS-BASSE": ("SUB", "SUBGRAVE"), "BRUIT": ("NOISE", "RUIDO"),
    "LA PUCE": ("THE CHIP", "EL CHIP"), "voie A": ("channel A", "canal A"), "voie B": ("channel B", "canal B"), "voie C": ("channel C", "canal C"),
}


def svg(s, titre):
    """Un schéma, avec ses textes dans la langue en cours."""
    def mot(m):
        t = m[1]
        if L != "fr" and t in MOTS:
            t = MOTS[t][0 if L == "en" else 1]
        elif L != "fr" and re.search("[a-zà-ÿ]{2}", t):
            raise SystemExit("gen_site : texte de schéma sans traduction : %r" % t)
        return ">" + typo(t) + "</text>"
    s = re.sub(r">([^<>]+)</text>", mot, s.strip())
    return s.replace("<svg ", '<svg role="img" aria-label="%s" ' % E(titre), 1)


def dessin(nom):
    s = lire("tools", "site", nom + ".svg")
    return s.replace('id="fl"', 'id="fl-%s"' % nom).replace("url(#fl)", "url(#fl-%s)" % nom)      # deux schémas par page


def schema(s, titre, legende):
    defile = tr("Schéma, défilable", "Diagram, scrollable", "Esquema, desplazable")
    return ('<figure><div class="fig" tabindex="0" role="region" aria-label="%s">\n%s\n</div><figcaption>%s</figcaption></figure>\n'
            % (E(defile), svg(s, titre), legende))


def schema_cablage():
    return schema(dessin("cablage"),
        tr("Câblage : le module MIDI reçoit son 5 V et sa masse du Pro Micro, son RX va sur RXI ; TXO du Pro Micro va par 470 ohms sur la broche 11 (BUSY) de la prise imprimante du CPC ; la broche 1 (STROBE) va par 470 ohms sur la broche 2 du Pro Micro ; les masses sont communes",
           "Wiring: the MIDI module takes 5 V and ground from the Pro Micro, its RX goes to RXI; the Pro Micro's TXO goes through 470 ohms to pin 11 (BUSY) of the CPC printer port; pin 1 (STROBE) goes through 470 ohms to pin 2 of the Pro Micro; grounds are common",
           "Cableado: el módulo MIDI recibe 5 V y masa del Pro Micro, su RX va a RXI; TXO del Pro Micro va con 470 ohmios al pin 11 (BUSY) del puerto de impresora del CPC; el pin 1 (STROBE) va con 470 ohmios al pin 2 del Pro Micro; las masas son comunes"),
        tr("Cartes vues de dessus, prise USB du Pro Micro vers le bas. Fie-toi aux noms imprimés : l'ordre des broches du module change d'un modèle à l'autre.",
           "Boards seen from above, the Pro Micro's USB socket at the bottom. Trust the printed names: the module's pin order changes from one model to another.",
           "Placas vistas desde arriba, con el USB del Pro Micro hacia abajo. Fíate de los nombres impresos: el orden de los pines del módulo cambia de un modelo a otro."))


def schema_chaine():
    return schema(dessin("chaine"),
        tr("Le trajet du son : deux oscillateurs à tables d'ondes s'additionnent, passent dans la saturation, le filtre, puis les 16 niveaux de volume de la voie B de la puce ; la sous-basse est sur la voie A, le bruit sur la voie C ; les enveloppes, le LFO, les molettes et la force de frappe font bouger les ondes, le filtre et le volume",
           "The path of the sound: two wavetable oscillators are added, then go through the drive, the filter and the 16 volume levels of the chip's channel B; the sub is on channel A, the noise on channel C; the envelopes, the LFO, the wheels and the key velocity move the waves, the filter and the volume",
           "El camino del sonido: dos osciladores de tablas de ondas se suman y pasan por la saturación, el filtro y los 16 niveles de volumen del canal B del chip; el subgrave va por el canal A, el ruido por el canal C; las envolventes, el LFO, las ruedas y la fuerza al tocar mueven las ondas, el filtro y el volumen"),
        tr("Le trajet jaune est calculé par le Z80, point par point.", "The yellow path is computed by the Z80, point by point.", "El camino amarillo lo calcula el Z80, punto por punto."))


def schema_niveaux():
    """Une onde, et ce qu'en fait un volume à seize positions (celles de l'AY, qui ne sont pas régulières)."""
    dac = [0, .0100, .0145, .0211, .0307, .0455, .0645, .1074, .1266, .2050, .2922, .3728, .4925, .6353, .8056, 1]        # Ayumi, Peter Sovietov, licence MIT
    larg, haut, x0, n = 760, 250, 60, 142                     # deux périodes d'un la grave (220 Hz) : 142 points
    def brute(i):
        a = 2 * math.pi * 2 * i / n
        return math.sin(a) + .55 * math.sin(2 * a + .4) + .5 * math.sin(3 * a + .9) + .3 * math.sin(5 * a + 2)
    bas, haute = (f(brute(i / 8) for i in range(8 * n)) for f in (min, max))
    onde = lambda i: (brute(i) - bas) / (haute - bas)         # noqa: E731  (de 0 à 1 : les volumes extrêmes)
    y = lambda v: 16 + (haut - 40) * (1 - v)                  # noqa: E731
    pas = (larg - x0 - 12) / n
    grille = "".join('<path d="M%d %.1fH%d" class="gr"/>' % (x0, y(v), larg - 12) for v in dac)
    lisse = "M" + "L".join("%.1f %.1f" % (x0 + pas * i / 2, y(onde(i / 2))) for i in range(2 * n + 1))
    marches, avant = "", None
    for i in range(n):
        v = min(dac, key=lambda d: abs(d - onde(i + .5)))
        marches += ("M%.1f %.1f" % (x0, y(v)) if avant is None else "V%.1f" % y(v) if v != avant else "") + "H%.1f" % (x0 + pas * (i + 1))
        avant = v
    s = ('<svg viewBox="0 0 %d %d">\n%s\n<path d="%s" class="lisse"/>\n<path d="%s" class="marches"/>\n<text x="%d" y="%d" text-anchor="end" class="d s">15</text>'
         '<text x="%d" y="%d" text-anchor="end" class="d s">0</text>\n</svg>') % (larg, haut, grille, lisse, marches, x0 - 8, y(1) + 5, x0 - 8, y(0) + 5)
    return schema(s,
        tr("Une onde lisse, et la même en escalier, avec les seize volumes de la puce", "A smooth wave, and the same one as a staircase, with the chip's sixteen volumes",
           "Una onda lisa y la misma en escalera, con los dieciséis volúmenes del chip"),
        tr("En bleu, l'onde voulue. En jaune, le volume envoyé à la puce toutes les 64 µs, de 0 à 15.", "In blue, the wave we want. In yellow, the volume sent to the chip every 64 µs, from 0 to 15.",
           "En azul, la onda deseada. En amarillo, el volumen enviado al chip cada 64 µs, de 0 a 15."))


# --- les sons ----------------------------------------------------------------------------------------
def banques():
    """[(banque, [(nom, programme, molette, notes liées)])], lus dans docs/sounds*.md : la page écrite par le programme."""
    r = []
    for l in lire("docs", source("sounds")).split("\n"):
        if l.startswith("## "):
            r.append((l.split(". ", 1)[1], []))
        elif re.match(r"\| \d+ \|", l):
            c = [x.strip() for x in l.strip("|").split("|")]
            r[-1][1].append((c[1], int(c[2]), c[3], c[4] if len(c) > 4 else ""))
    assert [len(s) for _, s in r] == [16] * 7
    return r


def lecteur(p):
    """Le lecteur : une banque à la fois, l'onde et le piano.  Sans JavaScript, des listes de liens vers les MP3."""
    c, i = "", {"fr": 0, "en": 1, "es": 2}[L]
    prog, mol, lie = tr("Programme", "Program", "Programa"), tr("molette", "wheel", "rueda"), tr("notes liées", "tied notes", "notas ligadas")
    for b, (nom, sons) in enumerate(banques()):
        c += '<div class="banque" id="bank-%d" data-nom="%s">\n<h3>%d. %s</h3>\n<ol class="juke-liste">\n' % (b + 1, E(nom), b + 1, nom)
        for n, (son, programme, molette, liees) in enumerate(sons):
            quoi = "%s %d" % (prog, programme) + ("" if molette == "-" else typo(" · %s : %s" % (mol, molette) if L == "fr" else " · %s: %s" % (mol, molette)))
            quoi += liees and typo(" · %s : %s" % (lie, liees) if L == "fr" else " · %s: %s" % (lie, liees))
            c += ('<li><a class="son" href="%sassets/audio/%03d.mp3" data-quoi="%s" data-air="%s"><b>%d</b> %s</a></li>\n'
                  % (p, programme, E(quoi), E(typo(gen_audio.AIRS[programme - 1].titre[i])), n + 1, son))
        c += "</ol>\n</div>\n"
    return ('<div class="crt juke" id="juke" data-tout="%s" data-stop="%s" data-banques="%s"><div class="juke-ecran">\n<div class="juke-corps">\n<div class="juke-gauche">\n%s</div>\n'
            '<div class="juke-droite">\n<p class="juke-info" id="juke-info" role="status">%s</p>\n<p class="juke-cadre" aria-hidden="true">%s</p>\n'
            '<canvas id="juke-onde" width="180" height="64" aria-hidden="true"></canvas>\n</div>\n</div>\n<div class="juke-piano" id="juke-piano" aria-hidden="true"></div>\n</div></div>\n'
            % (E(tr("Tout écouter", "Play them all", "Escuchar todo")), E(tr("Arrêter", "Stop", "Parar")), E(tr("Banques", "Banks", "Bancos")), c,
               tr("Choisis un son.", "Pick a sound.", "Elige un sonido."), tr("L'onde", "The wave", "La onda")))


# --- les projets voisins ----------------------------------------------------------------------------------
def projets():
    """[(nom, image, adresse, dépôt, rôle en trois mots, une phrase, texte de l'image)]"""
    ailleurs = {"en": "", "fr": "fr/", "es": "es/"}[L]
    return [
        ("SEQ-16", "seq16-" + L, "https://seq16.slr-ai.com/" + ailleurs, "https://github.com/ChristopheCruz/CPC-SEQ-16",
         tr("le séquenceur chiptune", "the chiptune sequencer", "el secuenciador chiptune"),
         tr("Un séquenceur chiptune à quatre voix : compose tes morceaux sur le CPC, avec des instruments et des batteries prêts à l'emploi.",
            "A 4-voice chiptune sequencer: compose your own songs on the CPC, with ready-made instruments and drums.",
            "Un secuenciador chiptune de cuatro voces: compón tus canciones en el CPC, con instrumentos y baterías listos para usar."),
         tr("L'écran de SEQ-16 : un motif de seize pas, sur quatre voix", "The SEQ-16 screen: a sixteen-step pattern, on four voices", "La pantalla de SEQ-16: un patrón de dieciséis pasos, en cuatro voces")),
        ("CPC-MIDI", "cpc-midi", "https://cpc-midi.slr-ai.com/" + ailleurs, "https://github.com/ChristopheCruz/CPC-MIDI",
         tr("l'interface MIDI", "the MIDI interface", "la interfaz MIDI"),
         tr("Joue de la puce sonore du CPC au clavier MIDI, avec 24 sons chiptune. CPC-Wave reprend son câblage, avec le fil STROBE en plus.",
            "Play the CPC's sound chip from a MIDI keyboard, with 24 chiptune sounds. CPC-Wave uses the same wiring, plus the STROBE wire.",
            "Toca el chip de sonido del CPC con un teclado MIDI y 24 sonidos chiptune. CPC-Wave usa el mismo cableado, más el cable STROBE."),
         tr("L'image de CPC-MIDI : un soleil en forme de prise MIDI, au-dessus d'un clavier de piano", "The CPC-MIDI picture: a sun shaped like a MIDI socket, above a piano keyboard",
            "La imagen de CPC-MIDI: un sol con forma de conector MIDI, sobre un teclado de piano")),
        ("CPC DISK", "cpc-disk-" + L, "https://cpc-disk.slr-ai.com/" + ailleurs, "https://github.com/ChristopheCruz/CPC-DISK",
         tr("l'éditeur de disquettes", "the disk editor", "el editor de discos"),
         tr("Un éditeur de disquettes pour PC : il ouvre et modifie les images .dsk, et prépare la clé USB d'un Gotek.",
            "A disk editor for your PC: it opens and edits .dsk images, and prepares the USB stick of a Gotek.",
            "Un editor de discos para el PC: abre y modifica las imágenes .dsk, y prepara la memoria USB de un Gotek."),
         tr("La fenêtre de CPC DISK, moitié en couleur, moitié en vert : les fichiers d'une disquette et leur contenu", "The CPC DISK window, half in color, half in green: the files of a disk and their contents",
            "La ventana de CPC DISK, mitad en color, mitad en verde: los archivos de un disco y su contenido")),
    ]


def cartes_projets(p):
    """Une carte par projet : toute la carte mène au site, avec un lien vers le code dessous."""
    c = ""
    for nom, image, url, depot, _, phrase, alt in projets():
        f = "assets/img/voisins/%s.png" % image
        c += ('<li class="card"><img src="%s%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async">\n<h3><a href="%s">%s</a></h3>\n<p>%s</p>\n'
              '<p class="liens"><span class="aller" aria-hidden="true">%s</span> %s</p></li>\n'
              % ((p, f) + taille(f) + (E(alt), url, nom, phrase, tr("Voir le site", "Visit the site", "Ver la web"), lien(depot, tr("Le code", "The code", "El código")))))
    return '<ul class="grid projets">\n' + c + "</ul>\n"


# --- l'accueil ------------------------------------------------------------------------------------------
def accueil(p):
    """-> (titre, description, menu, contenu)."""
    guide, reglages = p + PAGES[L][1], p + PAGES[L][2]
    menu = [("#sounds", tr("Écouter", "Listen", "Escuchar")), ("#screens", tr("Écrans", "Screens", "Pantallas")), ("#how", tr("Principe", "How it works", "Cómo funciona")),
            ("#start", tr("Commencer", "Get started", "Empezar")), ("#wiring", tr("Câblage", "Wiring", "Cableado")), ("#download", tr("Télécharger", "Download", "Descargar")),
            (guide, tr("Mode d'emploi", "User guide", "Guía de uso")), ("#projects", tr("Autres projets", "More projects", "Otros proyectos"))]
    titre = tr("CPC-Wave · un synthé à tables d'ondes pour Amstrad CPC 6128", "CPC-Wave · a wavetable synthesizer for the Amstrad CPC 6128",
               "CPC-Wave · un sintetizador de tablas de ondas para el Amstrad CPC 6128")
    desc = tr("Un synthé à tables d'ondes pour Amstrad CPC 6128, joué au clavier MIDI : 112 sons à écouter, un éditeur à l'écran, des accords de trois notes. Disquettes, firmware et mode d'emploi libres.",
              "A wavetable synthesizer for the Amstrad CPC 6128, played from a MIDI keyboard: 112 sounds to hear, an on-screen editor, three-note chords. Free disk images, firmware and user guide.",
              "Un sintetizador de tablas de ondas para el Amstrad CPC 6128, tocado con un teclado MIDI: 112 sonidos para escuchar, un editor en pantalla, acordes de tres notas. Discos, firmware y guía de uso libres.")
    c = """<section class="hero" aria-labelledby="top-title">
<div class="wrap hero-grid">
<div>
<p class="tag">%s</p>
<h1 id="top-title">CPC-Wave</h1>
<p class="lead">%s</p>
<p>%s</p>
<div class="actions">
<a class="btn" href="#sounds">%s<small>%s</small></a>
<a class="btn ghost" href="#download">%s<small>%s</small></a>
</div>
<p class="ready" aria-label='%s'>Ready<br>RUN"WAVE<br><span class="cursor" aria-hidden="true"></span></p>
</div>
%s</div>
</section>

""" % (tr("POUR AMSTRAD CPC 6128", "FOR THE AMSTRAD CPC 6128", "PARA AMSTRAD CPC 6128"),
       tr("Un synthé à tables d'ondes, calculé en direct par un ordinateur de 1985.", "A wavetable synthesizer, computed live by a 1985 home computer.",
          "Un sintetizador de tablas de ondas, calculado en directo por un ordenador de 1985."),
       tr("Deux oscillateurs, un filtre résonant, deux enveloppes et un LFO. Il se joue au clavier MIDI, ou avec les touches du CPC. 112 sons sont prêts, et un éditeur à l'écran permet de faire les tiens.",
          "Two oscillators, a resonant filter, two envelopes and an LFO. Play it from a MIDI keyboard, or from the CPC's own keys. 112 sounds are ready, and an on-screen editor lets you make your own.",
          "Dos osciladores, un filtro resonante, dos envolventes y un LFO. Se toca con un teclado MIDI o con las teclas del CPC. Hay 112 sonidos listos, y un editor en pantalla te permite crear los tuyos."),
       tr("Écouter", "Listen", "Escuchar"), tr("les 112 sons", "the 112 sounds", "los 112 sonidos"), tr("Télécharger", "Download", "Descargar"),
       tr("disquette et firmware", "disk and firmware", "disco y firmware"),
       E(tr('Tape RUN"WAVE puis RETURN', 'Type RUN"WAVE then RETURN', 'Escribe RUN"WAVE y pulsa RETURN')).replace("&quot;", '"'),
       ecran(p, "chargement", tr("L'image de chargement de CPC-Wave : une mer d'ondes sous un soleil couchant", "The CPC-Wave loading picture: a sea of waves under a setting sun",
                                 "La imagen de carga de CPC-Wave: un mar de ondas bajo una puesta de sol"), tot=True))

    # écouter
    c += section("sounds", tr("Écoute les 112 sons", "Listen to the 112 sounds", "Escucha los 112 sonidos"),
        "<p>%s</p>\n" % tr("Choisis une banque, puis un son. Le vrai programme du synthé joue, dans un CPC simulé.",
                           "Pick a bank, then a sound. It is the real synth program playing, in a simulated CPC.",
                           "Elige un banco y luego un sonido. Toca el programa real del sintetizador, en un CPC simulado.") +
        lecteur(p) +
        '<p class="note">%s</p>\n' % tr("Un vrai CPC peut sonner un peu autrement. Airs du domaine public, ou écrits pour cette page. %s.",
                                        "A real CPC may sound slightly different. Tunes in the public domain, or written for this page. %s.",
                                        "Un CPC real puede sonar algo distinto. Melodías de dominio público, o escritas para esta página. %s.")
        % lien(FICHIER + "docs/" + source("sounds"), tr("La liste des sons en tableau", "The sound list as a table", "La lista de sonidos en tabla")))

    # les écrans
    c += section("screens", tr("Ce qu'il sait faire", "What it can do", "Lo que sabe hacer"),
        '<div class="gallery">\n' +
        ecran(p, "jeu", tr("Le synthé en plein jeu : la liste des sons à gauche ; les deux ondes, le filtre, l'enveloppe et la sortie à droite ; un piano en bas",
                           "The synth while playing: the list of sounds on the left; both waves, the filter, the envelope and the output on the right; a piano at the bottom",
                           "El sintetizador en pleno juego: la lista de sonidos a la izquierda; las dos ondas, el filtro, la envolvente y la salida a la derecha; un piano abajo"),
              tr("Des sons riches, une note à la fois", "Rich sounds, one note at a time", "Sonidos ricos, una nota a la vez"),
              tr("Les ondes, le filtre et la sortie bougent à l'écran avec la note que tu joues.", "The waves, the filter and the output move on screen with the note you play.",
                 "Las ondas, el filtro y la salida se mueven en la pantalla con la nota que tocas.")) +
        ecran(p, "accords", tr("Un son à accords : trois voix, trois touches du piano allumées", "A chord sound: three voices, three lit piano keys",
                               "Un sonido de acordes: tres voces, tres teclas del piano encendidas"),
              tr("Des accords de trois notes", "Three-note chords", "Acordes de tres notas"),
              tr("Avec les carrés de la puce, un motif et un vibrato. Sans tables d'ondes ni filtre.", "With the chip's square waves, a pattern and a vibrato. No wavetables or filter here.",
                 "Con las ondas cuadradas del chip, un patrón y un vibrato. Sin tablas de ondas ni filtro.")) +
        ecran(p, "ondes", tr("La page des ondes : les deux oscillateurs, leurs courbes et leurs réglages", "The waves page: both oscillators, their curves and their settings",
                             "La página de las ondas: los dos osciladores, sus curvas y sus ajustes"),
              tr("Des ondes qui se transforment", "Waves that change shape", "Ondas que se transforman"),
              tr("Chaque oscillateur glisse d'une image à l'autre de sa table, pendant la note.", "Each oscillator slides from one picture of its table to the next, during the note.",
                 "Cada oscilador se desliza de una imagen de su tabla a otra, durante la nota.")) +
        ecran(p, "reglages", tr("La page du filtre : sa courbe et ses réglages", "The filter page: its curve and its settings", "La página del filtro: su curva y sus ajustes"),
              tr("Tous les réglages à l'écran", "Every setting on screen", "Todos los ajustes en la pantalla"),
              tr("<kbd class=\"fn\">f2</kbd> à <kbd class=\"fn\">f6</kbd> les ouvrent. Chaque changement s'entend et se voit pendant que tu joues. %s.",
                 "<kbd class=\"fn\">f2</kbd> to <kbd class=\"fn\">f6</kbd> open them. You hear and see every change while you play. %s.",
                 "<kbd class=\"fn\">f2</kbd> a <kbd class=\"fn\">f6</kbd> los abren. Cada cambio se oye y se ve mientras tocas. %s.") % lien(reglages, tr("La liste complète", "The full list", "La lista completa"))) +
        ecran(p, "lfo", tr("La page du LFO : la seconde enveloppe et la forme du mouvement", "The LFO page: the second envelope and the shape of the movement",
                           "La página del LFO: la segunda envolvente y la forma del movimiento"),
              tr("Du mouvement", "Movement", "Movimiento"),
              tr("Une seconde enveloppe et un LFO font bouger les ondes, le filtre ou la hauteur.", "A second envelope and an LFO move the waves, the filter or the pitch.",
                 "Una segunda envolvente y un LFO mueven las ondas, el filtro o el tono.")) +
        ecran(p, "enregistrer", tr("La page qui enregistre un son", "The page that saves a sound", "La página que guarda un sonido"),
              tr("Tes sons sur la disquette", "Your sounds on the disk", "Tus sonidos en el disco"),
              tr("Seize places, dans une banque à toi.", "Sixteen slots, in a bank of your own.", "Dieciséis lugares, en un banco tuyo.")) + "</div>\n" +
        cartes("<h3>%s</h3><p>%s</p>" % (tr("Il suit ton clavier", "It follows your keyboard", "Sigue a tu teclado"),
                   tr("Force de frappe, molettes de hauteur et de modulation, pédale, programmes 1 à 128.", "Velocity, pitch and modulation wheels, pedal, programs 1 to 128.",
                      "Fuerza al tocar, ruedas de tono y de modulación, pedal, programas 1 a 128.")),
               "<h3>%s</h3><p>%s</p>" % (tr("Il répond vite", "It answers quickly", "Responde rápido"),
                   tr("%s entre la touche et le son, %s pour les accords (valeurs médianes, en simulation).", "%s from key to sound, %s for chords (median values, in simulation).",
                      "%s de la tecla al sonido, %s para los acordes (valores medianos, en simulación).") % (entre(RETARD_RICHE), entre(RETARD_ACCORDS))),
               "<h3>%s</h3><p>%s</p>" % (tr("Il marche sans montage", "No wiring needed", "Funciona sin montaje"),
                   tr("Les touches du CPC jouent les notes, sur deux octaves à la fois.", "The CPC's keys play the notes, two octaves at a time.", "Las teclas del CPC tocan las notas, dos octavas a la vez.")),
               "<h3>%s</h3><p>%s</p>" % (tr("Trois langues", "Three languages", "Tres idiomas"),
                   tr("Une disquette en français, une en anglais, une en espagnol.", "One disk in English, one in French, one in Spanish.", "Un disco en español, uno en francés, uno en inglés."))))

    # le principe
    c += section("how", tr("Comment un CPC peut faire ça", "How a CPC can do this", "Cómo puede un CPC hacer esto"),
        "<p>%s</p>\n" % tr("La puce du CPC, un AY-3-8912, ne sait jouer que des carrés et du bruit. Mais chacune de ses trois voies a un volume, de 0 à 15. En le changeant <strong>%s fois par seconde</strong>, on dessine l'onde qu'on veut.",
                           "The CPC's chip, an AY-3-8912, can only play square waves and noise. But each of its three channels has a volume, from 0 to 15. Change it <strong>%s times per second</strong>, and you can draw any wave you like.",
                           "El chip del CPC, un AY-3-8912, solo sabe tocar ondas cuadradas y ruido. Pero cada uno de sus tres canales tiene un volumen, de 0 a 15. Cambiándolo <strong>%s veces por segundo</strong>, se dibuja la onda que se quiera.")
        % nombre(POINTS) + schema_niveaux() +
        "<p>%s</p>\n" % tr("L'astuce est connue pour rejouer des sons enregistrés. Ici, rien n'est enregistré : pendant qu'une onde joue, le Z80 à 4 MHz calcule la suivante, filtre compris.",
                           "The trick is well known for playing back recorded sounds. Here, nothing is recorded: while one wave plays, the 4 MHz Z80 computes the next one, filter included.",
                           "El truco es conocido para reproducir sonidos grabados. Aquí no hay nada grabado: mientras suena una onda, el Z80 a 4 MHz calcula la siguiente, filtro incluido.") +
        schema_chaine() +
        "<h3>%s</h3>\n<p>%s</p>\n" % (
            tr("C'est le CPC qui demande les notes", "The CPC asks for the notes", "Es el CPC quien pide las notas"),
            tr("Avec un point à envoyer toutes les 64 µs, il ne peut pas écouter une ligne MIDI en même temps. Un petit Arduino Pro Micro garde donc les notes, et les donne quand le CPC envoie une impulsion sur le fil STROBE de sa prise imprimante.",
               "With a point to send every 64 µs, it cannot listen to a MIDI line at the same time. So a small Arduino Pro Micro keeps the notes, and hands them over when the CPC sends a pulse on the STROBE wire of its printer port.",
               "Con un punto que enviar cada 64 µs, no puede escuchar una línea MIDI al mismo tiempo. Por eso un pequeño Arduino Pro Micro guarda las notas y las entrega cuando el CPC envía un impulso por el cable STROBE de su puerto de impresora.")) +
        "<p>%s</p>\n" % tr("Pour aller plus loin : %s et %s.", "To go further (in French): %s and %s.", "Para ir más lejos (en francés): %s y %s.")
        % (lien(FICHIER + "docs/moteur.md", tr("le moteur sonore", "the sound engine", "el motor de sonido")),
           lien(FICHIER + "docs/liaison.md", tr("la liaison avec le Pro Micro", "the link with the Pro Micro", "la conexión con el Pro Micro"))))

    # commencer
    c += section("start", tr("Commencer", "Get started", "Empezar"),
        "<h3>%s</h3>\n" % tr("Sans rien brancher", "With nothing to wire", "Sin conectar nada") +
        etapes(tr("Copie %s sur ton Gotek ou sur une vraie disquette. Il faut un <strong>CPC 6128</strong>.", "Copy %s to your Gotek or to a real disk. You need a <strong>CPC 6128</strong>.",
                  "Copia %s en tu Gotek o en un disco real. Hace falta un <strong>CPC 6128</strong>.") % lien(R.lien(R.disquette(L)), R.disquette(L)),
               tr("Tape <code>RUN\"WAVE</code>. Le synthé arrive après une vingtaine de secondes.", "Type <code>RUN\"WAVE</code>. The synth appears after about twenty seconds.",
                  "Escribe <code>RUN\"WAVE</code>. El sintetizador aparece al cabo de unos veinte segundos."),
               tr("Joue avec la rangée du bas du clavier : les notes blanches, à partir d'un do. <kbd>↑</kbd> <kbd>↓</kbd> choisissent un son, <kbd>←</kbd> <kbd>→</kbd> une banque.",
                  "Play on the bottom row of the keyboard: the white notes, starting from a C. <kbd>↑</kbd> <kbd>↓</kbd> choose a sound, <kbd>←</kbd> <kbd>→</kbd> a bank.",
                  "Toca con la fila inferior del teclado: las notas blancas, a partir de un do. <kbd>↑</kbd> <kbd>↓</kbd> eligen un sonido, <kbd>←</kbd> <kbd>→</kbd> un banco.")) +
        "<h3>%s</h3>\n" % tr("Avec un clavier MIDI", "With a MIDI keyboard", "Con un teclado MIDI") +
        etapes(tr("Fais %s : un module MIDI, un Pro Micro et quelques fils sur la prise imprimante.", "Build %s: a MIDI module, a Pro Micro and a few wires on the printer port.",
                  "Haz %s: un módulo MIDI, un Pro Micro y unos cables en el puerto de impresora.") % lien("#wiring", tr("le câblage", "the wiring", "el cableado")),
               tr("Mets la version %s du firmware dans le Pro Micro : décompresse %s, ouvre <code>promicro.ino</code> dans l'IDE Arduino, carte « Arduino Leonardo », et téléverse.",
                  "Put version %s of the firmware in the Pro Micro: unzip %s, open <code>promicro.ino</code> in the Arduino IDE, “Arduino Leonardo” board, and upload.",
                  "Pon la versión %s del firmware en el Pro Micro: descomprime %s, abre <code>promicro.ino</code> en el IDE de Arduino, placa «Arduino Leonardo», y súbelo.") % (R.FIRMWARE, lien(R.lien(R.ZIP), R.ZIP)),
               tr("Alimente le Pro Micro, puis tape <code>RUN\"WAVE</code>. <code>MIDI:OUI</code> s'affiche en haut de l'écran.", "Power the Pro Micro, then type <code>RUN\"WAVE</code>. <code>MIDI:ON</code> appears at the top of the screen.",
                  "Alimenta el Pro Micro y escribe <code>RUN\"WAVE</code>. <code>MIDI:SI</code> aparece arriba en la pantalla.")) +
        '<div class="callout"><p>%s</p></div>\n' % tr(
            "<strong>Sur un Gotek avec le firmware HxC, donne toujours un nouveau nom à une nouvelle disquette.</strong> Sinon, le chargement peut échouer : %s.",
            "<strong>On a Gotek with the HxC firmware, always give a new disk image a new name.</strong> Otherwise loading may fail: %s.",
            "<strong>En un Gotek con el firmware HxC, da siempre un nombre nuevo a cada disco nuevo.</strong> Si no, la carga puede fallar: %s.")
        % lien(guide + "#gotek", tr("voici pourquoi", "here is why", "este es el motivo")) +
        '<div class="actions"><a class="btn" href="%s">%s<small>%s</small></a></div>\n' % (
            guide, tr("Mode d'emploi", "User guide", "Guía de uso"), tr("jeu, réglages, enregistrement, pannes", "playing, settings, saving, fixes", "tocar, ajustes, guardar, averías")))

    # le câblage
    c += section("wiring", tr("Le câblage", "The wiring", "El cableado"),
        "<p>%s</p>\n" % tr("C'est le montage de %s, <strong>plus le fil STROBE</strong>, qui est indispensable ici. Le CPC n'est ni ouvert, ni modifié.",
                           "It is the %s build, <strong>plus the STROBE wire</strong>, which is required here. The CPC is neither opened nor modified.",
                           "Es el montaje de %s, <strong>más el cable STROBE</strong>, que aquí es imprescindible. El CPC ni se abre ni se modifica.") % lien(MIDI[L], "CPC-MIDI") +
        schema_cablage() +
        table((tr("De", "From", "De"), tr("Vers", "To", "A"), tr("Rôle", "Role", "Función")), [
            (tr("Pro Micro <strong>VCC</strong>", "Pro Micro <strong>VCC</strong>", "Pro Micro <strong>VCC</strong>"), "module <strong>VCC</strong>" if L != "es" else "módulo <strong>VCC</strong>", "5\u00a0V"),
            ("Pro Micro <strong>GND</strong>", tr("module <strong>GND</strong>", "module <strong>GND</strong>", "módulo <strong>GND</strong>"), tr("masse", "ground", "masa")),
            (tr("module <strong>RX</strong>", "module <strong>RX</strong>", "módulo <strong>RX</strong>"), "Pro Micro <strong>RXI</strong> (0)", tr("les notes du clavier", "the notes from the keyboard", "las notas del teclado")),
            ("Pro Micro <strong>GND</strong>", tr("CPC, une broche de <strong>19 à 26</strong>", "CPC, any pin from <strong>19 to 26</strong>", "CPC, un pin del <strong>19 al 26</strong>"), tr("masse", "ground", "masa")),
            ("Pro Micro <strong>TXO</strong> (1)", tr("CPC <strong>11</strong> (BUSY), par 470 Ω", "CPC <strong>11</strong> (BUSY), through 470 Ω", "CPC <strong>11</strong> (BUSY), con 470 Ω"),
             tr("les notes, quand le CPC les demande", "the notes, when the CPC asks for them", "las notas, cuando el CPC las pide")),
            (tr("CPC <strong>1</strong> (STROBE), par 470 Ω", "CPC <strong>1</strong> (STROBE), through 470 Ω", "CPC <strong>1</strong> (STROBE), con 470 Ω"), "Pro Micro <strong>2</strong>",
             tr("<strong>la demande du CPC</strong>", "<strong>the CPC's request</strong>", "<strong>la petición del CPC</strong>"))]) +
        "<p>%s</p>\n" % tr("Il faut un module MIDI <strong>6N138</strong>, un <strong>Pro Micro 5 V / 16 MHz</strong>, deux résistances de 470 Ω et une fiche pour la prise imprimante. %s montre le montage pas à pas.",
                           "You need a <strong>6N138</strong> MIDI module, a <strong>5 V / 16 MHz Pro Micro</strong>, two 470 Ω resistors and a connector for the printer port. %s shows the build step by step.",
                           "Hacen falta un módulo MIDI <strong>6N138</strong>, un <strong>Pro Micro de 5 V / 16 MHz</strong>, dos resistencias de 470 Ω y un conector para el puerto de impresora. %s muestra el montaje paso a paso.")
        % lien(MIDI[L], tr("Le tutoriel de CPC-MIDI", "The CPC-MIDI tutorial", "El tutorial de CPC-MIDI")))

    # télécharger
    autres = tuple(lien(R.lien(R.disquette(x)), tr(*nom)) for x, nom in (
        ("en", ("anglais", "English", "inglés")), ("fr", ("français", "French", "francés")), ("es", ("espagnol", "Spanish", "español"))) if x != L)
    c += section("download", tr("Télécharger", "Download", "Descargar"),
        table((tr("Fichier", "File", "Archivo"), tr("À quoi il sert", "What it is for", "Para qué sirve")),
              [("<strong>%s</strong>" % lien(R.lien(R.disquette(L)), R.disquette(L)),
                tr("La disquette du synthé en français, pour un Gotek, une vraie disquette ou un émulateur. Elle existe aussi en %s et en %s.",
                   "The synth disk in English, for a Gotek, a real disk or an emulator. It also comes in %s and %s.",
                   "El disco del sintetizador en español, para un Gotek, un disco real o un emulador. También existe en %s y en %s.") % autres),
               ("<strong>%s</strong>" % lien(R.lien(R.ZIP), R.ZIP),
                tr("Le firmware %s du Pro Micro, à ouvrir dans l'IDE Arduino. Il marche aussi avec MIDITEST, le programme de CPC-MIDI.",
                   "The Pro Micro firmware %s, to open in the Arduino IDE. It also works with MIDITEST, the CPC-MIDI program.",
                   "El firmware %s del Pro Micro, para abrirlo en el IDE de Arduino. También funciona con MIDITEST, el programa de CPC-MIDI.") % R.FIRMWARE),
               ("<strong>%s</strong>" % lien(R.lien(R.HEX), R.HEX), tr("Le même, déjà compilé, pour arduino-cli.", "The same, already compiled, for arduino-cli.", "El mismo, ya compilado, para arduino-cli."))],
              "fichiers") +
        "<p>%s</p>\n" % tr("C'est la version %s : son numéro s'affiche en haut à droite de l'image de chargement. %s.",
                           "This is version %s: its number shows at the top right of the loading picture. %s.",
                           "Es la versión %s: su número aparece arriba a la derecha de la imagen de carga. %s.") % (R.VERSION, lien(R.PAGE, tr("Ce qui a changé", "What has changed", "Lo que ha cambiado"))))

    # où en est-on
    def verdict(texte, genre="oui"):
        return '<span class="verdict %s">%s</span>' % (genre, texte)
    c += section("status", tr("Où en est le projet", "Where the project stands", "Cómo va el proyecto"),
        '<p class="vu">%s</p>\n' % tr("<strong>Il marche sur un vrai CPC 6128</strong> : les 112 sons, l'enregistrement, les accords et le nouvel écran, depuis le 30 décembre 2026.",
                                      "<strong>It works on a real CPC 6128</strong>, with the 112 sounds, saving, chords and the new screen, since 30 December 2026.",
                                      "<strong>Funciona en un CPC 6128 real</strong>, con los 112 sonidos, el guardado, los acordes y la nueva pantalla, desde el 30 de diciembre de 2026.") +
        '<div class="callout"><p>%s</p></div>\n' % tr(
            "<strong>Des sons grésillent encore.</strong> La V5 a retiré une partie de ce bruit, la suite est en préparation.",
            "<strong>Some sounds still crackle.</strong> V5 removed part of this noise, and the next step is being prepared.",
            "<strong>Algunos sonidos todavía chisporrotean.</strong> La V5 quitó una parte de ese ruido, y el siguiente paso está en preparación.") +
        table((tr("Date", "Date", "Fecha"), tr("Essai sur le vrai CPC", "Test on the real CPC", "Prueba en el CPC real"), tr("Résultat", "Result", "Resultado")), [
            ("<strong>%s</strong>" % tr("24 déc. 2026", "24 Dec. 2026", "24 dic. 2026"), tr("Le moteur, avec six démos calculées d'avance", "The engine, with six demos computed beforehand", "El motor, con seis demos calculadas de antemano"),
             verdict(tr("Même son", "Same sound", "Mismo sonido")) + " " + tr("que la simulation", "as the simulation", "que la simulación")),
            ("<strong>%s</strong>" % tr("29 déc. 2026", "29 Dec. 2026", "29 dic. 2026"), tr("Le synthé joué au clavier MIDI, seize sons", "The synth played from a MIDI keyboard, sixteen sounds", "El sintetizador tocado con un teclado MIDI, dieciséis sonidos"),
             verdict(tr("Ça marche", "It works", "Funciona"))),
            ("<strong>%s</strong>" % tr("30 déc. 2026", "30 Dec. 2026", "30 dic. 2026"), tr("Les 112 sons, l'éditeur, les accords", "The 112 sounds, the editor, the chords", "Los 112 sonidos, el editor, los acordes"),
             verdict(tr("Ça marche", "It works", "Funciona")) + " " + tr("mais des sons grésillent", "but some sounds crackle", "pero algunos sonidos chisporrotean")),
            ("<strong>%s</strong>" % tr("30 déc. 2026", "30 Dec. 2026", "30 dic. 2026"), tr("Les mêmes sons, avec moins de grésillement (V5)", "The same sounds, with less crackle (V5)", "Los mismos sonidos, con menos chisporroteo (V5)"),
             verdict(tr("C'est mieux", "Better", "Mejor")) + " " + tr("mais des sons grésillent encore", "but some sounds still crackle", "pero algunos sonidos todavía chisporrotean")),
            ("<strong>%s</strong>" % tr("30 déc. 2026", "30 Dec. 2026", "30 dic. 2026"), tr("Le nouvel écran (V6)", "The new screen (V6)", "La nueva pantalla (V6)"), verdict(tr("Ça marche", "It works", "Funciona")))]))

    # les projets voisins
    c += section("projects", tr("Les autres projets CPC", "More CPC projects", "Otros proyectos CPC"),
        "<p>%s</p>\n" % tr("CPC-Wave fait partie d'une petite famille de projets libres pour le CPC.", "CPC-Wave belongs to a small family of free projects for the CPC.",
                           "CPC-Wave forma parte de una pequeña familia de proyectos libres para el CPC.") + cartes_projets(p))

    # développeurs
    c += section("dev", tr("Pour les développeurs", "For developers", "Para desarrolladores"),
        "<p>%s</p>\n" % tr("Le synthé est écrit en assembleur Z80 (%s). Des programmes Python fabriquent les tables d'ondes et rangent le moteur en tranches de 64 µs, pour que chaque point parte à l'heure. Le code est commenté en français.",
                           "The synth is written in Z80 assembly (%s). Python programs build the wavetables and lay out the engine in slices of 64 µs, so that every point leaves on time. The code is commented in French.",
                           "El sintetizador está escrito en ensamblador Z80 (%s). Programas en Python fabrican las tablas de ondas y organizan el motor en porciones de 64 µs, para que cada punto salga a tiempo. El código está comentado en francés.")
        % lien("https://github.com/EdouardBERGE/rasm", "rasm") +
        "<pre>RASM=/path/to/rasm ./build.sh\n\npython tools/test_moteur.py\npython tools/test_ensemble.py</pre>\n" +
        "<p>%s</p>\n" % tr("Les tests comparent le Z80 simulé à un modèle écrit à part, point par point. Les disquettes tournent aussi dans Caprice32, avec les ROM d'origine. Tout est expliqué dans %s.",
                           "The tests compare the simulated Z80 with a separate model, point by point. The disks also run in Caprice32, with the original ROMs. Everything is explained in %s.",
                           "Las pruebas comparan el Z80 simulado con un modelo escrito aparte, punto por punto. Los discos funcionan también en Caprice32, con las ROM originales. Todo está explicado en %s.")
        % lien(FICHIER + {"en": "README.md", "fr": "README.fr.md", "es": "README.es.md"}[L] + "#dev", tr("le README", "the README", "el README")) +
        '<div class="thanks">\n<div><h3>%s</h3>\n%s</div>\n<div><h3>%s</h3>\n%s</div>\n</div>\n' % (
            tr("Documents", "Documents", "Documentos"), liste(
                lien(guide, tr("Mode d'emploi", "User guide", "Guía de uso")), lien(reglages, tr("Les réglages d'un son", "The settings of a sound", "Los ajustes de un sonido")),
                lien(FICHIER + "docs/moteur.md", tr("Le moteur sonore", "The sound engine (in French)", "El motor de sonido (en francés)")),
                lien(FICHIER + "docs/liaison.md", tr("La liaison avec le Pro Micro", "The link with the Pro Micro (in French)", "La conexión con el Pro Micro (en francés)")),
                lien(FICHIER + "docs/essai.md", tr("Les essais sur le vrai CPC", "The tests on the real CPC (in French)", "Las pruebas en el CPC real (en francés)"))),
            tr("Outils et sources", "Tools and sources", "Herramientas y fuentes"), liste(
                lien("https://github.com/EdouardBERGE/rasm", "rasm") + tr(", l'assembleur Z80", ", the Z80 assembler", ", el ensamblador Z80"),
                lien("https://github.com/ColinPitrat/caprice32", "Caprice32") + tr(", l'émulateur des essais", ", the emulator used for the tests", ", el emulador de las pruebas"),
                lien("https://www.cpcwiki.eu/index.php/PSG", "CPCWiki") + tr(", la puce sonore", ", the sound chip", ", el chip de sonido"),
                tr("Polices %s et %s, licence OFL", "%s and %s fonts, OFL license", "Tipografías %s y %s, licencia OFL")
                % (lien(p + "OFL-PressStart2P.txt", "Press Start 2P"), lien(p + "OFL-VT323.txt", "VT323")))))
    return titre, desc, menu, c


# --- les pages écrites en Markdown ------------------------------------------------------------------------
def ancre(titre):
    """L'ancre que GitHub donne à ce titre."""
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", titre).lower()
    return "".join("-" if c == " " else c for c in t if c.isalnum() or c in " -_")


def cible(url, p):
    """Un lien d'une page de docs/ : vers la page du site si elle existe, sinon vers GitHub."""
    if re.match("https?:", url):
        return url
    fichier, _, a = url.partition("#")
    a = a and "#" + a
    if not fichier:
        return a
    pages = {source("guide"): PAGES[L][1], source("settings"): PAGES[L][2], source("sounds"): PAGES[L][0] + "#sounds"}
    if fichier in pages:
        return p + pages[fichier] + a
    if fichier.startswith("img/"):
        return p + fichier
    return FICHIER + os.path.normpath(os.path.join("docs", fichier)).replace(os.sep, "/") + a


def enligne(s, p):
    """Le texte d'une ligne : code, images, liens, gras, italique."""
    garde = []

    def mettre(x):
        garde.append(x)
        return "\0%d\0" % (len(garde) - 1)
    s = re.sub(r"`([^`]+)`", lambda m: mettre("<code>%s</code>" % html.escape(m[1], quote=False)), s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: mettre('<a href="%s">' % cible(m[2], p)) + m[1] + mettre("</a>"), s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub("\0(\\d+)\0", lambda m: garde[int(m[1])], s)
    return typo(s)


def cellules(l):
    return [x.strip() for x in l.strip().strip("|").split("|")]


def document(nom, p):
    """docs/<nom>.md dans la langue en cours -> (titre, premier paragraphe, [(ancre, titre)], corps)."""
    lignes, out, sommaire = lire("docs", source(nom)).split("\n"), [], []
    titre, premier, i, id_main, vus = lignes[0][2:], None, 1, None, {}
    while i < len(lignes):
        l = lignes[i]
        i += 1
        if not l.strip() or re.match(r"(\*\*|\[)(English|Français|Español).* · ", l):      # (le choix de la langue est dans l'en-tête)
            continue
        m = re.fullmatch(r'<a id="([^"]+)"></a>', l)
        if m:
            id_main = m[1]
            continue
        m = re.match(r"(#+) (.+)", l)
        if m:
            a = ancre(m[2])
            vus[a] = vus.get(a, 0) + 1
            a += "-%d" % (vus[a] - 1) if vus[a] > 1 else ""              # (comme GitHub, pour un titre qui revient)
            n, t = len(m[1]), enligne(m[2], p)
            if n == 2:
                sommaire.append((a, t))
            out.append('<h%d id="%s">%s%s</h%d>\n' % (n, a, '<span id="%s"></span>' % id_main if id_main else "", t, n))
            id_main = None
        elif l.startswith("```"):
            j = lignes.index("```", i)
            out.append("<pre>%s</pre>\n" % html.escape("\n".join(lignes[i:j]), quote=False))
            i = j + 1
        elif l.startswith("|"):
            j = i
            while j < len(lignes) and lignes[j].startswith("|"):
                j += 1
            out.append(table([enligne(x, p) for x in cellules(l)], [[enligne(x, p) for x in cellules(y)] for y in lignes[i + 1:j]], "reglages" if len(cellules(l)) == 4 else ""))
            i = j
        elif re.match(r"- |\d+\. ", l):
            ordre, points = l[0] != "-", [l]
            while i < len(lignes) and re.match(r"- |\d+\. ", lignes[i]):
                points.append(lignes[i])
                i += 1
            points = [enligne(re.sub(r"^(- |\d+\. )", "", x), p) for x in points]
            out.append(etapes(*points) if ordre else liste(*points))
        elif l.startswith("!["):
            m = re.fullmatch(r"!\[([^\]]*)\]\((img/(\w+)-\w\w\.png)\)", l)
            out.append(ecran(p, m[3], typo(m[1])))
        elif premier is None:
            premier = enligne(l, p)
        else:
            out.append('<p%s>%s</p>\n' % (' class="note"' if re.fullmatch(r"\*.+\*", l) else "", enligne(l, p)))
    return enligne(titre, p), premier, sommaire, "".join(out)


def page_md(nom, p, etiquette, desc):
    titre, premier, sommaire, corps = document(nom, p)
    maison = p + PAGES[L][0]
    menu = [(maison + "#sounds", tr("Écouter", "Listen", "Escuchar")), (maison + "#wiring", tr("Câblage", "Wiring", "Cableado")), (maison + "#download", tr("Télécharger", "Download", "Descargar")),
            (p + PAGES[L][1], tr("Mode d'emploi", "User guide", "Guía de uso")), (p + PAGES[L][2], tr("Réglages", "Settings", "Ajustes")),
            (maison + "#projects", tr("Autres projets", "More projects", "Otros proyectos"))]
    toc = '<nav aria-label="%s"><ul class="toc">%s</ul></nav>\n' % (E(tr("Sommaire", "Contents", "Índice")), "".join("<li>%s</li>" % lien("#" + a, t) for a, t in sommaire))
    c = ('<section class="hero court" aria-labelledby="top-title">\n<div class="wrap">\n<p class="tag">%s</p>\n<h1 id="top-title">%s</h1>\n<p class="lead">%s</p>\n%s</div>\n</section>\n\n'
         '<section class="doc" aria-label="%s">\n<div class="wrap">\n%s</div>\n</section>\n\n') % (etiquette, titre, premier, toc, E(titre), corps)
    return "CPC-Wave · " + titre, desc, menu, c


def mode_d_emploi(p):
    return page_md("guide", p, tr("CPC-WAVE, PAS À PAS", "CPC-WAVE, STEP BY STEP", "CPC-WAVE, PASO A PASO"),
                   tr("Le mode d'emploi de CPC-Wave : le matériel, la disquette sur un Gotek, le jeu au clavier MIDI ou au clavier du CPC, les accords, les réglages, l'enregistrement des sons et les pannes.",
                      "The CPC-Wave user guide: the hardware, the disk on a Gotek, playing from a MIDI keyboard or from the CPC's keys, chords, the settings, saving sounds and fixing problems.",
                      "La guía de uso de CPC-Wave: el material, el disco en un Gotek, tocar con un teclado MIDI o con las teclas del CPC, los acordes, los ajustes, guardar sonidos y resolver problemas."))


def les_reglages(p):
    return page_md("settings", p, tr("DE F2 À F6", "FROM F2 TO F6", "DE F2 A F6"),
                   tr("Tous les réglages de CPC-Wave, page par page : ondes, filtre, volume, LFO, et ceux des sons à accords.",
                      "Every CPC-Wave setting, page by page: waves, filter, volume, LFO, and those of the chord sounds.",
                      "Todos los ajustes de CPC-Wave, página por página: ondas, filtro, volumen, LFO, y los de los sonidos de acordes."))


# --- la page -----------------------------------------------------------------------------------------------------
def adresse(chemin):
    return BASE + re.sub(r"index\.html$", "", chemin)


def page(lang, k):
    """La page k (0 : accueil, 1 : mode d'emploi, 2 : réglages) dans une langue."""
    global L
    L = lang
    p = "../" if "/" in PAGES[lang][k] else ""
    titre, desc, menu, contenu = (accueil, mode_d_emploi, les_reglages)[k](p)
    alternates = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (x, adresse(PAGES[x][k])) for x in PAGES)
    langues = "".join('<li><span aria-current="true" title="%s">%s</span></li>' % (NOMS[x], x.upper()) if x == lang else
                      '<li><a href="%s" hreflang="%s" lang="%s" title="%s" aria-label="%s">%s</a></li>'
                      % (p + PAGES[x][k], x, x, NOMS[x], NOMS[x], x.upper()) for x in PAGES)
    og = tr("L'image de CPC-Wave : une mer d'ondes sous un soleil couchant", "The CPC-Wave picture: a sea of waves under a setting sun", "La imagen de CPC-Wave: un mar de ondas bajo una puesta de sol")
    scripts = '<script src="%sassets/audio/notes.js" defer></script>\n<script src="%sassets/sons.js" defer></script>\n' % (p, p) if k == 0 else ""

    def entree(a, t):
        return '<li><a href="%s"%s>%s</a></li>' % (a, ' aria-current="page"' if a == p + PAGES[lang][k] else "", t)
    tete = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#000080">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="CPC-Wave">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{base}assets/img/og-cpc-wave.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og}">
<meta property="og:locale" content="{locale}">
<meta name="twitter:card" content="summary_large_image">
{alternates}<link rel="alternate" hreflang="x-default" href="{defaut}">
<link rel="icon" type="image/png" sizes="32x32" href="{p}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{p}assets/img/apple-touch-icon.png">
<link rel="preload" href="{p}assets/fonts/PressStart2P-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/style.css">
<script>document.documentElement.className+=" js";</script>
<script src="{p}assets/site.js" defer></script>
{scripts}</head>
<body>
<a class="skip" href="#main">{skip}</a>
<header class="site-header">
<div class="wrap">
<a class="logo" href="{accueil}" aria-label="{logo}">CPC<span>-</span>Wave</a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">{menu_btn}</button>
<nav aria-label="{principale}" class="nav-wrap">
<ul class="nav" id="nav">{menu}</ul>
</nav>
<ul class="langs" aria-label="{langue}">{langues}</ul>
</div>
</header>
<main id="main" tabindex="-1">

""".format(lang=lang, titre=E(titre), desc=E(desc), url=adresse(PAGES[lang][k]), base=BASE, og=E(og), locale=LOCALES[lang],
           alternates=alternates, defaut=adresse(PAGES["en"][k]), p=p, scripts=scripts, skip=tr("Aller au contenu", "Skip to content", "Ir al contenido"),
           accueil=p + PAGES[lang][0], logo=E(tr("CPC-Wave, page d'accueil", "CPC-Wave, home page", "CPC-Wave, página de inicio")),
           menu_btn=tr("Menu", "Menu", "Menú"), principale=E(tr("Principale", "Main", "Principal")),
           menu="".join(entree(a, t) for a, t in menu), langue=E(tr("Langue", "Language", "Idioma")), langues=langues)
    pied = """</main>
<footer class="site-footer">
<div class="wrap">
<p>%s</p>
<p>%s</p>
<p>%s</p>
</div>
</footer>
</body>
</html>
""" % (tr('Fait avec <span class="heart" aria-label="amour">♥</span> pour le CPC · %s', 'Made with <span class="heart" aria-label="love">♥</span> for the CPC · %s',
          'Hecho con <span class="heart" aria-label="amor">♥</span> para el CPC · %s') % lien(GH, tr("CPC-Wave sur GitHub", "CPC-Wave on GitHub", "CPC-Wave en GitHub")),
       "<strong>%s</strong> " % tr("Les autres projets CPC :", "More CPC projects:", "Otros proyectos CPC:") + " · ".join("%s, %s" % (lien(url, nom), role) for nom, _, url, _, role, _, _ in projets()),
       tr("CPC-Wave est publié sous %s. L'idée vient des synthés à tables d'ondes comme Serum, un produit de Xfer Records ; ce projet n'a aucun lien avec eux et ne contient rien de leur logiciel. Amstrad, Schneider, CPC et Arduino sont des marques de leurs propriétaires respectifs.",
          "CPC-Wave is released under the %s. The idea comes from wavetable synths such as Serum, a product of Xfer Records; this project is not connected with them and contains nothing from their software. Amstrad, Schneider, CPC and Arduino are trademarks of their respective owners.",
          "CPC-Wave se publica bajo %s. La idea viene de los sintetizadores de tablas de ondas como Serum, un producto de Xfer Records; este proyecto no tiene relación con ellos ni contiene nada de su programa. Amstrad, Schneider, CPC y Arduino son marcas de sus respectivos propietarios.")
       % lien(FICHIER + "LICENSE", tr("licence MIT", "MIT license", "licencia MIT")))
    return tete + contenu + pied


def page404():
    """GitHub la sert pour toute adresse inconnue : liens absolus."""
    global L
    L = "en"
    autres = "<p>More CPC projects: %s.</p>\n" % " · ".join(lien(url, nom) for nom, _, url, *_ in projets())
    lignes = "".join('<p lang="%s">%s <a href="%s" hreflang="%s">%s</a>.</p>\n' % (x, a, adresse(PAGES[x][0]), x, b) for x, a, b in (
        ("en", "This page doesn’t exist.", "Back to the home page"), ("fr", "Cette page n’existe pas.", "Retour à l’accueil"),
        ("es", "Esta página no existe.", "Volver a la página de inicio")))
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CPC-Wave · page not found</title>
<meta name="robots" content="noindex">
<style>
body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:#000080;color:#ececff;font:1.1rem/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;padding:16px;box-sizing:border-box}
main{max-width:34rem}
h1{font:700 2rem/1.2 ui-monospace,Consolas,monospace;color:#ffff00;margin:0 0 1rem}
p{margin:.4rem 0}
code{color:#ffff00;font-family:ui-monospace,Consolas,monospace}
a{color:#00ffff}
a:focus-visible{outline:3px solid #ffff00;outline-offset:3px}
hr{border:0;border-top:2px solid #3a3ad0;margin:1.4rem 0 1rem}
</style>
</head>
<body>
<main>
<h1>CPC-Wave · 404</h1>
<p><code>WAVE.BIN not found</code></p>
""" + lignes + "<hr>\n" + autres + "</main>\n</body>\n</html>\n"


def pages():
    """{chemin dans docs/ : contenu}."""
    out = {PAGES[lang][k]: page(lang, k) for lang in PAGES for k in range(3)}
    out["404.html"] = page404()
    return out


# --- les images -----------------------------------------------------------------------------------------------------
def captures():
    """Les écrans du synthé, dans les trois langues, par le vrai programme (tools/vues.py)."""
    if not os.path.exists(os.path.join(ROOT, "build", "loader.sym")):
        raise SystemExit("gen_site : lancer d'abord ./build.sh (les captures sont prises sur les disquettes)")
    for l in PAGES:
        subprocess.run([sys.executable, os.path.join(HERE, "vues.py"), os.path.join(DOCS, "img")], env=dict(os.environ, LANGUE=l), check=True)


def images():
    """L'image de partage et les icônes (Pillow), puis le câblage en PNG pour les README (Chrome : variable CHROME, ou celui du système)."""
    global L
    from PIL import Image
    dossier = os.path.join(DOCS, "assets", "img")
    os.makedirs(dossier, exist_ok=True)
    # l'image de partage : celle du chargement, au milieu
    im = Image.open(os.path.join(DOCS, "img", "chargement-en.png")).convert("RGB")
    im = im.resize((im.width * 3, im.height * 3), Image.NEAREST).resize((1008, 630), Image.BOX)
    og = Image.new("RGB", (1200, 630))
    og.paste(im, (96, 0))
    og.quantize(64, dither=Image.Dither.NONE).save(os.path.join(dossier, "og-cpc-wave.png"), optimize=True)
    # l'icône : une onde en escalier
    ic = Image.new("RGB", (16, 16), (0, 0, 128))
    for x in range(1, 15):
        y = 8 - 5 * math.sin((x - 1) / 13 * 2 * math.pi)
        ic.putpixel((x, round(y)), (255, 255, 0))
        ic.putpixel((x, min(14, round(y) + 1)), (255, 255, 0))
    for x in range(1, 15):
        ic.putpixel((x, 15), (0, 255, 255))
    ic.resize((32, 32), Image.NEAREST).save(os.path.join(dossier, "favicon.png"), optimize=True)
    ic.resize((176, 176), Image.NEAREST).save(os.path.join(dossier, "apple-touch-icon.png"), optimize=True)
    print("OK : docs/assets/img/ (image de partage, icônes)")
    chrome = os.environ.get("CHROME") or next(filter(None, map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"))), None)
    if not chrome:
        raise SystemExit("gen_site : Chrome introuvable (variable CHROME) ; docs/img/cablage-*.png n'ont pas été refaites")
    for L in PAGES:
        sortie = os.path.join(DOCS, "img", "cablage-%s.png" % L)
        with tempfile.TemporaryDirectory() as d:
            shutil.copytree(os.path.join(DOCS, "assets", "fonts"), os.path.join(d, "fonts"))
            shutil.copy(os.path.join(DOCS, "assets", "style.css"), d)
            with open(os.path.join(d, "schema.html"), "w", encoding="utf-8") as fh:
                fh.write('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="style.css"><body style="margin:0;background:#00004e">'
                         '<div class="fig" style="border:0;padding:20px 24px">%s</div>' % svg(dessin("cablage"), ""))
            subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=6000", "--window-size=1200,790",
                            "--screenshot=" + sortie, "file://" + os.path.join(d, "schema.html")], check=True, capture_output=True)
        Image.open(sortie).convert("RGB").quantize(256, dither=Image.Dither.NONE).save(sortie, optimize=True)
        print("OK :", os.path.relpath(sortie, ROOT))


def voisins(dossier):
    """Les images des projets voisins, à la taille des cartes, prises dans leurs dépôts (clonés dans ce dossier)."""
    from PIL import Image
    seq16, midi = (os.path.join(dossier, d, "docs", "assets", "img") for d in ("CPC-SEQ-16", "CPC-MIDI"))
    sortie = os.path.join(DOCS, "assets", "img", "voisins")
    os.makedirs(sortie, exist_ok=True)

    def carte(im, nom, couleurs):
        im.resize((672, 432), Image.LANCZOS).quantize(couleurs, dither=Image.Dither.NONE).save(os.path.join(sortie, nom + ".png"), optimize=True)
    carte(Image.open(os.path.join(midi, "cpc-midi.png")).convert("RGB").crop((18, 0, 1262, 800)), "cpc-midi", 48)
    for l in PAGES:
        carte(Image.open(os.path.join(seq16, l, "pattern-playing.png")).convert("RGB"), "seq16-" + l, 4)
        im = Image.open(os.path.join(dossier, "CPC-DISK", "docs", "screenshot-monitors%s.png" % {"en": "-en", "fr": "", "es": "-es"}[l])).convert("RGB")
        haut = round(im.width * 432 / 672)                           # la fenêtre, avec son cadre prolongé en haut et en bas
        e = Image.new("RGB", (im.width, haut))
        y = (haut - im.height) // 2
        e.paste(im.crop((0, 0, im.width, 1)).resize((im.width, y)), (0, 0))
        e.paste(im.crop((0, im.height - 1, im.width, im.height)).resize((im.width, haut - y - im.height)), (0, y + im.height))
        e.paste(im, (0, y))
        carte(e, "cpc-disk-" + l, 128)
    print("OK : docs/assets/img/voisins/")


if __name__ == "__main__":
    if "--voisins" in sys.argv:
        voisins(sys.argv[sys.argv.index("--voisins") + 1])
    if "--captures" in sys.argv:
        captures()
    if "--captures" in sys.argv or "--images" in sys.argv:
        images()
    for chemin, texte in pages().items():
        os.makedirs(os.path.dirname(os.path.join(DOCS, chemin)), exist_ok=True)
        with open(os.path.join(DOCS, chemin), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(texte)
        print("OK : docs/" + chemin)
