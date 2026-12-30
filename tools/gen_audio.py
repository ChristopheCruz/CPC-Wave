"""gen_audio.py : les 112 sons à écouter sur le site, joués par le vrai moteur.

    RASM=... python tools/gen_audio.py              docs/assets/audio/001.mp3 à 112.mp3, et notes.js
    RASM=... python tools/gen_audio.py 1.3 7        seulement le son 3 de la banque 1 et toute la banque 7
    python tools/gen_audio.py --notes               seulement notes.js (l'heure des notes, pour le piano de la page)

**À relancer après chaque changement du moteur ou d'un son.**  Les pages, elles, se
refont avec tools/gen_site.py.  Rien n'est imité : src/moteur.asm est assemblé et
tourne dans le CPC simulé (tools/banc.py), un petit air par son.  Toutes les écritures
dans la puce, quelle que soit la voie, passent dans tools/ay_render.py.

Il faut RASM, ffmpeg, numpy et z80.  Six sons à la fois (PROCESSUS=n pour changer) :
trois à cinq minutes pour le tout.
"""
import json
import os
import re
import subprocess
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

SORTIE = os.path.join(ROOT, "docs", "assets", "audio")
DEBUT = 40                                    # ms de silence avant la première note
LIEE = 35                                     # ms : une note liée dure un peu après le départ de la suivante
GAIN = 1.0                                    # le même pour tous : ils sont déjà réglés au même volume
NOTES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


class Air:
    """Un air : titre (français, anglais, espagnol), tempo, notes.

    Une note s'écrit « C#4:1.5!90~ » : hauteur (C4 = do du milieu, 60), durée en temps,
    force si elle change, et ~ si elle est liée à la suivante.  « C4+E4+G4:1 » est un
    accord, « .:1 » un silence.  « C4:.25/2 » : la suivante part un quart de temps plus
    tard, mais celle-ci est tenue deux temps.
    tenue : la part de la durée où la touche est enfoncée ; fin : ce qu'on laisse
    sonner après (ms) ; mod, hauteur : les molettes, [(temps, 0 à 127)] et [(temps, -1 à 1)]."""

    def __init__(self, titre, tempo, notes, tenue=.92, fin=500, force=110, mod=(), hauteur=()):
        self.titre, self.notes, t, v, ms = titre, [], 0.0, force, 60_000 / tempo
        self.mod, self.hauteur = ([(DEBUT + a * ms, b) for a, b in m] for m in (mod, hauteur))
        for mot in notes.split():
            if mot == "|":
                continue
            m = re.fullmatch(r"([A-G][#b]?\d(?:\+[A-G][#b]?\d)*|\.):([\d.]+)(?:/([\d.]+))?(?:!(\d+))?(~?)", mot)
            assert m, mot
            duree, v = float(m[2]), int(m[4] or v)
            if m[1] != ".":
                a = DEBUT + t * ms
                z = a + (float(m[3]) * ms if m[3] else duree * ms + LIEE if m[5] else duree * ms * tenue)
                self.notes += [(round(a), round(z), hauteur_de(n), v) for n in m[1].split("+")]
            t += duree
        self.duree = round(max(DEBUT + t * ms, max(z for _, z, _, _ in self.notes)) + fin)


def hauteur_de(n):
    return 12 * (int(n[-1]) + 1) + NOTES[n[0]] + {"#": 1, "b": -1}.get(n[1], 0)


# --- les airs : du domaine public, ou écrits pour cette page ------------------------------------
def tenue_longue(n):
    return (("une note tenue", "one held note", "una nota mantenida"), ("deux notes tenues", "two held notes", "dos notas mantenidas"),
            ("trois notes tenues", "three held notes", "tres notas mantenidas"))[n - 1]


BRUITAGE = "un bruitage", "a sound effect", "un efecto de sonido"
ACIDE, FUNK, TRANCE = ("un riff acid", "an acid riff", "un riff acid"), ("une ligne funk", "a funk line", "una línea funk"), ("un arpège trance", "a trance arpeggio", "un arpegio trance")
ROCK, WOBBLE, ANNEES80 = ("un riff rock", "a rock riff", "un riff de rock"), ("une basse dubstep", "a dubstep bass", "un bajo dubstep"), ("un solo années 80", "an ’80s lead", "un solo de los 80")
BLUES, SUITE = ("une phrase de blues", "a blues lick", "una frase de blues"), ("une suite d'accords", "a chord progression", "una serie de acordes")

