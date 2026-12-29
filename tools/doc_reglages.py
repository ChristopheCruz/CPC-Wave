"""doc_reglages.py : la page qui explique les réglages de l'éditeur (docs/settings*.md, écrites par gen_docs.py).

Les noms, les valeurs et les limites viennent de tools/reglages.py et de
tools/textes.py : ce sont ceux de l'écran.  Seules les explications sont ici.
"""
import banques as B
import reglages as R
import sons as S
import textes as X
from textes import t

EXPLIQUE = dict(
    onde_a=("la famille d'images de l'oscillateur A (voir [les ondes](#ondes))", "the family of frames of oscillator A (see [the waves](#ondes))",
            "la familia de cuadros del oscilador A (ver [las ondas](#ondes))"),
    image_a=("l'image de départ, dans cette famille", "the starting frame, within that family", "el cuadro inicial, dentro de esa familia"),
    onde_b=("la famille de l'oscillateur B", "the family of oscillator B", "la familia del oscilador B"),
    image_b=("son image de départ", "its starting frame", "su cuadro inicial"),
    bsuit=("l'image de B bouge avec celle de A", "B's frame moves along with A's", "el cuadro de B se mueve con el de A"),
    boct=("+1 : B joue une octave plus haut", "+1: B plays one octave higher", "+1: B toca una octava más arriba"),
    derive=("le désaccord entre A et B, en battements par seconde", "the detune between A and B, in beats per second", "la desafinación entre A y B, en batidos por segundo"),
    phase=("le décalage de B ; 32 : un demi-tour. Avec les ondes « scie » et « scie- », c'est la largeur de l'impulsion",
           "the offset of B; 32 is half a turn. With the “saw” and “saw-” waves, it is the pulse width",
           "el desfase de B; 32 es media vuelta. Con las ondas «sierr» y «sier-», es el ancho del pulso"),
    phlfo=("de combien le LFO fait bouger ce décalage", "how much the LFO moves that offset", "cuánto mueve el LFO ese desfase"),
    forme=("la saturation, avant le filtre", "the drive, before the filter", "la saturación, antes del filtro"),
    plfo=("par le LFO", "by the LFO", "por el LFO"), penv=("par la deuxième enveloppe", "by the second envelope", "por la segunda envolvente"),
    pmol=("par la molette de modulation", "by the modulation wheel", "por la rueda de modulación"),
    psuivi=("par la hauteur de la note", "by the pitch of the note", "por la altura de la nota"),
    type=("grave : ce qui est sous la coupure passe ; bande : seulement ce qui l'entoure", "low: what lies below the cutoff goes through; band: only what surrounds it",
          "grave: pasa lo que está por debajo del corte; banda: solo lo que lo rodea"),
    coupe=("la fréquence de coupure ; 54 : le filtre est ouvert", "the cutoff frequency; 54: the filter is open", "la frecuencia de corte; 54: el filtro está abierto"),
    q=("la résonance : la bosse à l'endroit de la coupure", "the resonance: the bump at the cutoff", "la resonancia: el pico en el punto de corte"),
    cenv=("ce que la deuxième enveloppe ajoute à la coupure", "what the second envelope adds to the cutoff", "lo que la segunda envolvente suma al corte"),
    clfo=("ce que le LFO lui ajoute", "what the LFO adds to it", "lo que le suma el LFO"),
    cmol=("ce que la molette de modulation lui ajoute", "what the modulation wheel adds to it", "lo que le suma la rueda de modulación"),
    cvel=("ce qu'une frappe forte lui ajoute", "what a hard key press adds to it", "lo que le suma una pulsación fuerte"),
    csuivi=("de combien la coupure suit la hauteur de la note ; 27 : complètement", "how much the cutoff follows the pitch of the note; 27: fully",
            "cuánto sigue el corte la altura de la nota; 27: por completo"),
    att=("le temps pour atteindre le volume maximal", "the time to reach full volume", "el tiempo para llegar al volumen máximo"),
    dec=("le temps pour redescendre jusqu'à la tenue", "the time to fall to the sustain level", "el tiempo para bajar hasta el sostén"),
    sus=("le volume tant que la touche est enfoncée, en dB ; « non » : le son s'éteint tout seul", "the volume while the key is held, in dB; “off”: the sound dies away by itself",
         "el volumen mientras la tecla está pulsada, en dB; «no»: el sonido se apaga solo"),
    rel=("le temps pour s'éteindre, une fois la touche relâchée", "the time to fade once the key is released", "el tiempo para apagarse al soltar la tecla"),
    att2=("la montée de la deuxième enveloppe", "the rise of the second envelope", "la subida de la segunda envolvente"),
    dec2=("sa descente", "its fall", "su bajada"), sus2=("son niveau de tenue", "its sustain level", "su nivel de sostén"),
    rel2=("sa fin, une fois la touche relâchée", "its end, once the key is released", "su final, al soltar la tecla"),
    lfov=("la vitesse du LFO, en tours par seconde", "the speed of the LFO, in cycles per second", "la velocidad del LFO, en ciclos por segundo"),
    lfof=("sa forme ; les trois dernières : il descend, il saute entre deux valeurs, il saute au hasard",
          "its shape; the last three: it falls, it jumps between two values, it jumps at random",
          "su forma; las tres últimas: baja, salta entre dos valores, salta al azar"),
    lforet=("« oui » : il repart du début à chaque note", "“on”: it starts again on every note", "«sí»: empieza de nuevo en cada nota"),
    fondu=("le temps qu'il met à prendre toute sa force, au début de chaque note", "the time it takes to reach full strength at the start of each note",
           "el tiempo que tarda en alcanzar toda su fuerza al principio de cada nota"),
    vib=("la profondeur du vibrato ; 63 : un demi-ton", "the depth of the vibrato; 63: one semitone", "la profundidad del vibrato; 63: un semitono"),
    vibmol=("le vibrato que la molette de modulation ajoute", "the vibrato added by the modulation wheel", "el vibrato que añade la rueda de modulación"),
    trem=("la profondeur du trémolo, par pas de 1,5 dB", "the depth of the tremolo, in steps of 1.5 dB", "la profundidad del trémolo, en pasos de 1,5 dB"),
    transp=("la hauteur, en demi-tons", "the pitch, in semitones", "la altura, en semitonos"),
    gliss=("le temps par demi-ton pour glisser d'une note liée à l'autre ; « - » : pas de glissé", "the time per semitone to glide from one tied note to the next; “-”: no glide",
           "el tiempo por semitono para deslizarse de una nota ligada a otra; «-»: sin deslizamiento"),
    legato=("« oui » : les enveloppes ne repartent pas entre deux notes liées", "“on”: the envelopes do not restart between two tied notes",
            "«sí»: las envolventes no se reinician entre dos notas ligadas"),
    vol=("la baisse de volume, en dB", "the volume reduction, in dB", "la reducción de volumen, en dB"),
    vamp=("ce qu'une frappe douce enlève au volume", "how much a soft key press lowers the volume", "cuánto baja el volumen una pulsación suave"),
    gain=("la force du signal envoyé à la puce ; trop forte, elle coupe les crêtes", "the strength of the signal sent to the chip; too strong, and the peaks are clipped",
          "la fuerza de la señal enviada al chip; si es excesiva, recorta los picos"),
    sub=("le volume de la sous-basse, un carré sur une autre voie de la puce", "the volume of the sub, a square wave on another channel of the chip",
         "el volumen del subgrave, una onda cuadrada en otro canal del chip"),
    suboct=("-1 : elle joue une octave plus bas", "-1: it plays one octave lower", "-1: toca una octava más abajo"),
    bruit=("le volume du bruit, sur la dernière voie de la puce", "the volume of the noise, on the last channel of the chip", "el volumen del ruido, en el último canal del chip"),
    brp=("le bruit va du plus fin (0) au plus grave (31)", "the noise goes from the finest (0) to the deepest (31)", "el ruido va del más fino (0) al más grave (31)"),
    brd=("sa durée après l'attaque ; « - » : autant que la note", "its length after the attack; “-”: as long as the note", "su duración tras el ataque; «-»: tanto como la nota"),
    motif=("quatre hauteurs jouées en boucle (voir [les motifs](#motifs))", "four pitches played in a loop (see [the patterns](#motifs))",
           "cuatro alturas tocadas en bucle (ver [los motivos](#motifs))"),
    motifv=("combien de fois le motif passe par seconde", "how many times the pattern plays per second", "cuántas veces por segundo pasa el motivo"),
    saut=("la note part à tant de demi-tons de sa hauteur, puis la rejoint", "the note starts this many semitones away from its pitch, then joins it",
          "la nota empieza a tantos semitonos de su altura y luego la alcanza"),
    sautv=("le temps qu'elle met à la rejoindre", "the time it takes to get there", "el tiempo que tarda en alcanzarla"),
    desac=("l'écart entre les trois voix, en seizièmes de demi-ton", "the spread between the three voices, in sixteenths of a semitone",
           "la separación entre las tres voces, en dieciseisavos de semitono"),
    souffle=("du bruit à l'attaque : avec la note, ou seul à sa place", "noise on the attack: with the note, or alone in its place", "ruido en el ataque: con la nota, o solo en su lugar"),
    nom=("RETURN pour l'écrire, RETURN pour finir", "RETURN to write it, RETURN again when done", "RETURN para escribirlo, RETURN para terminar"),
    place=("la place dans la banque 8, de 1 à 16", "the slot in bank 8, from 1 to 16", "el lugar en el banco 8, de 1 a 16"),
    contenu=("ce qui s'y trouve déjà, et qui sera remplacé", "what is already there, and will be replaced", "lo que ya hay ahí, y que será reemplazado"),
    enregistrer=("RETURN : le son s'écrit sur la disquette", "RETURN: the sound is written to the disk", "RETURN: el sonido se escribe en el disco"),
    retablir=("RETURN : le son redevient comme avant", "RETURN: the sound goes back to what it was", "RETURN: el sonido vuelve a ser como antes"))

