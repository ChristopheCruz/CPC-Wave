# Les réglages de l'éditeur

[English](settings.md) · **Français** · [Español](settings.es.md)

RETURN ouvre l'éditeur sur le son qui joue. f1 à f7 choisissent une page, ↑↓ un réglage, ←→ changent sa valeur. Les noms sont ceux de l'écran.

Le trajet du son : les deux oscillateurs s'ajoutent, puis passent par la saturation, le filtre et le volume. La deuxième enveloppe et le LFO ne s'entendent pas : ils font bouger le reste.

## Les sons riches (banques 1 à 6)

### f1. Ondes

Deux oscillateurs lisent chacun une image de l'onde. Une famille est une suite d'images : la parcourir change le timbre.

| Réglage | Ce qu'il fait | Valeurs |
|---|---|---|
| Onde A | la famille d'images de l'oscillateur A (voir [les ondes](#ondes)) | 11 familles |
| Image A | l'image de départ, dans cette famille | selon la famille |
| Onde B | la famille de l'oscillateur B | 11 familles |
| Image B | son image de départ | selon la famille |
| B suit | l'image de B bouge avec celle de A | non · oui |
| Oct. B | +1 : B joue une octave plus haut | 0 · +1 |
| Désac. | le désaccord entre A et B, en battements par seconde | 0,06 à 6,6 Hz ou - |
| Phase B | le décalage de B ; 32 : un demi-tour. Avec les ondes « scie » et « scie- », c'est la largeur de l'impulsion | 0 à 63 |
| LFO>Ph. | de combien le LFO fait bouger ce décalage | -63 à +63 |
| Satur. | la saturation, avant le filtre | non · douce · forte · repli |

### f2. Mouvement

Ce qui déplace l'image lue, pendant la note. Deux unités font une image. Les trois premiers réglages, sans leur signe, ne peuvent pas dépasser 63 ensemble.

| Réglage | Ce qu'il fait | Valeurs |
|---|---|---|
| LFO | par le LFO | -63 à +63 |
| Env. 2 | par la deuxième enveloppe | -63 à +63 |
| Molette | par la molette de modulation | -63 à +63 |
| Note | par la hauteur de la note | -32 à +32 |

### f3. Filtre

Un pas de coupure vaut un peu plus d'un demi-ton. Env. 2, LFO et Molette, sans leur signe, ne peuvent pas dépasser 63 ensemble.

| Réglage | Ce qu'il fait | Valeurs |
|---|---|---|
| Type | grave : ce qui est sous la coupure passe ; bande : seulement ce qui l'entoure | grave · bande |
| Coupure | la fréquence de coupure ; 54 : le filtre est ouvert | 0 à 54 |
| Réson. | la résonance : la bosse à l'endroit de la coupure | 0 à 14 |
| Env. 2 | ce que la deuxième enveloppe ajoute à la coupure | -63 à +63 |
| LFO | ce que le LFO lui ajoute | -63 à +63 |
| Molette | ce que la molette de modulation lui ajoute | -63 à +63 |
| Force | ce qu'une frappe forte lui ajoute | -40 à +40 |
| Suivi | de combien la coupure suit la hauteur de la note ; 27 : complètement | 0 à 27 |

### f4. Enveloppes

| Réglage | Ce qu'il fait | Valeurs |
|---|---|---|
| Attaque | le temps pour atteindre le volume maximal | 1,0ms à 16s |
| Déclin | le temps pour redescendre jusqu'à la tenue | 1,0ms à 16s |
| Tenue | le volume tant que la touche est enfoncée, en dB ; « non » : le son s'éteint tout seul | 0 à -47 ou non |
| Relâche | le temps pour s'éteindre, une fois la touche relâchée | 1,0ms à 16s |
| Attaq.2 | la montée de la deuxième enveloppe | 1,0ms à 16s |
| Déclin2 | sa descente | 1,0ms à 16s |
| Tenue 2 | son niveau de tenue | 0 à 63 |
| Relâch2 | sa fin, une fois la touche relâchée | 1,0ms à 16s |

### f5. LFO, note

| Réglage | Ce qu'il fait | Valeurs |
|---|---|---|
| LFO Hz | la vitesse du LFO, en tours par seconde | 0,06 à 31 Hz |
| Forme | sa forme ; les trois dernières : il descend, il saute entre deux valeurs, il saute au hasard | sinus · trian · monte · desc. · carré · hasar |
| Repart | « oui » : il repart du début à chaque note | non · oui |
| Fondu | le temps qu'il met à prendre toute sa force, au début de chaque note | 1,0ms à 16s |
| Vibrato | la profondeur du vibrato ; 63 : un demi-ton | 0 à 63 |
| Vib.mol | le vibrato que la molette de modulation ajoute | 0 à 63 |
| Trémolo | la profondeur du trémolo, par pas de 1,5 dB | 0 à 16 |
| Transp. | la hauteur, en demi-tons | -24 à +24 |
| Glissé | le temps par demi-ton pour glisser d'une note liée à l'autre ; « - » : pas de glissé | 1,0ms à 128ms ou - |
| Lié | « oui » : les enveloppes ne repartent pas entre deux notes liées | non · oui |

### f6. Niveaux

| Réglage | Ce qu'il fait | Valeurs |
|---|---|---|
| Volume | la baisse de volume, en dB | 0 à -30 |
| Force | ce qu'une frappe douce enlève au volume | 0 à 63 |
| Gain | la force du signal envoyé à la puce ; trop forte, elle coupe les crêtes | bas · moyen · fort |
| S-basse | le volume de la sous-basse, un carré sur une autre voie de la puce | 0 à 15 |
| Oct. SB | -1 : elle joue une octave plus bas | 0 · -1 |
| Bruit | le volume du bruit, sur la dernière voie de la puce | 0 à 15 |
| Grain | le bruit va du plus fin (0) au plus grave (31) | 0 à 31 |
| Durée | sa durée après l'attaque ; « - » : autant que la note | 1,0ms à 16s ou - |

<a id="ondes"></a>

### Les ondes

Les deux premières familles vont ensemble, et les neuf autres aussi : si tu passes d'un groupe à l'autre, les deux oscillateurs changent.

| Famille | Images | Ce que c'est |
|---|---|---|
| base | 32 | du plus rond au plus riche : sinus, triangle, scie, carré, impulsion |
| FM | 32 | modulation de fréquence, du plus pur au plus métallique |
| voix | 32 | des voyelles : a, é, i, o, ou |
| scie | 8 | une scie de plus en plus douce, pour les notes aiguës |
| scie- | 8 | la même, à l'envers ; avec « scie » sur l'autre oscillateur, on obtient une impulsion |
| 4 cyc | 1 | quatre cycles : la base d'un accord majeur, avec « acc. » sur l'autre oscillateur |
| acc. | 1 | les deux autres notes de cet accord |
| 2 cyc | 1 | deux cycles : la base d'une quinte, avec « 3 cyc » sur l'autre oscillateur |
| 3 cyc | 1 | l'autre note de cette quinte |
| orgue | 4 | un orgue, avec de plus en plus de tirettes |
| cloch | 8 | une cloche, de plus en plus métallique |

## Les sons à accords (banque 7)

Chaque note est un carré sur sa propre voie de la puce : ni tables d'ondes, ni filtre.

### f1. Voix

| Réglage | Ce qu'il fait | Valeurs |
|---|---|---|
| Motif | quatre hauteurs jouées en boucle (voir [les motifs](#motifs)) | non · 8 · 8 8 · 5 8 · mineu · majeu · 8 -8 · trill |
| Mot. Hz | combien de fois le motif passe par seconde | 0,06 à 31 Hz |
| Saut | la note part à tant de demi-tons de sa hauteur, puis la rejoint | -24 à +24 |
| Durée | le temps qu'elle met à la rejoindre | 1,0ms à 16s |
| Désac. | l'écart entre les trois voix, en seizièmes de demi-ton | 0 à 15 |
| Transp. | la hauteur, en demi-tons | -24 à +24 |

### f2. Enveloppe

| Réglage | Ce qu'il fait | Valeurs |
|---|---|---|
| Attaque | le temps pour atteindre le volume maximal | 1,0ms à 16s |
| Déclin | le temps pour redescendre jusqu'à la tenue | 1,0ms à 16s |
| Tenue | le volume tant que la touche est enfoncée, en dB ; « non » : le son s'éteint tout seul | 0 à -47 ou non |
| Relâche | le temps pour s'éteindre, une fois la touche relâchée | 1,0ms à 16s |

### f3. LFO

| Réglage | Ce qu'il fait | Valeurs |
|---|---|---|
| LFO Hz | la vitesse du LFO, en tours par seconde | 0,06 à 31 Hz |
| Forme | sa forme ; les trois dernières : il descend, il saute entre deux valeurs, il saute au hasard | sinus · trian · monte · desc. · carré · hasar |
| Repart | « oui » : il repart du début à chaque note | non · oui |
| Fondu | le temps qu'il met à prendre toute sa force, au début de chaque note | 1,0ms à 16s |
| Vibrato | la profondeur du vibrato ; 63 : un demi-ton | 0 à 63 |
| Vib.mol | le vibrato que la molette de modulation ajoute | 0 à 63 |
| Trémolo | la profondeur du trémolo, par pas de 1,5 dB | 0 à 16 |

### f4. Niveaux

| Réglage | Ce qu'il fait | Valeurs |
|---|---|---|
| Volume | la baisse de volume, en dB | 0 à -30 |
| Force | ce qu'une frappe douce enlève au volume | 0 à 63 |
| Souffle | du bruit à l'attaque : avec la note, ou seul à sa place | non · avec · seul |
| Grain | le bruit va du plus fin (0) au plus grave (31) | 0 à 31 |
| Durée | sa durée après l'attaque ; « - » : autant que la note | 1,0ms à 16s ou - |

<a id="motifs"></a>

### Les motifs

| Motif | En partant d'un do |
|---|---|
| 8 | do, do aigu, do, do aigu |
| 8 8 | do, do aigu, do très aigu, do aigu |
| 5 8 | do, sol, do aigu, sol |
| mineu | do, mi b, sol, do aigu |
| majeu | do, mi, sol, do aigu |
| 8 -8 | do, do aigu, do, do grave |
| trill | do, do #, do, do # |

## La dernière page : Son

f7 pour un son riche, f5 pour un son à accords.

| Ligne | Ce qu'elle fait |
|---|---|
| (le nom) | RETURN pour l'écrire, RETURN pour finir |
| Place | la place dans la banque 8, de 1 à 16 |
| → | ce qui s'y trouve déjà, et qui sera remplacé |
| Enregistrer | RETURN : le son s'écrit sur la disquette |
| Rétablir | RETURN : le son redevient comme avant |

*Page écrite par [tools/gen_docs.py](../tools/gen_docs.py), à partir du programme.*