AIRS = [
    # --- 1. Essentiels
    Air(ACIDE, 132, "C2:.25!120 C2:.25!84 C3:.25!112~ Eb3:.25 C2:.25!120 Bb1:.25!84 C2:.25~ G2:.25!118 | C2:.25!120 C2:.25!84 Bb2:.25!112~ C3:.25 C2:.25!84 Eb2:.25!118~ F2:.25 Bb1:.25 | "
        "C2:.25!120 C2:.25!84 C3:.25!112~ Eb3:.25 C2:.25!120 Bb1:.25!84 C2:.25~ G2:.25!118 | F2:.25!120 F2:.25!84 F3:.25!112~ Eb3:.25 C3:.25!120~ Bb2:.25 G2:.25 Bb1:.25 | C2:1!120",
        tenue=.6, fin=300, mod=[(1, 0), (7.5, 120)]),
    Air(FUNK, 104, "C2:.5!118 C3:.25 .:.25 C3:.25!96 Bb2:.5!112 G2:.25 | Bb2:.5 C3:.5 .:.25 C2:.25!96 Eb2:.25 E2:.25 | C2:.5!118 C3:.25 .:.25 C3:.25!96 Bb2:.5!112 G2:.25 | "
        "F2:.5 F#2:.5 G2:.5 Bb2:.5 | C2:1.5!118", tenue=.82, fin=300),
    Air(WOBBLE, 140, "F1:4 Ab1:2 C2:1 Eb2:1 F1:3", tenue=.96, fin=300, mod=[(7, 0), (10, 110)]),
    Air(("une basse reggae", "a reggae bass", "un bajo reggae"), 92, "A1:.75 A1:.25 C2:.5 D2:.5 | E2:.75 D2:.25 C2:.5 G1:.5 | A1:.75 A1:.25 C2:.5 D2:.5 | A1:1.5", fin=350),
    Air(ANNEES80, 118, "E4:.5 A4:.5 C5:.5 E5:1 D5:.5 C5:.5 B4:.5 | C5:1 A4:.5 B4:.5 G4:.5 A4:2.5", tenue=.95, mod=[(7, 0), (8.2, 110)]),
    Air(("Rossini, Guillaume Tell", "Rossini, William Tell", "Rossini, Guillermo Tell"), 160, "G4:.25 G4:.25 G4:.5 G4:.25 G4:.25 G4:.5 | G4:.25 G4:.25 C5:.5 D5:.5 E5:.5 | "
        "G4:.25 G4:.25 G4:.5 G4:.25 G4:.25 C5:.5 | E5:.25 E5:.25 D5:.5 B4:.5 G4:.5 | G4:.25 G4:.25 G4:.5 G4:.25 G4:.25 G4:.5 | G4:.25 G4:.25 C5:.5 D5:.5 E5:.5 | "
        "C5:.25 E5:.25 G5:1.25 F5:.25 E5:.25 D5:.25 | C5:.5 E5:.5 C5:.5", tenue=.8, fin=350),
    Air(("Beethoven, Cinquième symphonie", "Beethoven, Fifth Symphony", "Beethoven, Quinta sinfonía"), 156, "G3:.5 G3:.5 G3:.5 Eb3:2.5 .:.5 | F3:.5 F3:.5 F3:.5 D3:3.5", tenue=.9),
    Air(("Bach, premier prélude du Clavier bien tempéré", "Bach, first prelude of The Well-Tempered Clavier", "Bach, primer preludio de El clave bien temperado"), 112,
        "C4:.25!118 E4:.25!96 G4:.25 C5:.25 E5:.25 G4:.25 C5:.25 E5:.25 | C4:.25!118 D4:.25!96 A4:.25 D5:.25 F5:.25 A4:.25 D5:.25 F5:.25 | "
        "B3:.25!118 D4:.25!96 G4:.25 D5:.25 F5:.25 G4:.25 D5:.25 F5:.25 | C4:.25!118 E4:.25!96 G4:.25 C5:.25 E5:.25 G4:.25 C5:.25 E5:.25 | C4:1!118", fin=700),
    Air(("Amazing Grace",) * 3, 126, "G3:1 | C4:2 E4:.5~ C4:.5 | E4:2 D4:1 | C4:2 A3:1 | G3:3", tenue=.97, mod=[(4, 0), (6, 90), (8, 0), (10.5, 0), (12.5, 127)]),
    Air(("Beethoven, Ode à la joie", "Beethoven, Ode to Joy", "Beethoven, Himno a la alegría"), 150, "E4:1 E4:1 F4:1 G4:1 | G4:1 F4:1 E4:1 D4:1 | C4:1 C4:1 D4:1 E4:1 | E4:1.5 D4:.5 D4:2",
        tenue=.97, fin=800),
    Air(("Pachelbel, Canon", "Pachelbel, Canon in D", "Pachelbel, Canon"), 88, "F#5:1 E5:1 D5:1 C#5:1 | B4:1 A4:1 B4:1 C#5:1", tenue=.99, fin=700),
    Air(tenue_longue(2), 60, "A3:3 F3:2.8", tenue=.98, fin=1300, mod=[(3.4, 0), (5.4, 110)]),
    Air(("Bach, Badinerie", "Bach, Badinerie", "Bach, Badinerie"), 112, "B4:.5 D5:.25 B4:.25 F#4:.5 B4:.25 F#4:.25 | D4:.5 F#4:.25 D4:.25 B3:1 | F#3:.25 B3:.25 D4:.25 B3:.25 C#4:.25 B3:.25 C#4:.25 B3:.25 | "
        "A#3:.25 C#4:.25 E4:.25 C#4:.25 D4:.5 B3:1", tenue=.88, fin=300),
    Air(("le carillon de Westminster", "the Westminster chimes", "el carillón de Westminster"), 126, "E5:1 C5:1 D5:1 G4:2 | G4:1 D5:1 E5:1 C5:2", fin=1300),
    Air(("un riff house", "a house riff", "un riff house"), 124, "C4:.75!118 C4:.5 C4:.75 | Eb4:.5!118 F4:.75 F4:.75 | C4:.75!118 C4:.5 C4:.75 | Bb3:.5!118 G3:.75 C4:1", tenue=.7, mod=[(3, 0), (8, 110)]),
    Air(("Grieg, Au matin", "Grieg, Morning Mood", "Grieg, La mañana"), 132, "B4:1 G#4:1 F#4:1 E4:1 F#4:1 G#4:1 | B4:1 G#4:1 F#4:1 E4:1 F#4:.5 G#4:.5 F#4:.5 G#4:.5 | B4:2.5", tenue=.96, fin=450),

    # --- 2. Basses
    Air(ACIDE, 138, "A1:.25!120 A2:.25!90~ G2:.25 A1:.25!84 C2:.25!118 A1:.25!84 E2:.25!118~ G2:.25 | A1:.25!120 A1:.25!84 A2:.25!112 C3:.25!118~ B2:.25 G2:.25 E2:.25!118~ D2:.25 | "
        "A1:.25!120 A2:.25!90~ G2:.25 A1:.25!84 C2:.25!118 A1:.25!84 E2:.25!118~ G2:.25 | F2:.25!120 F2:.25!84 F3:.25!112~ E3:.25 C3:.25~ B2:.25 G2:.25!118~ E2:.25 | A1:1!120",
        tenue=.6, fin=300, mod=[(1, 0), (7.5, 120)]),
    Air(("une basse drum and bass", "a drum and bass line", "un bajo drum and bass"), 172, "F1:3~ Ab1:1 G1:3~ Db2:1 | C2:2~ Eb2:2 F1:4", tenue=.98, fin=300, mod=[(8, 0), (14, 110)]),
    Air(WOBBLE, 140, "G1:1.5!118 G1:.5!96 Bb1:1 G1:1 | F1:1.5!118 F1:.5!96 Eb2:1 D2:1 | G1:3!118", tenue=.95, fin=300),
    Air(("une basse slappée", "a slap bass line", "un bajo en slap"), 106, "E2:.25!122 .:.25 E3:.25!112 .:.25 D2:.25!84 E2:.25!118 G2:.25!96 A2:.25 | .:.25 E2:.25!118 D3:.25!112 E3:.25 B2:.5!96 A2:.25 G2:.25 | "
        "E2:.25!122 .:.25 E3:.25!112 .:.25 D2:.25!84 E2:.25!118 G2:.25!96 A2:.25 | Bb2:.25!118 A2:.25 G2:.25 E2:.25 D2:.5 D#2:.5 | E2:1.5!122", tenue=.85, fin=300),
    Air(FUNK, 96, "D2:.75~ A2:.25~ C3:.5 D2:.5 | F2:.5~ G2:.5~ A2:.5 C2:.5 | D2:.75~ A2:.25~ D3:.5 C3:.5~ | A2:.5~ G2:.5~ F2:.5~ E2:.5~ | D2:1.5", tenue=.88, fin=350),
    Air(("une basse synthwave", "a synthwave bass", "un bajo synthwave"), 104, "A1:.5!118 A2:.5!84 A1:.5!104 A2:.5!84 A1:.5!118 A2:.5!84 A1:.5!104 A2:.5!84 | "
        "F1:.5!118 F2:.5!84 F1:.5!104 F2:.5!84 G1:.5!118 G2:.5!84 G1:.5!104 G2:.5!84 | A1:1.5!118", tenue=.8, fin=300),
    Air(ROCK, 138, "E2:.5!118 E2:.5!96 E2:.5 E2:.5 G2:.5!118 G2:.5!96 A2:.5 A2:.5 | C3:.5!118 C3:.5!96 B2:.5 A2:.5 G2:.5!118 F#2:.5!96 D2:.5 D#2:.5 | E2:1.5!120", tenue=.86, fin=300),
    Air(("une basse trap", "a trap bass", "un bajo trap"), 140, "C2:1.5!122 C2:.5!96 C2:.25 C2:.25 C2:.5 Eb2:1!112 | G1:1.5!118~ C2:1 Bb1:.5 G1:1 | C2:3!122", tenue=.9, fin=600),
    Air(("une basse disco", "a disco bass", "un bajo disco"), 122, "D2:.5!118 D3:.5!96 D2:.25!112 D2:.25!96 D3:.5 C2:.5!118 C3:.5!96 C2:.25!112 C2:.25!96 C3:.5 | "
        "Bb1:.5!118 Bb2:.5!96 Bb1:.25!112 Bb1:.25!96 Bb2:.5 C2:.5!118 C3:.5!96 A1:.5 C2:.5 | D2:1.5!118", tenue=.8, fin=300),
    Air(("une basse de jeu vidéo", "a video game bass", "un bajo de videojuego"), 150, "C2:.5 C3:.5 G2:.5 C3:.5 Eb2:.5 Eb3:.5 Bb2:.5 Eb3:.5 | F2:.5 F3:.5 C3:.5 F3:.5 G2:.5 G3:.5 D3:.5 B2:.5 | C2:1.5",
        tenue=.82, fin=250),
    Air(ROCK, 112, "E2:.5!120 G2:.25 A2:.75 E2:.5 | Bb2:.25!118 A2:.25 G2:.5 E2:.5 D2:.5 | E2:.5!120 G2:.25 A2:.75 B2:.25 D3:.25 | E2:2!120", tenue=.93, fin=300),
    Air(FUNK, 100, "F2:.5!118 .:.25 F2:.25!96 Ab2:.5 Bb2:.5 | F2:.25!96 C3:.5!118 Bb2:.25 Ab2:.5 Eb2:.5 | F2:.5!118 .:.25 F2:.25!96 Ab2:.5 C3:.5 | Bb2:.5!118 Ab2:.25 Eb2:.25 F2:1.5",
        tenue=.9, fin=300, mod=[(4, 0), (7.5, 127)]),
    Air(("une basse new wave", "a new wave bass", "un bajo new wave"), 122, "A1:1 E2:.5 A2:.5 G2:1 D2:1 | F2:1 C2:.5 F1:.5 G1:1 B1:1 | A1:2.5", tenue=.9, fin=300),
    Air(("une walking bass de jazz", "a jazz walking bass", "un walking bass de jazz"), 152, "F2:1 A2:1 C3:1 D3:1 | Eb3:1 D3:1 C3:1 A2:1 | Bb2:1 C3:1 D3:.67 F3:.33 E3:1 | F2:1.5", tenue=.9, fin=350),
    Air(("une basse électro", "an electro bass", "un bajo electro"), 122, "C2:.5!120 C2:.25!96 Eb2:.25 C2:.5 G1:.5 | Bb1:.5!118 Bb1:.25!96 C2:.25 F2:.5 Eb2:.5 | C2:.5!120 C2:.25!96 Eb2:.25 C2:.5 G2:.5 | "
        "F2:.5 Eb2:.25 Bb1:.25 C2:2!118", tenue=.88, fin=300),
    Air(tenue_longue(3), 66, "E1:2.5~ B1:1.5~ G1:2.2", tenue=.98, fin=600, mod=[(3, 0), (5.6, 120)]),

    # --- 3. Solos
    Air(("un solo rave", "a rave lead", "un solo rave"), 138, "A4:.25!118 E4:.25 A4:.25 C5:.25 B4:.25 G4:.25 E4:.25 G4:.25 | A4:.25!118 E4:.25 A4:.25 C5:.25 D5:.25 E5:.25 D5:.25 C5:.25 | "
        "F5:.5!118 E5:.25 C5:.25 D5:.5 B4:.5 | A4:2.5", tenue=.8, fin=400, mod=[(6.4, 0), (7.8, 120)]),
    Air(("un solo de rock", "a rock solo", "un solo de rock"), 96, "E4:.25 G4:.25 A4:.5 C5:.5 D5:1 | C5:.25 A4:.25 G4:.5 A4:.5 E4:.5 | G4:.25 A4:.25 C5:.5 E5:2.5", tenue=.95, fin=400,
        hauteur=[(1.45, 0), (1.5, -1), (1.75, 0), (5.45, 0), (5.5, -1), (5.9, 0)], mod=[(6.3, 0), (7.4, 110)]),
    Air(("un solo synchro", "a hard sync lead", "un solo con hard sync"), 128, "E4:.5!118 E4:.25 G4:.25 E4:.5 D4:.5 | E4:.5!118 E4:.25 G4:.25 B4:.5 A4:.5 | G4:.5 E4:.5 D4:.5 B3:.5 | E4:2.5", tenue=.9, fin=350,
        mod=[(5.5, 0), (8.3, 127)]),
    Air(ANNEES80, 124, "D5:.75 C5:.75 A4:.5 | F4:.5 G4:.5 A4:1 | C5:.75 Bb4:.75 G4:.5 | E4:.5 F4:.5 G4:1 | A4:2.5", tenue=.95, fin=400),
    Air(("Grieg, Dans l'antre du roi de la montagne", "Grieg, In the Hall of the Mountain King", "Grieg, En la gruta del rey de la montaña"), 190,
        "B4:.5 C#5:.5 D5:.5 E5:.5 F#5:.5 D5:.5 F#5:1 | F5:.5 C#5:.5 F5:1 E5:.5 C5:.5 E5:1 | B4:.5 C#5:.5 D5:.5 E5:.5 F#5:.5 D5:.5 F#5:.5 B5:.5 | A5:.5 F#5:.5 D5:.5 F#5:.5 A5:2", tenue=.85, fin=300),
    Air(("Mozart, Marche turque", "Mozart, Turkish March", "Mozart, Marcha turca"), 126, "B4:.25 A4:.25 G#4:.25 A4:.25 C5:.5 .:.5 | D5:.25 C5:.25 B4:.25 C5:.25 E5:.5 .:.5 | "
        "F5:.25 E5:.25 D#5:.25 E5:.25 B5:.25 A5:.25 G#5:.25 A5:.25 | B5:.25 A5:.25 G#5:.25 A5:.25 C6:1", tenue=.85, fin=350),
    Air(("Vivaldi, Le Printemps", "Vivaldi, Spring", "Vivaldi, La primavera"), 112, "E5:.5 | G#5:.5 G#5:.5 G#5:.5 F#5:.25~ E5:.25 B5:1.5 B5:.25~ A5:.25 | G#5:.5 G#5:.5 G#5:.5 F#5:.25~ E5:.25 B5:1.5 B5:.25~ A5:.25 | G#5:1.5",
        tenue=.9, fin=350),
    Air(("Bizet, l'air du toréador", "Bizet, Toreador Song", "Bizet, Canción del torero"), 112, "C5:1 D5:.75 C5:.25 A4:1 A4:1 | A4:.75 G4:.25 A4:.75 Bb4:.25 A4:2", tenue=.9, fin=350),
    Air(("Tchaïkovski, Le Lac des cygnes", "Tchaikovsky, Swan Lake", "Chaikovski, El lago de los cisnes"), 140, "E5:2 A4:.5~ B4:.5~ C5:.5~ D5:.5 | E5:1.5 C5:.5 E5:1.5 C5:.5 | E5:1.5 A4:.5 C5:.5~ A4:.5 F4:.5~ C5:.5 | A4:2.5",
        tenue=.97, fin=350),
    Air(("Auld Lang Syne", "Auld Lang Syne", "Auld Lang Syne"), 168, "C5:1 | F5:1.5 F5:.5 F5:1 A5:1 | G5:1.5 F5:.5 G5:1~ A5:1 | F5:1.5 F5:.5 A5:1~ C6:1 | D6:3", tenue=.94, fin=400),
    Air(("When the Saints",) * 3, 224, "C4:1 E4:1 F4:1 G4:5 | C4:1 E4:1 F4:1 G4:5", tenue=.93, fin=350),
    Air(TRANCE, 138, "A4:.25 E5:.25 A5:.25 E5:.25 A4:.25 E5:.25 C6:.25 B5:.25 | F4:.25 C5:.25 A5:.25 C5:.25 F4:.25 C5:.25 A5:.25 G5:.25 | "
        "G4:.25 D5:.25 G5:.25 D5:.25 B4:.25 D5:.25 G5:.25 B5:.25 | A5:2", tenue=.85, fin=600),
    Air(("Daisy Bell, la première chanson chantée par un ordinateur", "Daisy Bell, the first song sung by a computer", "Daisy Bell, la primera canción cantada por un ordenador"), 230,
        "G4:3 E4:3 C4:3 G3:3 | A3:1 B3:1 C4:1 A3:2 C4:1 G3:4", tenue=.95, fin=350),
    Air(("un air de fantôme", "a ghostly tune", "un aire de fantasma"), 72, "E4:1.5~ C5:1.5~ B4:.75~ G4:.75~ A4:2.3", tenue=.98, fin=500, mod=[(4.9, 0), (6.3, 110)]),
    Air(BLUES, 104, "E4:.5 G4:.5 A4:.5 Bb4:.25~ A4:.25 G4:.5 E4:.5 | D4:.25~ E4:.25 G4:.5 A4:1.5 | C5:.25~ A4:.25 G4:.5 E4:2", tenue=.93, fin=450,
        hauteur=[(3.95, 0), (4, -1), (4.3, 0)], mod=[(6.6, 0), (7.6, 100)]),
    Air(ROCK, 126, "D3:.5!118 D3:.25 F3:.25 G3:.5 D3:.5 | C4:.5!118 A3:.25 G3:.25 F3:.5 G3:.5 | D3:.5!118 D3:.25 F3:.25 G3:.5 A3:.5 | D3:2!118", tenue=.9, fin=350),

    # --- 4. Nappes
    Air(tenue_longue(2), 60, "A3:3 F3:2.8", tenue=.98, fin=1500, mod=[(3.6, 0), (5.4, 110)]),
    Air(tenue_longue(1), 60, "D3:5.4", tenue=1, fin=1500, mod=[(2.5, 0), (5, 100)]),
    Air(("quatre notes", "four notes", "cuatro notas"), 46, "E4:1 B4:1 G4:1 A4:1.2", tenue=.98, fin=1200),
    Air(("Psaume 100", "Old Hundredth", "Salmo 100"), 110, "G3:1.5 G3:1 F#3:1 E3:1 | D3:1 G3:1 A3:1 B3:2.2", tenue=.98, fin=1300),
    Air(("R. Strauss, Ainsi parlait Zarathoustra", "R. Strauss, Also sprach Zarathustra", "R. Strauss, Así habló Zaratustra"), 100, "C4:2 G4:2 C5:2.6 E5:.4 Eb5:2.6", tenue=.98, fin=600),
    Air(tenue_longue(2), 60, "E3:3 C4:2.8", tenue=.98, fin=1500, mod=[(3.6, 0), (5.4, 110)]),
    Air(("Dies irae",) * 3, 100, "F3:1 E3:1 F3:1 D3:1 | E3:1 C3:1 D3:1 D3:2", tenue=.98, fin=800),
    Air(("Dvořák, Symphonie du Nouveau Monde", "Dvořák, New World Symphony", "Dvořák, Sinfonía del Nuevo Mundo"), 84, "E4:.75 G4:.25 G4:1 | E4:.75 D4:.25 C4:1 | D4:.75 E4:.25 G4:.75 E4:.25 | D4:2",
        tenue=.98, fin=600),
    Air(tenue_longue(1), 60, "D3:6", tenue=1, fin=1100, mod=[(3, 0), (5.6, 100)]),
    Air(tenue_longue(2), 60, "A3:2.8 E4:2.6", tenue=.95, fin=1300, mod=[(3.6, 0), (5, 110)]),
    Air(tenue_longue(2), 60, "E3:2.8 B3:2.6", tenue=.98, fin=1000, mod=[(3.4, 0), (5, 110)]),
    Air(tenue_longue(1), 60, "D3:5.6", tenue=1, fin=1400, mod=[(3, 0), (5.2, 110)]),
    Air(tenue_longue(3), 60, "D3:2 F3:2 C3:2", tenue=.98, fin=1000),
    Air(SUITE, 60, "C4:1.8 F4:1.8 G4:1 C4:1.8", tenue=.98, fin=900),
    Air(tenue_longue(1), 60, "A3:5.2", tenue=1, fin=900, mod=[(2.8, 0), (4.8, 110)]),
    Air(tenue_longue(1), 60, "E4:5.2", tenue=1, fin=1500, mod=[(3, 0), (5, 100)]),

    # --- 5. Claviers
    Air(("Beethoven, Lettre à Élise", "Beethoven, Für Elise", "Beethoven, Para Elisa"), 76, "E5:.25 D#5:.25 E5:.25 D#5:.25 E5:.25 B4:.25 D5:.25 C5:.25 | A4:.75 C4:.25 E4:.25 A4:.25 | B4:.75 E4:.25 G#4:.25 B4:.25 | C5:1.25",
        tenue=.96, fin=600),
    Air(("Satie, Gymnopédie n° 1", "Satie, Gymnopédie No. 1", "Satie, Gymnopédie n.º 1"), 104, "F#5:1!90 A5:1 | G5:1 F#5:1 C#5:1 | B4:1 C#5:1 D5:1 | A4:2.5", tenue=.98, fin=700),
    Air(FUNK, 100, "E3:.25!122 .:.25 E4:.25!96 D4:.25 E3:.25!118 G3:.25!96 A3:.25 Bb3:.25 | B3:.25!118 .:.25 D4:.25!96 B3:.25 A3:.25 G3:.25 E3:.25 D3:.25 | "
        "E3:.25!122 .:.25 E4:.25!96 D4:.25 E3:.25!118 G3:.25!96 A3:.25 Bb3:.25 | B3:.5!118 A3:.25!96 G3:.25 E3:1!118", tenue=.7, fin=250),
    Air(("Petzold, Menuet en sol", "Petzold, Minuet in G", "Petzold, Minueto en sol"), 138, "D5:1 G4:.5 A4:.5 B4:.5 C5:.5 | D5:1 G4:1 G4:1 | E5:1 C5:.5 D5:.5 E5:.5 F#5:.5 | G5:1 G4:1 G4:1", tenue=.88, fin=450),
    Air(BLUES, 120, "C5:.67 Bb4:.33 G4:.67 F#4:.33 F4:.67 Eb4:.33 C4:1 | Eb4:.33 F4:.33 F#4:.34 G4:1 Bb4:.67 C5:2", tenue=.92, fin=300, mod=[(5.2, 0), (7.6, 120)]),
    Air(("Bach, Toccata et fugue en ré mineur", "Bach, Toccata and Fugue in D minor", "Bach, Tocata y fuga en re menor"), 84, "A4:.14 G4:.14 A4:1.6 .:.3 G4:.18 F4:.18 E4:.18 D4:.18 C#4:.6 D4:1.4 .:.3 | "
        "A3:.14 G3:.14 A3:1.2 .:.2 E3:.35 F3:.35 C#3:.35 D3:1.4", tenue=.97, fin=500),
    Air(("une phrase de jazz", "a jazz phrase", "una frase de jazz"), 92, "G4:.67 Bb4:.33 D5:1 C5:.67 A4:.33 F4:1 | Eb4:.67 G4:.33 Bb4:1 A4:2", tenue=.96, fin=1000),
    Air(("un motif de marimba", "a marimba pattern", "un motivo de marimba"), 126, "C4:.5!118 E4:.25!96 G4:.25 A4:.5 G4:.25 E4:.25 | C4:.5!118 E4:.25!96 G4:.25 C5:.25 A4:.25 G4:.25 E4:.25 | "
        "D4:.5!118 F4:.25!96 A4:.25 B4:.5 A4:.25 F4:.25 | G4:.25 E4:.25 D4:.25 B3:.25 C4:1!118", fin=350),
    Air(("Brahms, Berceuse", "Brahms, Lullaby", "Brahms, Canción de cuna"), 128, "E5:.5 E5:.5 | G5:1.5 E5:.5 E5:1 | G5:2 E5:.5 G5:.5 | C6:1 B5:1.5 A5:.5 | A5:1 G5:2", fin=700),
    Air(("Frère Jacques",) * 3, 144, "C5:1 D5:1 E5:1 C5:1 | E5:1 F5:1 G5:2 | C5:1 G4:1 C5:2", tenue=.95, fin=1500),
    Air(("un motif de kalimba", "a kalimba pattern", "un motivo de kalimba"), 104, "A4:.5!118 E4:.25!96 G4:.25 C5:.5!112 A4:.25!96 G4:.25 | E4:.5!118 G4:.25!96 A4:.25 D5:.5!112 C5:.25!96 A4:.25 | "
        "G4:.5!118 E4:.25!96 D4:.25 E4:.5 G4:.5 | A4:1.5!118", fin=600),
    Air(("Verdi, La donna è mobile",) * 3, 186, "E5:1 E5:1 E5:1 | G5:1.5 F5:.5 D5:1 | D5:1 D5:1 D5:1 | F5:1.5 E5:.5 C5:1", tenue=.88, fin=350),
    Air(("Greensleeves",) * 3, 264, "A4:1 | C5:2 D5:1 E5:1.5 F5:.5 E5:1 | D5:2 B4:1 G4:1.5 A4:.5 B4:1 | C5:2 A4:1 A4:1.5 G#4:.5 A4:1 | B4:2 G#4:1 E4:3", tenue=.97, fin=700),
    Air(("Ah ! vous dirai-je, maman", "Twinkle, Twinkle, Little Star", "Estrellita, ¿dónde estás?"), 176, "C5:1 C5:1 G5:1 G5:1 | A5:1 A5:1 G5:2 | F5:1 F5:1 E5:1 E5:1 | D5:1 D5:1 C5:2", tenue=.85, fin=400),
    Air(("un arpège années 80", "an ’80s arpeggio", "un arpegio de los 80"), 112, "A3:.25!118 E4:.25!96 A4:.25 C5:.25 B4:.25 E4:.25 A4:.25 C5:.25 | F3:.25!118 C4:.25!96 F4:.25 A4:.25 G4:.25 C4:.25 F4:.25 A4:.25 | "
        "G3:.25!118 D4:.25!96 G4:.25 B4:.25 A4:.25 D4:.25 G4:.25 B4:.25 | A3:2!118", tenue=.95, fin=700),
    Air(("Offenbach, French Cancan", "Offenbach, Can-can", "Offenbach, Cancán"), 200, "C5:2 D5:.5 F5:.5 E5:.5 D5:.5 | G5:1 G5:1 G5:.5 A5:.5 E5:.5 F5:.5 | D5:1 D5:1 D5:.5 F5:.5 E5:.5 D5:.5 | "
        "C5:.5 C6:.5 B5:.5 A5:.5 G5:.5 F5:.5 E5:.5 D5:.5 | C5:1", tenue=.85, fin=350),

    # --- 6. Voix et bruitages
    Air(("Danny Boy",) * 3, 92, "B3:.5 C4:.5 D4:.5 | E4:1.5 D4:.5 E4:.5 A4:.5 G4:.5 E4:.5 | D4:.5 C4:.5 A3:2", tenue=.98, fin=500),
    Air(("Scarborough Fair",) * 3, 138, "D4:2 D4:1 | A4:1 A4:1 A4:1 | E4:1.5 F4:.5 E4:1 | D4:3", tenue=.98, fin=600),
    Air(FUNK, 100, "E3:2 G3:1 A3:1 | B3:1.5 A3:.5 E3:2", tenue=.95, fin=350),
    Air(("un extraterrestre qui parle", "an alien talking", "un extraterrestre que habla"), 92, "D4:1.5~ G4:.75~ Eb4:1.25~ Bb3:1~ D4:1.5", tenue=.95, fin=600),
    Air(("un robot qui parle", "a robot talking", "un robot que habla"), 100, "C3:.5 C3:.5 Eb3:.5 C3:1 | Bb2:.5 C3:.5 G3:.5 F3:.5 Eb3:.5 C3:2", tenue=.88, fin=300),
    Air(BRUITAGE, 60, "A4:2.4~ D5:2.4", tenue=.98, fin=500),
    Air(BRUITAGE, 60, "C4:4.6", tenue=1, fin=1500),
    Air(BRUITAGE, 60, "C4:5.2", tenue=1, fin=1800),
    Air(BRUITAGE, 60, "C4:3.6", tenue=1, fin=700, mod=[(1.6, 0), (3.2, 100)]),
    Air(BRUITAGE, 60, "C4:3.8", tenue=1, fin=1000),
    Air(BRUITAGE, 60, "A4:1.8~ E5:1.2~ C5:1.8", tenue=.98, fin=700, hauteur=[(3.2, 0), (4.6, -1)]),
    Air(BRUITAGE, 60, "A5:.35 .:.15 A5:.35 .:.4 A5:.8 .:.3 B5:.35 .:.15 A5:.9", tenue=1, fin=350),
    Air(BRUITAGE, 60, "C3:2 E3:2.2", tenue=.96, fin=500, hauteur=[(0, -1), (1.8, 1), (2, -1), (4, 1)], mod=[(.2, 0), (1.8, 110), (2, 0), (4, 127)]),
    Air(BRUITAGE, 60, "E5:1 .:.7 E5:1", tenue=1, fin=500),
    Air(BRUITAGE, 104, "C4:1.25!122 C4:.25!100 G3:.5 C4:1.5!122 | G3:.5 F3:.5 C4:1.5!122", tenue=.9, fin=500),
    Air(("une machine au travail", "a machine at work", "una máquina trabajando"), 132, "C2:1 C2:1 D2:1 C2:1 | G1:1 C2:1 Eb2:1 C2:2", tenue=.95, fin=250),

    # --- 7. Accords
    Air(("Beethoven, Ode à la joie", "Beethoven, Ode to Joy", "Beethoven, Himno a la alegría"), 160, "G3+C4+E4:1 G3+C4+E4:1 B3+D4+F4:1 C4+E4+G4:1 | C4+E4+G4:1 B3+D4+F4:1 G3+C4+E4:1 G3+B3+D4:1 | "
        "E3+G3+C4:1 E3+G3+C4:1 G3+B3+D4:1 G3+C4+E4:1 | G3+C4+E4:1.5 G3+B3+D4:.5 G3+B3+D4:2", tenue=.88, fin=300),
    Air(("Amazing Grace",) * 3, 126, "C3+E3+G3:1 | E3+G3+C4:2 E3+G3+E4:.5 E3+G3+C4:.5 | G3+C4+E4:2 G3+B3+D4:1 | E3+G3+C4:2 C3+F3+A3:1 | C3+E3+G3:2.5", tenue=.96, fin=350),
    Air(SUITE, 120, "C4+E4+G4:1 C4+E4+G4:.5 C4+E4+G4:.5 B3+D4+G4:1 B3+D4+G4:1 | A3+C4+E4:1 A3+C4+E4:.5 A3+C4+E4:.5 A3+C4+F4:1 A3+C4+F4:1 | G3+C4+E4:2", tenue=.85, fin=350),
    Air(("Greensleeves",) * 3, 264, "A4:1 | A3+C4+C5:2 D5:1 E5:1.5 F5:.5 E5:1 | G3+B3+D5:2 B4:1 G4:1.5 A4:.5 B4:1 | A3+C4+C5:2 A4:1 A4:1.5 G#4:.5 A4:1 | E3+B3+B4:2 G#4:1 E4:3", tenue=.95, fin=350),
    Air(("Pachelbel, Canon", "Pachelbel, Canon in D", "Pachelbel, Canon"), 96, "D4+A4+F#5:1 C#4+A4+E5:1 B3+F#4+D5:1 A3+F#4+C#5:1 | G3+D4+B4:1 F#3+D4+A4:1 G3+D4+B4:1 A3+E4+C#5:1 | D4+F#4+D5:2", tenue=.97, fin=700),
    Air(SUITE, 60, "A3+C4+E4:2.8 F3+A3+C4:2.8", tenue=.97, fin=1500),
    Air(("une fanfare", "a fanfare", "una fanfarria"), 126, "C4+E4+G4:.5 C4+E4+G4:.25 C4+E4+G4:.25 E4+G4+C5:1 | D4+G4+B4:.5 D4+G4+B4:.25 D4+G4+B4:.25 G4+B4+D5:1 | "
        "E4+G4+C5:.5 F4+A4+C5:.5 G4+B4+D5:.5 G4+C5+E5:2", tenue=.85, fin=350),
    Air(("un tango",) + ("a tango", "un tango"), 104, "A3+C4+E4:.5 A3+C4+A4:.5 A3+C4+C5:.5 A3+C4+B4:.25 A3+C4+A4:.25 | G#3+D4+B4:.75 G#3+D4+E5:.25 G#3+D4+D5:.5 G#3+D4+B4:.5 | "
        "A3+E4+C5:.5 A3+E4+B4:.5 A3+E4+A4:.5 .:.5 | E3+D4+G#4:.5 A3+C4+A4:.75", tenue=.8, fin=300),
    Air(SUITE, 84, "A3:.25/1.6 C4:.25/1.35 E4:1.3/1.1 | F3:.25/1.6 A3:.25/1.35 C4:1.3/1.1 | C4:.25/1.6 E4:.25/1.35 G4:1.3/1.1 | G3:.25/2.2 B3:.25/1.95 D4:1.7/1.7", fin=800),
    Air(("J. Strauss, Le Beau Danube bleu", "J. Strauss, The Blue Danube", "J. Strauss, El Danubio azul"), 240, "C3:1 | C3:1 E3:1 G3:1 | G3:2 E4+G4:1 | E4+G4:2 C4+E4:1 | C4+E4:2 C3:1 | C3:1 E3:1 G3:1 | G3:2 D4+G4:1 | "
        "D4+G4:2 B3+F4:1 | B3+F4:2", tenue=.9, fin=600),
    Air(("une chevauchée", "a gallop", "una cabalgata"), 92, "E3+B3+E4:2 G3+D4+G4:1 A3+E4+A4:1 | E3+B3+E4:2.4", tenue=.96, fin=350),
    Air(("une danse médiévale", "a medieval dance", "una danza medieval"), 132, "D3+A3+D4:1.5 C3+G3+C4:1.5 D3+A3+D4:1.5 F3+C4+F4:1 E3+B3+E4:.5 | D3+A3+D4:1.5 G3+D4+G4:1 F3+C4+F4:.5 D3+A3+D4:2", tenue=.95, fin=350),
    Air(("un arpège par touche", "one arpeggio per key", "un arpegio por tecla"), 104, "A3:2 D4:1 E4:1 A3:2", tenue=.95, fin=350),
    Air(("un arpège par touche", "one arpeggio per key", "un arpegio por tecla"), 104, "C4:2 F4:1 G4:1 C4:2", tenue=.95, fin=350),
    Air(("un riff rave", "a rave riff", "un riff rave"), 140, "A3+C4+E4:.75!122 A3+C4+E4:.75 A3+C4+E4:.5 | C4+E4+G4:.75!122 C4+E4+G4:.75 B3+D4+F#4:.5 | A3+C4+E4:.75!122 A3+C4+E4:.75 A3+C4+E4:.5 | "
        "G3+Bb3+D4:.75!122 G3+Bb3+D4:.5 A3+C4+E4:1", tenue=.7, fin=400),
    Air(("un roulement de tambours", "a drum fill", "un redoble de tambores"), 126, "C3:.5!124 C3:.25!100 G3:.25 C3:.5!118 G3:.5 | C4:.25!118 C4:.25!100 G3:.25 G3:.25 E3:.25 E3:.25 C3:.25 C3:.25 | "
        "C3+G3:.5!126 C3:.25!100 G3:.25 C4:.25 G3:.25 C3:.5 | C3+G3+C4:1.2!127", tenue=.7, fin=400),
]
assert len(AIRS) == 112