CHAPEAU = dict(
    onde_a=("Deux oscillateurs lisent chacun une image de l'onde. Une famille est une suite d'images : la parcourir change le timbre.",
            "Two oscillators each read one frame of a wave. A family is a series of frames: moving through it changes the tone.",
            "Dos osciladores leen cada uno un cuadro de una onda. Una familia es una serie de cuadros: recorrerla cambia el timbre."),
    plfo=("Ce qui déplace l'image lue, pendant la note. Deux unités font une image. Les trois premiers réglages, sans leur signe, ne peuvent pas dépasser 63 ensemble.",
          "What moves the frame being read, during the note. Two units make one frame. The first three settings, ignoring their signs, cannot exceed 63 together.",
          "Lo que mueve el cuadro leído, durante la nota. Dos unidades son un cuadro. Los tres primeros ajustes, sin su signo, no pueden sumar más de 63."),
    type=("Un pas de coupure vaut un peu plus d'un demi-ton. Env. 2, LFO et Molette, sans leur signe, ne peuvent pas dépasser 63 ensemble.",
          "One step of cutoff is a little more than a semitone. Env. 2, LFO and Wheel, ignoring their signs, cannot exceed 63 together.",
          "Un paso de corte es algo más de un semitono. Env. 2, LFO y Rueda, sin su signo, no pueden sumar más de 63."))

