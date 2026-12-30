# Les réglages d'un son

[English](settings.md) · **Français** · [Español](settings.es.md)

f2 à f6 ouvrent les pages du son qui joue. Tu peux continuer à jouer : chaque changement s'entend tout de suite. Les noms sont ceux de l'écran.

| Touche | Effet |
|---|---|
| ↑ ↓ | choisir un réglage |
| ← → | changer sa valeur ; plus vite si tu gardes la touche enfoncée, de dix en dix avec SHIFT |
| DEL | revenir au son d'origine |
| f1 ou ESC | revenir au jeu |

Le trajet du son : les deux oscillateurs s'ajoutent, puis passent par la saturation, le filtre et le volume. La deuxième enveloppe et le LFO ne s'entendent pas : ils font bouger le reste.

## Les sons riches (banques 1 à 6)

### f2. ONDES

Deux oscillateurs lisent chacun une image de l'onde. Une famille est une suite d'images : la parcourir change le timbre. MOUVEMENT déplace l'image lue pendant la note ; deux unités font une image. Dans MOUVEMENT, les réglages LFO, ENVELOPPE 2 et MOLETTE, sans leur signe, ne peuvent pas dépasser 63 ensemble.

![La page ONDES](img/ondes-fr.png)

| Titre | Réglage | Ce qu'il fait | Valeurs |
|---|---|---|---|
| **ONDE A** | FAMILLE | la famille d'images de l'oscillateur A (voir [les ondes](#ondes)) | 11 familles |
|  | IMAGE | l'image de départ, dans cette famille | selon la famille |
| **ONDE B** | FAMILLE | la famille de l'oscillateur B | 11 familles |
|  | IMAGE | son image de départ | selon la famille |
|  | SUIT A | l'image de B bouge avec celle de A | NON · OUI |
|  | OCTAVE | +1 : B joue une octave plus haut | 0 · +1 |
|  | DESACCORD | le désaccord entre A et B, en battements par seconde | 0,06 à 6,6 Hz ou - |
|  | PHASE | le décalage de B ; 32 : un demi-tour. Avec les ondes SCIE et SCIE -, c'est la largeur de l'impulsion | 0 à 63 |
|  | LFO > PHASE | de combien le LFO fait bouger ce décalage | -63 à +63 |
| **MOUVEMENT** | LFO | le LFO la déplace | -63 à +63 |
|  | ENVELOPPE 2 | la deuxième enveloppe la déplace | -63 à +63 |
|  | MOLETTE | la molette de modulation la déplace | -63 à +63 |
|  | NOTE | la hauteur de la note la déplace | -32 à +32 |
| **A + B** | SATURATION | la saturation, avant le filtre | NON · DOUCE · FORTE · REPLI |

### f3. FILTRE

Un pas de coupure vaut un peu plus d'un demi-ton. Dans FILTRE, les réglages LFO, ENVELOPPE 2 et MOLETTE, sans leur signe, ne peuvent pas dépasser 63 ensemble.

![La page FILTRE](img/reglages-fr.png)

| Titre | Réglage | Ce qu'il fait | Valeurs |
|---|---|---|---|
| **FILTRE** | TYPE | GRAVE : ce qui est sous la coupure passe ; BANDE : seulement ce qui l'entoure | GRAVE · BANDE |
|  | COUPURE | la fréquence de coupure ; 54 : le filtre est ouvert | 0 à 54 |
|  | RESONANCE | la résonance : la bosse à l'endroit de la coupure | 0 à 14 |
|  | ENVELOPPE 2 | ce que la deuxième enveloppe ajoute à la coupure | -63 à +63 |
|  | LFO | ce que le LFO lui ajoute | -63 à +63 |
|  | MOLETTE | ce que la molette de modulation lui ajoute | -63 à +63 |
|  | FORCE | ce qu'une frappe forte lui ajoute | -40 à +40 |
|  | SUIVI | de combien la coupure suit la hauteur de la note ; 27 : complètement | 0 à 27 |
| **ENVELOPPE 2** | ATTAQUE | la montée de la deuxième enveloppe | 1,0 ms à 16 s |
|  | DECLIN | sa descente | 1,0 ms à 16 s |
|  | TENUE | son niveau de tenue | 0 à 63 |
|  | RELACHE | sa fin, une fois la touche relâchée | 1,0 ms à 16 s |

### f4. VOL

![La page VOL](img/volume-fr.png)

| Titre | Réglage | Ce qu'il fait | Valeurs |
|---|---|---|---|
| **ENVELOPPE** | ATTAQUE | le temps pour atteindre le volume maximal | 1,0 ms à 16 s |
|  | DECLIN | le temps pour redescendre jusqu'à la tenue | 1,0 ms à 16 s |
|  | TENUE | le volume tant que la touche est enfoncée, en dB ; NON : le son s'éteint tout seul | 0 à -47 dB ou NON |
|  | RELACHE | le temps pour s'éteindre, une fois la touche relâchée | 1,0 ms à 16 s |
| **NIVEAU** | VOLUME | la baisse de volume, en dB | 0 à -30 dB |
|  | FORCE | ce qu'une frappe douce enlève au volume | 0 à 63 |
|  | GAIN | la force du signal envoyé à la puce ; trop forte, elle coupe les crêtes | BAS · MOYEN · FORT |
| **SOUS-BASSE** | VOLUME | le volume de la sous-basse, un carré sur une autre voie de la puce | 0 à 15 |
|  | OCTAVE | -1 : elle joue une octave plus bas | 0 · -1 |
| **BRUIT** | VOLUME | le volume du bruit, sur la dernière voie de la puce | 0 à 15 |
|  | GRAIN | le bruit va du plus fin (0) au plus grave (31) | 0 à 31 |
|  | DUREE | sa durée après l'attaque ; - : autant que la note | 1,0 ms à 16 s ou - |

### f5. LFO

![La page LFO](img/lfo-fr.png)

| Titre | Réglage | Ce qu'il fait | Valeurs |
|---|---|---|---|
| **LFO** | VITESSE | la vitesse du LFO, en tours par seconde | 0,06 à 31 Hz |
|  | FORME | sa forme ; CARRE : il saute entre deux valeurs, HASARD : il saute au hasard | SINUS · TRIANG. · MONTE · DESCEND · CARRE · HASARD |
|  | REPART | OUI : il repart du début à chaque note | NON · OUI |
|  | FONDU | le temps qu'il met à prendre toute sa force, au début de chaque note | 1,0 ms à 16 s |
| **VIBRATO** | PROFONDEUR | la profondeur du vibrato ; 63 : un demi-ton | 0 à 63 |
|  | MOLETTE | le vibrato que la molette de modulation ajoute | 0 à 63 |
| **TREMOLO** | PROFONDEUR | la profondeur du trémolo, par pas de 1,5 dB | 0 à 16 |
| **NOTE** | TRANSPOSITION | la hauteur, en demi-tons | -24 à +24 |
|  | GLISSE | le temps par demi-ton pour glisser d'une note liée à l'autre ; - : pas de glissé | 1,0 à 128 ms ou - |
|  | LIE | OUI : les enveloppes ne repartent pas entre deux notes liées | NON · OUI |

<a id="ondes"></a>

### Les ondes

Les deux premières familles vont ensemble, et les neuf autres aussi : si tu passes d'un groupe à l'autre, les deux oscillateurs changent.

| Famille | Images | Ce que c'est |
|---|---|---|
| BASE | 32 | du plus rond au plus riche : sinus, triangle, scie, carré, impulsion |
| FM | 32 | modulation de fréquence, du plus pur au plus métallique |
| VOIX | 32 | des voyelles : a, é, i, o, ou |
| SCIE | 8 | une scie de plus en plus douce, pour les notes aiguës |
| SCIE - | 8 | la même, à l'envers ; avec SCIE sur l'autre oscillateur, on obtient une impulsion |
| 4 CYC | 1 | quatre cycles : la base d'un accord majeur, avec ACCORD sur l'autre oscillateur |
| ACCORD | 1 | les deux autres notes de cet accord |
| 2 CYC | 1 | deux cycles : la base d'une quinte, avec 3 CYC sur l'autre oscillateur |
| 3 CYC | 1 | l'autre note de cette quinte |
| ORGUE | 4 | un orgue, avec de plus en plus de tirettes |
| CLOCHE | 8 | une cloche, de plus en plus métallique |

## Les sons à accords (banque 7)

Chaque note est un carré sur sa propre voie de la puce : ni tables d'ondes, ni filtre.

### f2. MOTIF

| Titre | Réglage | Ce qu'il fait | Valeurs |
|---|---|---|---|
| **MOTIF** | NOTES | quatre hauteurs jouées en boucle (voir [les motifs](#motifs)) | NON · 8 · 8 8 · 5 8 · MINEUR · MAJEUR · 8 -8 · TRILLE |
|  | VITESSE | combien de fois le motif passe par seconde | 0,06 à 31 Hz |
| **SAUT** | DEPART | la note part à tant de demi-tons de sa hauteur, puis la rejoint | -24 à +24 |
|  | DUREE | le temps qu'elle met à la rejoindre | 1,0 ms à 16 s |
| **NOTE** | DESACCORD | l'écart entre les trois voix, en seizièmes de demi-ton | 0 à 15 |
|  | TRANSPOSITION | la hauteur, en demi-tons | -24 à +24 |

### f3. BRUIT

| Titre | Réglage | Ce qu'il fait | Valeurs |
|---|---|---|---|
| **BRUIT** | MODE | du bruit à l'attaque : avec la note, ou seul à sa place | NON · AVEC · SEUL |
|  | GRAIN | le bruit va du plus fin (0) au plus grave (31) | 0 à 31 |
|  | DUREE | sa durée après l'attaque ; - : autant que la note | 1,0 ms à 16 s ou - |

### f4. VOL

| Titre | Réglage | Ce qu'il fait | Valeurs |
|---|---|---|---|
| **ENVELOPPE** | ATTAQUE | le temps pour atteindre le volume maximal | 1,0 ms à 16 s |
|  | DECLIN | le temps pour redescendre jusqu'à la tenue | 1,0 ms à 16 s |
|  | TENUE | le volume tant que la touche est enfoncée, en dB ; NON : le son s'éteint tout seul | 0 à -47 dB ou NON |
|  | RELACHE | le temps pour s'éteindre, une fois la touche relâchée | 1,0 ms à 16 s |
| **NIVEAU** | VOLUME | la baisse de volume, en dB | 0 à -30 dB |
|  | FORCE | ce qu'une frappe douce enlève au volume | 0 à 63 |

### f5. LFO

| Titre | Réglage | Ce qu'il fait | Valeurs |
|---|---|---|---|
| **LFO** | VITESSE | la vitesse du LFO, en tours par seconde | 0,06 à 31 Hz |
|  | FORME | sa forme ; CARRE : il saute entre deux valeurs, HASARD : il saute au hasard | SINUS · TRIANG. · MONTE · DESCEND · CARRE · HASARD |
|  | REPART | OUI : il repart du début à chaque note | NON · OUI |
|  | FONDU | le temps qu'il met à prendre toute sa force, au début de chaque note | 1,0 ms à 16 s |
| **VIBRATO** | PROFONDEUR | la profondeur du vibrato ; 63 : un demi-ton | 0 à 63 |
|  | MOLETTE | le vibrato que la molette de modulation ajoute | 0 à 63 |
| **TREMOLO** | PROFONDEUR | la profondeur du trémolo, par pas de 1,5 dB | 0 à 16 |

<a id="motifs"></a>

### Les motifs

| Motif | En partant d'un do |
|---|---|
| 8 | do, do aigu, do, do aigu |
| 8 8 | do, do aigu, do très aigu, do aigu |
| 5 8 | do, sol, do aigu, sol |
| MINEUR | do, mi b, sol, do aigu |
| MAJEUR | do, mi, sol, do aigu |
| 8 -8 | do, do aigu, do, do grave |
| TRILLE | do, do #, do, do # |

## f6. DISQ

Cette page enregistre le son sur la disquette, dans une des seize places de la banque 8 ([mode d'emploi, partie 10](guide.fr.md#save)).

| Touche | Effet |
|---|---|
| ↑ ↓ | choisir la place ; ce qui s'y trouve sera remplacé |
| COPY | écrire le nom, dix lettres au plus ; ENTER pour finir |
| ENTER | enregistrer |
| DEL | revenir au son d'origine |

*Page écrite par [tools/gen_docs.py](../tools/gen_docs.py), à partir du programme.*
