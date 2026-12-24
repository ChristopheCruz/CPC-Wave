# Le moteur sonore

## L'idée

La puce du CPC ne sait jouer que des carrés et du bruit. Mais chaque voie a un volume, de 0 à 15. En changeant ce volume 15 625 fois par seconde, on dessine l'onde qu'on veut.

La technique est connue pour rejouer des sons enregistrés. Ici, le Z80 **calcule** l'onde pendant qu'elle joue, avec un filtre qui bouge.

## Une onde à la longueur de la note

Une onde fait 20 à 127 points. Elle contient un nombre entier de périodes de la note, et tourne en boucle.

- **Justesse :** 4 centièmes de demi-ton d'écart en moyenne, 12,5 au pire, molette et vibrato compris. En dessous de la note MIDI 50 (un ré grave), les points sont deux fois moins nombreux : 7 812 par seconde.
- **Pas de souffle :** la même onde se répète à l'identique, donc les erreurs d'arrondi tombent sur les harmoniques de la note, pas à côté.

Pendant qu'une onde joue, la suivante se calcule. Elle prend sa place à la fin d'un cycle, sans saut.

## Le calcul d'une onde

```
oscillateur A ─┐
               ├─ addition ─ saturation ─ filtre résonant ─ 16 niveaux ─ puce
oscillateur B ─┘
```

- **Oscillateurs :** chacun lit une image de 256 points, parmi les 128 des deux banques d'ondes. Changer d'image pendant la note fait évoluer le timbre.
- **Saturation :** une table de 256 valeurs, quatre formes au choix.
- **Filtre :** passe-bas ou passe-bande, à deux intégrateurs. Pour chaque point : `bas += f × bande`, `haut = entrée − bas − q × bande`, `bande += f × haut`. Les multiplications sont des tables : 31 coupures (plus « ouvert ») et 15 résonances (plus « aucune »).
- **Le frein du filtre :** le calcul tient sur 8 bits et ne doit jamais déborder. Quand la résonance devient forte, l'amortissement augmente, comme avec les diodes d'un filtre analogique.
- **Sortie :** le volume le plus proche parmi les 16, qui ne sont pas régulièrement espacés. L'erreur est ajoutée au point suivant.

## Ce qui fait vivre une note

Entre deux ondes, le CPC avance d'un pas les deux enveloppes, le LFO, le vibrato, le glissé et les modulations. Un pas dure 9 à 29 ms selon la note ; les vitesses en tiennent compte, pour que tout aille à la même allure sur tout le clavier.

Un son tient en une cinquantaine de réglages : voir [tools/sons.py](../tools/sons.py).

## Le noyau : un point toutes les 64 µs

Le CPC exécute une instruction simple par microseconde (1 NOP). Envoyer un point prend 24 NOP, dans l'autre jeu de registres :

```
exx
ld l,(hl)        ; le point suivant (liste chaînée)
inc h
ld a,(hl)        ; son niveau
dec h
ld b,#F4
out (c),a        ; le niveau vers la puce
ld b,#F6
out (c),c
out (c),0
exx
```

Un niveau négatif met à 1 le bit 4 du registre de volume : la puce prend alors le volume de son enveloppe, arrêtée à zéro. Le silence ne coûte donc aucun test.

Il reste 40 NOP pour tout le reste. `tools/tranches.py` découpe le programme : il glisse le noyau entre les instructions et complète chaque chemin, pour que le point parte toujours à l'heure. Les 12 500 lignes de `src/moteur.asm`, démo de Noël comprise, sont écrites ainsi, par un programme.

**Écrire aux autres voies de la puce ou lire le clavier du CPC** dépasse un peu ces 40 NOP. Le point suivant part alors avec 2 µs de retard (14 pour le clavier). Le bruit ajouté est 33 dB sous le son, ou moins.

## Le départ d'une note

Une note qui arrive interrompt le calcul en cours. Sa première onde se calcule à mi-cadence : le filtre finit un point pendant que la puce en joue un, donc **la note part dès le premier point calculé**. À partir de la note 50, la deuxième onde prend le relais à pleine cadence, au même endroit du cycle.

Depuis le silence, en simulation :

| Note (numéro MIDI) | Temps moyen avant le premier point |
|---|---|
| 36 | 15,5 ms |
| 48 | 11,5 ms |
| 60 | 9,6 ms |
| 72 | 8,9 ms |
| 90 | 10,2 ms |

## L'écran et le clavier du CPC

Après chaque onde, une vingtaine de tranches servent à l'écran : une colonne des modulations, puis une seule tâche (une touche du piano, un morceau de la liste, ou douze tirets d'une courbe). Trois lignes du clavier du CPC sont lues au passage.

## La mémoire

| Adresse | Contenu |
|---|---|
| `#0000-#1FFF` | le moteur, première partie, et ses variables |
| `#2000-#3BFF` | niveaux de sortie, saturations |
| `#3C00-#3EFF` | la liste chaînée, les deux ondes, l'onde avant le filtre |
| `#4000-#7FFF` | la fenêtre des banques ; derrière elle, la [démo de Noël](noel.md) |
| `#8000-#90FF` | tables q du filtre, contrôle des messages |
| `#9100-#94FF` | les seize sons |
| `#9500-#A3FF` | le moteur, deuxième partie |
| `#A400-#B3FF` | tables de l'écran |
| `#B400-#BFFF` | tracé des courbes, lettres de la démo, pile |
| banque 4 | ondes : sinus, triangle, scie, carré, impulsion, puis modulation de fréquence |
| banque 5 | tables f du filtre |
| banque 6 | ondes : voyelles, scies douces, quinte, accord, orgue, cloches |
| banque 7 | enveloppes, LFO, hauteurs, résonances |

Les interruptions sont coupées et les ROM absentes : le moteur a toute la machine. ESC la rend en redémarrant le CPC.

## Ce qui est vérifié

- **Contre un modèle en Python** (`tools/modele.py`) : chaque onde calculée par le Z80 simulé est identique, point par point, et aucun point n'est sauté.
- **Justesse** de toutes les notes de 21 à 108 : 10 centièmes de demi-ton d'écart au pire.
- **Dans Caprice32, avec les ROM d'origine :** la vraie disquette, jouée au hasard, donne exactement les mêmes écritures dans la puce que le simulateur, à la microseconde près. Les touches du CPC et ESC y marchent aussi.
- **Sur un vrai CPC 6128 :** la première version du moteur, avec des démos calculées d'avance ([essai n° 1](essai-1/README.md)). La version jouée en direct reste à essayer.

## Ses limites

- Une seule note à la fois. Un accord doit être rangé dans la table d'ondes, avec des intervalles fixes.
- 16 niveaux de volume : un peu de grain, surtout sur les sons doux.
- Rien au-dessus de 7,8 kHz, et de 3,9 kHz pour les notes graves.