FAMILLES = [
    ("du plus rond au plus riche : sinus, triangle, scie, carré, impulsion", "from the roundest to the richest: sine, triangle, saw, square, pulse",
     "de la más redonda a la más rica: seno, triángulo, sierra, cuadrada, pulso"),
    ("modulation de fréquence, du plus pur au plus métallique", "frequency modulation, from the purest to the most metallic", "modulación de frecuencia, de la más pura a la más metálica"),
    ("des voyelles : a, é, i, o, ou", "vowels: ah, ay, ee, oh, oo", "vocales: a, e, i, o, u"),
    ("une scie de plus en plus douce, pour les notes aiguës", "a saw that gets softer and softer, for high notes", "una sierra cada vez más suave, para las notas agudas"),
    ("la même, à l'envers ; avec « scie » sur l'autre oscillateur, on obtient une impulsion", "the same, upside down; with “saw” on the other oscillator, it makes a pulse",
     "la misma, al revés; con «sierr» en el otro oscilador, forma un pulso"),
    ("quatre cycles : la base d'un accord majeur, avec « acc. » sur l'autre oscillateur", "four cycles: the root of a major chord, with “chord” on the other oscillator",
     "cuatro ciclos: la base de un acorde mayor, con «acor.» en el otro oscilador"),
    ("les deux autres notes de cet accord", "the two other notes of that chord", "las otras dos notas de ese acorde"),
    ("deux cycles : la base d'une quinte, avec « 3 cyc » sur l'autre oscillateur", "two cycles: the root of a fifth, with “3 cyc” on the other oscillator",
     "dos ciclos: la base de una quinta, con «3 cic» en el otro oscilador"),
    ("l'autre note de cette quinte", "the other note of that fifth", "la otra nota de esa quinta"),
    ("un orgue, avec de plus en plus de tirettes", "an organ, with more and more drawbars", "un órgano, con cada vez más registros"),
    ("une cloche, de plus en plus métallique", "a bell, more and more metallic", "una campana, cada vez más metálica")]

