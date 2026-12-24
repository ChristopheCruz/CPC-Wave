# Mode d'emploi

## 1. Le matériel

- Un CPC 6128 (il faut les 128 Ko).
- Le montage de [CPC-MIDI](https://cpc-midi.slr-ai.com/fr/tutoriel.html) : module MIDI, Pro Micro, prise imprimante.
- **Le fil STROBE est indispensable ici :** broche 1 de la prise imprimante, résistance de 470 Ω, broche 2 du Pro Micro. MIDITEST pouvait s'en passer.

Sans ce montage, le synthé marche quand même : les touches du CPC jouent les notes.

## 2. Mettre à jour le Pro Micro, une seule fois

Le programme change : c'est maintenant le CPC qui demande les notes, quand il est prêt. La nouvelle version sert aussi pour MIDITEST ; elle reconnaît toute seule à qui elle parle.

1. Relie le Pro Micro au PC en USB.
2. Ouvre `promicro/promicro.ino` dans l'IDE Arduino.
3. Dans **Outils**, choisis la carte **Arduino Leonardo** et son port.
4. Clique sur **Téléverser**.
5. Ouvre le moniteur série et tape `c`. Si une ligne commence par `MIDITEST ; STROBE`, c'est la version 2.0.

Avec `arduino-cli`, remplace COM10 par ton port :

```
arduino-cli upload -b arduino:avr:leonardo -p COM10 -i promicro/promicro-v2.0.hex
```

Si l'IDE ne voit pas la carte, relie RST à GND deux fois de suite : elle attend un programme pendant 8 secondes.

## 3. Mettre la disquette sur un Gotek

Avec le firmware HxC, le Gotek retient **l'endroit** où se trouve chaque image sur la clé USB, pas son nom. Si tu remplaces une image par une autre du même nom, la lecture devient imprévisible : un programme peut marcher et un autre non ([explication, en anglais](https://github.com/keirf/flashfloppy/wiki/Image-Navigation-Modes)).

1. Copie la disquette sur la clé **sous un nouveau nom** (par exemple `serum-v3.dsk`), sans écraser l'ancienne.
2. Sur le CPC, ouvre le chargeur HxC : `RUN"HXC`.
3. Choisis une case avec Ctrl + flèche gauche ou droite.
4. Va sur la nouvelle image et appuie sur ESPACE.
5. Appuie sur ESC, puis sur Y à la question « Save ? ».

Si tu as quand même remplacé une image, refais les étapes 2 à 5 avant de t'en servir.

## 4. Lancer

1. Alimente le Pro Micro.
2. Tape `RUN"SERUM`. L'image ci-dessous apparaît, puis le synthé, au bout d'une vingtaine de secondes. Le numéro de la version est en haut à droite, et une barre avance sous l'image.
3. Regarde le voyant **MIDI**, en haut à droite. Il se remplit dès que le Pro Micro répond.

![L'image de chargement](img/chargement.png)

Si un fichier ne se lit pas, le chargeur essaie quatre fois, puis affiche son nom et l'erreur. Avec un Gotek, choisis alors l'image à nouveau (partie 3).

Tant que le Pro Micro n'a rien reçu du clavier MIDI, il joue do mi sol toutes les 4 secondes. C'est normal, et pratique pour vérifier le montage.

## 5. Jouer au clavier MIDI

| Geste | Effet |
|---|---|
| Une touche | La note. Plus tu frappes fort, plus le son est fort, et souvent brillant. |
| Une deuxième touche sans lâcher la première | La nouvelle note prend la place. Certains sons glissent de l'une à l'autre. |
| Molette de hauteur | Deux demi-tons vers le haut ou vers le bas. |
| Molette de modulation | Selon le son : voir le tableau plus bas. |
| Pédale | Tient la note. |
| Programmes 1 à 16 | Choisissent le son. Au-delà, on recommence au premier. |

Si ton clavier a des boutons, ils agissent aussi : volume (contrôleur 7), résonance (71), relâche (72), attaque (73), coupure du filtre (74).

Tous les canaux MIDI sont écoutés.

## 6. Jouer avec les touches du CPC

- **Flèches haut et bas :** le son précédent, le son suivant.
- **Flèches gauche et droite :** une octave plus bas, une octave plus haut.
- **Rangée du bas du clavier :** les notes blanches, à partir d'un do. La rangée juste au-dessus fait les noires.
- **Rangée sous les chiffres :** l'octave suivante. Les chiffres font les noires.
- **ESPACE :** coupe la note.
- **RETURN :** lance la [démo de Noël](noel.md). ESC en revient. On peut aussi la lancer directement, avec `RUN"NOEL`.
- **ESC :** quitte et redémarre le CPC.

## 7. Les seize sons

| N° | Son | Ce que c'est | Molette de modulation |
|---|---|---|---|
| 1 | Acide | basse à filtre très résonant ; les notes liées glissent | ouvre le filtre |
| 2 | Basse FM | basse métallique, qui s'adoucit après l'attaque | ouvre le filtre |
| 3 | Wobble | un LFO ouvre et ferme le filtre et fait bouger l'onde | ouvre le filtre |
| 4 | Basse sub | basse ronde et profonde | ouvre le filtre |
| 5 | Solo scie | deux scies un peu décalées, vibrato qui arrive peu à peu | plus de vibrato |
| 6 | Solo carré | un carré dont la largeur bouge | du vibrato |
| 7 | Quinte | la note et sa quinte, saturées, comme une guitare | ouvre le filtre |
| 8 | Pincé | attaque brillante, qui se referme vite | ouvre le filtre |
| 9 | Voix | des voyelles qui se suivent, avec un léger vibrato | change la voyelle |
| 10 | Chœur | voyelles lentes et souffle, attaque douce | change la voyelle |
| 11 | Cordes | un ensemble, attaque et fin lentes | ouvre le filtre |
| 12 | Nappe | les ondes défilent lentement | ouvre le filtre |
| 13 | Orgue | des tirettes, avec le petit clic de l'attaque | plus de tirettes, plus de vibrato |
| 14 | Cloche | des notes qui résonnent | du vibrato |
| 15 | Accord | un accord majeur avec un seul doigt | ouvre le filtre |
| 16 | Flûte | une onde douce et du souffle | plus de vibrato |

## 8. L'écran

| Nappe | Voix |
|---|---|
| ![Le son Nappe](img/son12.png) | ![Le son Voix](img/son09.png) |

- **Osc A, Osc B :** l'image lue par chaque oscillateur. Elle change quand le son parcourt sa table d'ondes.
- **Filtre :** ce qui passe, du grave à gauche à l'aigu à droite. La bosse est la résonance.
- **Vol, Env, LFO :** le volume, la deuxième enveloppe et le LFO, l'un sur l'autre.
- **Sortie :** l'onde envoyée à la puce.
- **Piano :** la note qui joue.

## 9. Si ça ne marche pas

| Ce que tu vois | À vérifier |
|---|---|
| `RUN"NOEL` marche mais pas `RUN"SERUM`, ou « Fichier illisible ou abime » | Sur un Gotek HxC, choisis l'image à nouveau (partie 3). |
| Le voyant MIDI reste vide | Le Pro Micro est-il alimenté ? A-t-il la version 2.0 ? Le fil STROBE est-il bien relié ? |
| Le voyant est plein, mais aucune note | Le voyant RX du Pro Micro clignote-t-il quand tu joues ? Sinon, c'est le module MIDI ou son câble. |
| Tu veux être sûr du fil STROBE | Pendant que le synthé tourne, tape `c` plusieurs fois dans le moniteur série : le nombre d'impulsions doit augmenter. |
| « Il faut un CPC de 128 Ko (6128). » | Le programme ne tourne pas sur un 464 ou un 664. |