# --- le CPC simulé joue ---------------------------------------------------------------------------
def suivre(courbe, pas=40):
    """La molette, une position toutes les 40 ms : [(ms, valeur)]"""
    r = []
    for (ta, va), (tb, vb) in zip(courbe, courbe[1:]):
        n = max(1, int((tb - ta) // pas))
        r += [(ta + (tb - ta) * i / n, va + (vb - va) * i / n) for i in range(n)]
    return r + list(courbe[-1:])


def son(k):
    """Le son k (0 à 111) joue son air.  -> le son à 44,1 kHz (float32)"""
    import ay_render
    import banc
    import banques
    import numpy as np
    air, accords, b = AIRS[k], bool(banques.tous()[k].get("accords")), banc.Banc(controler=False)
    b.pm.reglage(0, 8, 3)                     # un Pro Micro en version 3
    b.jouer(5_000)
    b.pm.reglage(b.c.t, 2, k)
    b.jouer(b.c.t + 60_000)
    t0, gestes = b.c.t, []
    for a, z, n, v in air.notes:
        gestes += [(a, 2, n, v), (z, 1, n, 0)]
    gestes += [(t, 0, 1, round(v)) for t, v in suivre(air.mod)] + [(t, 0, 0, min(255, round(128 + 127 * v))) for t, v in suivre(air.hauteur)]
    derniere = None
    for ms, quoi, x, v in sorted(gestes):     # au même instant : la molette, puis les touches relâchées, puis les autres
        t = t0 + int(ms * 1000)
        if quoi == 2:
            b.pm.note(t, x, v)
            derniere = x
        elif quoi == 0:
            b.pm.reglage(t, x, v)
        elif accords:
            b.pm.relache(t, x)
        elif x == derniere:                   # une seule note à la fois : les touches d'avant ne comptent plus
            b.pm.relache(t)
            derniere = None
    puce = [(t0, r, v) for r, v in enumerate(b.c.ay[:14])]
    b.c.ay_writes.clear()
    b.jouer(t0 + air.duree * 1000)
    x = ay_render.render(puce + b.c.ay_writes, air.duree * 1000, t0)
    x[:220] *= np.linspace(0, 1, 220, dtype=np.float32)              # ni clic au début, ni à la fin
    x[-4410:] *= np.linspace(1, 0, 4410, dtype=np.float32)
    return x


def fichier(k):
    return os.path.join(SORTIE, "%03d.mp3" % (k + 1))


def un(k):
    import ay_render
    import numpy as np
    x = son(k)
    crete = float(np.abs(x).max())
    gain = min(GAIN, .92 / crete)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(ay_render.RATE), "-ac", "1", "-i", "-", "-map_metadata", "-1", "-fflags", "+bitexact", "-flags:a", "+bitexact",
                    "-c:a", "libmp3lame", "-q:a", "6", fichier(k)], input=(x * gain).astype("<f4").tobytes(), check=True)
    return k, len(x) / ay_render.RATE, crete, gain