NOTES = [("do", "C"), ("do #", "C#"), ("ré", "D"), ("mi b", "Eb"), ("mi", "E"), ("fa", "F"), ("fa #", "F#"), ("sol", "G"), ("sol #", "G#"), ("la", "A"), ("si b", "Bb"), ("si", "B")]


def valeurs(n, bloc):
    """Les limites d'un réglage, telles que l'écran les écrit."""
    r, a = R.REGLAGES[n], t(" à ", " to ", " a ")
    if r["f"] in "MLOK":
        return ""
    if r["f"] == "F":
        return t("%d familles", "%d families", "%d familias") % len(R.FAMILLES)
    if r["f"] == "I":
        return t("selon la famille", "depends on the family", "según la familia")
    i = S.CHAMPS.index(r["champ"])
    ecrit = lambda v: R.ecrire(n, bloc[:i] + bytes([v & 255]) + bloc[i + 1:]).strip()     # noqa: E731
    if r["f"] == "E":
        return " · ".join(ecrit(v) for v in range(r["maxi"] + 1))
    if r["f"] == "P":
        return ecrit(0) + a + ecrit(255)
    if r["f"] == "B" and r["maxi"] == 63:
        return ecrit(0) + a + ecrit(62) + t(" ou ", " or ", " o ") + ecrit(63)
    bas, haut = ecrit(r["mini"]), ecrit(r["maxi"])
    if r["f"] == "T":
        bas, haut = haut, bas
    return bas + a + haut + (" Hz" if r["f"] == "H" else "") + (t(" ou ", " or ", " o ") + X.RIEN if r["f"] in "TH" and r["arg"] & R.SANS else "")


def pages(titres, noms, bloc):
    L = []
    for i, (titre, page) in enumerate(zip(titres, noms)):
        if page == R.SON:
            continue
        L += ["### f%d. %s" % (i + 1, titre), ""]
        if page[0] in CHAPEAU:
            L += [t(*CHAPEAU[page[0]]), ""]
        L += [t("| Réglage | Ce qu'il fait | Valeurs |", "| Setting | What it does | Values |", "| Ajuste | Lo que hace | Valores |"), "|---|---|---|"]
        L += ["| %s | %s | %s |" % (X.REGLAGES[n], t(*EXPLIQUE[n]), valeurs(n, bloc)) for n in page] + [""]
    return L


def motifs():
    L = ['<a id="motifs"></a>', "", t("### Les motifs", "### The patterns", "### Los motivos"), "",
         t("| Motif | En partant d'un do |", "| Pattern | Starting from C |", "| Motivo | Partiendo de do |"), "|---|---|"]
    for m, pas in zip(X.MOTIFS[1:], R.MOTIFS[1:]):
        nom = []
        for p in pas:
            nom.append(NOTES[p % 12][X.LANGUE == "en"] + ("" if 0 <= p < 12 else t(" aigu", " (high)", " agudo") if p == 12 else t(" très aigu", " (higher)", " muy agudo") if p > 12 else t(" grave", " (low)", " grave")))
        L.append("| %s | %s |" % (m, ", ".join(nom)))
    return L + [""]


