# Le moteur sonore

## L'idée

La puce du CPC ne sait jouer que des carrés et du bruit. Mais chaque voie a un volume, de 0 à 15. En changeant ce volume 15 625 fois par seconde, on dessine l'onde qu'on veut.

La technique est connue pour rejouer des sons enregistrés. Ici, le Z80 **calcule** l'onde pendant qu'elle joue, avec un filtre qui bouge.

## Une onde à la longueur de la note

Une onde fait M points, 40 à 119 dans la maquette (24 au minimum). Elle contient un nombre entier de périodes de la note, et tourne en boucle.

- **Justesse :** au pire 9,5 centièmes de demi-ton d'écart, du do 36 au do 96 du clavier MIDI. Pour les notes graves, et pour tomber plus juste sur certaines autres, chaque point est joué deux fois.
- **Pas de souffle :** la même onde se répète à l'identique, donc les erreurs d'arrondi tombent sur les harmoniques de la note, pas à côté.

Pendant qu'une onde joue, la suivante se calcule. Elle prend sa place à la fin d'un cycle, sans saut.

## Le calcul d'une onde

```
oscillateur A ─┐
               ├─ addition ─ saturation ─ filtre résonant ─ 16 niveaux ─ puce
oscillateur B ─┘
```

- **Oscillateurs :** chacun lit une image de 256 points. Une table d'ondes contient 32 images qui se fondent l'une dans l'autre ; changer d'image pendant la note fait évoluer le timbre.
- **Saturation :** une table de 256 valeurs.
- **Filtre :** un passe-bas à deux intégrateurs. Pour chaque point : `bas += f × bande`, `haut = entrée − bas − q × bande`, `bande += f × haut`. Les multiplications sont des tables : 31 coupures (plus « ouvert ») et 15 résonances (plus « aucune »).
- **Sortie :** le volume le plus proche parmi les 16, qui ne sont pas régulièrement espacés. L'erreur est ajoutée au point suivant.

## Le noyau : un point toutes les 64 µs

Le CPC exécute une instruction simple par microseconde (1 NOP). Envoyer un point prend 25 NOP, dans l'autre jeu de registres :

```
exx
ld l,(hl)        ; le point suivant (liste chaînée)
inc h
ld a,(hl)        ; son niveau
dec h
sub e            ; l'atténuation ; un résultat négatif donne le silence
ld b,#F4
out (c),a        ; le niveau vers la puce
ld b,#F6
out (c),c
out (c),0
exx
```

Il reste 39 NOP pour calculer. `tools/gen_moteur.py` coupe donc tout le programme en morceaux de 39 NOP exactement et glisse le noyau entre eux.

**Écrire aux autres voies de la puce** (sous-basse, batterie) ou lire le clavier dépasse un peu ces 39 NOP. Le point suivant part alors avec 3 µs de retard (15 pour le clavier). Une première version sautait ce point : le défaut n'était que 20 dB sous le son « Voix », il est maintenant à 39 dB.

**La touche S** fait écrire le noyau à l'adresse `#E6xx` au lieu de `#F6xx`. Le CPC reconnaît alors à la fois la puce et la prise imprimante : une impulsion sort sur STROBE sans coûter un seul NOP. Dans la boucle du filtre, le noyau peut lire un bit sur BUSY à chaque point calculé.

## Une ligne de partition

La partition donne tous les réglages, 32 fois par seconde. Une ligne dure toujours 488 tranches de 64 µs, soit 31,2 ms :

| Travail | Tranches |
|---|---|
| réglages, 7 écritures dans la puce, clavier | 42 |
| attente, pour garder le tempo | le reste |
| oscillateurs et saturation | 1 par point |
| filtre et sortie | 2 par point |
| dessin de l'onde à l'écran | 80 |

Sans l'attente ni le dessin, une onde prend 7 à 26 ms selon la note. C'est ce qui fixera le temps de réponse au clavier MIDI.

## La mémoire

| Adresse | Contenu |
|---|---|
| `#0100-#0FFF` | le moteur |
| `#1000-#35FF` | la partition du son en cours, 256 lignes de 38 octets |
| `#3600-#7FFF` | le menu, les textes, les six sons compressés |
| `#8000-#96FF` | tables q du filtre, sortie, saturation, l'onde qui joue |
| banque 4 | ondes : sinus, triangle, scie, carré, impulsion, puis modulation de fréquence |
| banque 5 | tables f du filtre, calculées au démarrage |
| banque 6 | ondes : voyelles, scies douces, accord |

Pendant le jeu, `#4000-#7FFF` montre les banques : le moteur doit donc rester en dessous.

## Ce qui est vérifié

- **Contre un modèle en Python** (`tools/modele.py`) : 2 600 ondes calculées par le Z80 simulé, deux tours complets de chaque son, toutes identiques. Chaque point joué est le bon, et aucun n'est sauté.
- **Dans Caprice32, avec les ROM d'origine :** 318 277 écritures dans la puce comparées à celles du simulateur, mêmes valeurs et mêmes instants, avec et sans STROBE.
- **Lecture des bits sur BUSY**, avec un Pro Micro simulé : 100 374 bits, aucune erreur.

Ce ne sont que des simulations. Seul un vrai CPC dira si la puce, le haut-parleur et la prise imprimante se comportent pareil.

## Ses limites

- Une seule note à la fois. Un accord doit être rangé dans la table d'ondes, avec des intervalles fixes.
- 16 niveaux de volume : un peu de grain, surtout sur les sons doux.
- Rien au-dessus de 7,8 kHz. C'est 3,9 kHz quand chaque point est joué deux fois : dans la maquette, les sons Acide, Wobble et Accords.