def notes_js():
    """[[début, fin, note], ...] en ms, pour chaque son."""
    return ("// Écrit par tools/gen_audio.py : [début ms, fin ms, note] pour chacun des 112 sons.\nwindow.WAVE_NOTES=[\n"
            + ",\n".join(json.dumps([n[:3] for n in a.notes], separators=(",", ":")) for a in AIRS) + "\n];\n")


def numeros(args):
    r = []
    for a in args or [str(b) for b in range(1, 8)]:
        b, _, i = a.partition(".")
        r += [16 * (int(b) - 1) + int(i) - 1] if i else range(16 * (int(b) - 1), 16 * int(b))
    assert all(0 <= k < 112 for k in r), "banques 1 à 7, sons 1 à 16"
    return r


if __name__ == "__main__":
    os.makedirs(SORTIE, exist_ok=True)
    with open(os.path.join(SORTIE, "notes.js"), "w", encoding="utf-8", newline="\n") as f:
        f.write(notes_js())
    if "--notes" in sys.argv:
        sys.exit(0)
    ks, debut, octets, secondes = numeros(sys.argv[1:]), time.time(), 0, 0
    with Pool(min(int(os.environ.get("PROCESSUS", 6)), len(ks))) as p:
        for k, s, crete, gain in p.imap_unordered(un, ks, chunksize=1):
            taille = os.path.getsize(fichier(k))
            octets, secondes = octets + taille, secondes + s
            print("%d.%-2d  %03d.mp3  %4.1f s  %3d Ko  crête %.2f x %.2f  %s" % (k // 16 + 1, k % 16 + 1, k + 1, s, taille // 1024, crete, gain, AIRS[k].titre[0]), flush=True)
    print("%d sons, %.0f s d'audio, %.1f Mo, en %.0f s" % (len(ks), secondes, octets / 1e6, time.time() - debut))