def familles():
    L = ['<a id="ondes"></a>', "", t("### Les ondes", "### The waves", "### Las ondas"), "",
         t("Les deux premières familles vont ensemble, et les neuf autres aussi : si tu passes d'un groupe à l'autre, les deux oscillateurs changent.",
           "The first two families go together, and so do the other nine: moving from one group to the other changes both oscillators.",
           "Las dos primeras familias van juntas, y las otras nueve también: si pasas de un grupo al otro, cambian los dos osciladores."), "",
         t("| Famille | Images | Ce que c'est |", "| Family | Frames | What it is |", "| Familia | Cuadros | Qué es |"), "|---|---|---|"]
    L += ["| %s | %d | %s |" % (nom, z - a + 1, t(*quoi)) for nom, (_, a, z, _), quoi in zip(X.FAMILLES, R.FAMILLES, FAMILLES)]
    return L + [""]


def page(liens):
    assert set(EXPLIQUE) == set(R.REGLAGES), set(EXPLIQUE) ^ set(R.REGLAGES)
    riche, accords = S.bloc(B.tous()[0]), S.bloc(B.tous()[96])
    L = [t("# Les réglages de l'éditeur", "# The editor's settings", "# Los ajustes del editor"), "", liens, "",
         t("RETURN ouvre l'éditeur sur le son qui joue. f1 à f7 choisissent une page, ↑↓ un réglage, ←→ changent sa valeur. Les noms sont ceux de l'écran.",
           "RETURN opens the editor on the current sound. f1 to f7 select a page, ↑↓ a setting, ←→ change its value. The names are those on the screen.",
           "RETURN abre el editor con el sonido actual. f1 a f7 eligen una página, ↑↓ un ajuste, ←→ cambian su valor. Los nombres son los de la pantalla."), "",
         t("Le trajet du son : les deux oscillateurs s'ajoutent, puis passent par la saturation, le filtre et le volume. La deuxième enveloppe et le LFO ne s'entendent pas : ils font bouger le reste.",
           "The path of the sound: the two oscillators are added, then go through the drive, the filter and the volume. The second envelope and the LFO make no sound: they move everything else.",
           "El camino del sonido: los dos osciladores se suman y pasan por la saturación, el filtro y el volumen. La segunda envolvente y el LFO no suenan: mueven todo lo demás."), "",
         t("## Les sons riches (banques 1 à 6)", "## The rich sounds (banks 1 to 6)", "## Los sonidos ricos (bancos 1 a 6)"), ""]
    L += pages(X.PAGES_RICHE, R.PAGES_RICHE, riche) + familles()
    L += [t("## Les sons à accords (banque 7)", "## The chord sounds (bank 7)", "## Los sonidos de acordes (banco 7)"), "",
          t("Chaque note est un carré sur sa propre voie de la puce : ni tables d'ondes, ni filtre.", "Each note is a square wave on its own channel of the chip: no wavetables and no filter.",
            "Cada nota es una onda cuadrada en su propio canal del chip: sin tablas de ondas ni filtro."), ""]
    L += pages(X.PAGES_ACCORDS, R.PAGES_ACCORDS, accords) + motifs()
    L += [t("## La dernière page : %s", "## The last page: %s", "## La última página: %s") % X.PAGES_RICHE[-1], "",
          t("f7 pour un son riche, f5 pour un son à accords.", "f7 for a rich sound, f5 for a chord sound.", "f7 para un sonido rico, f5 para uno de acordes."), "",
          t("| Ligne | Ce qu'elle fait |", "| Line | What it does |", "| Línea | Lo que hace |"), "|---|---|"]
    titre = dict(nom=t("(le nom)", "(the name)", "(el nombre)"), place=X.REGLAGES["place"], contenu="→", enregistrer=X.ACTIONS[0], retablir=X.ACTIONS[1])
    L += ["| %s | %s |" % (titre[n], t(*EXPLIQUE[n])) for n in R.SON]
    return "\n".join(L + [""])
