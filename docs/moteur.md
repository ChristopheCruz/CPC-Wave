# Le moteur sonore

## L'idée

La puce du CPC ne sait jouer que des carrés et du bruit. Mais chaque voie a un volume, de 0 à 15. En changeant ce volume 15 625 fois par seconde, on dessine l'onde qu'on veut.

La technique est connue pour rejouer des sons enregistrés. Ici, le Z80 **calcule** l'onde pendant qu'elle joue, avec un filtre qui bouge.

## Une onde à la longueur de la note

Une onde fait 20 à 127 points. Elle contient un nombre entier de périodes de la note, et tourne en boucle.

- **Justesse :** 4 centièmes de demi-ton d'écart en moyenne, 12,5 au pire, molette et vibrato compris. En dessous de la note MIDI 50 (un ré grave), les points sont deux fois moins nombreux : 7 812 par seconde.
- **Un bruit d'arrondi qui change avec l'onde :** tant que la même onde se répète, ses erreurs d'arrondi tombent sur les harmoniques de la note et s'entendent peu. Mais chaque nouvelle onde change leur dessin, 35 à 110 fois par seconde : c'est le grésillement des sons riches. La sortie, plus bas, est faite pour le réduire.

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
- **Sortie :** le volume le plus proche parmi les 16, qui ne sont pas régulièrement espacés. La moitié de l'erreur est ensuite retranchée du point suivant : le bruit d'arrondi descend vers le grave, où la note le couvre. Jusqu'à la V4, l'erreur entière était ajoutée au point suivant, et le bruit montait entre 4 et 8 kHz, là où il grésille. À volume égal, le bruit audible a baissé d'environ un tiers, en simulation (réglages dans `tools/ondes.py`).

## Ce qui fait vivre une note

Entre deux ondes, le CPC avance d'un pas les deux enveloppes, le LFO, le vibrato, le glissé et les modulations. Un pas dure 9 à 29 ms selon la note, un peu plus quand l'écran s'écrit. Le temps passé est compté : tout va à la même allure sur tout le clavier, à 2 % près.

Un son tient en une cinquantaine de réglages : voir [la page qui les explique](settings.fr.md).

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

Il reste 40 NOP pour tout le reste. `tools/tranches.py` découpe le programme : il glisse le noyau entre les instructions et complète chaque chemin, pour que le point parte toujours à l'heure. Les 12 300 lignes de `src/moteur.asm` sont écrites ainsi, par un programme.

**Écrire aux autres voies de la puce ou lire le clavier du CPC** dépasse un peu ces 40 NOP. Le point suivant part alors avec 2 µs de retard (14 pour le clavier). Le bruit ajouté est 33 dB sous le son, ou moins.

## Le départ d'une note

Une note qui arrive interrompt le calcul en cours. Sa première onde se calcule à mi-cadence : le filtre finit un point pendant que la puce en joue un, donc **la note part dès le premier point calculé**. À partir de la note 50, la deuxième onde prend le relais à pleine cadence, au même endroit du cycle.

Depuis le silence, en simulation :

| Note (numéro MIDI) | Temps moyen avant le premier point | Au pire |
|---|---|---|
| 36 | 14,9 ms | 18,4 ms |
| 48 | 11,2 ms | 14,0 ms |
| 60 | 9,5 ms | 12,5 ms |
| 72 | 8,3 ms | 11,4 ms |
| 90 | 9,9 ms | 12,7 ms |

## Les accords

Un son à accords n'a ni table d'ondes ni filtre : chacune des trois voies de la puce joue une note, un carré. Le Z80 n'a plus d'onde à calculer. Il fait vivre les notes : enveloppe, vibrato, trémolo, motif de quatre pas, saut de hauteur au départ, bruit à l'attaque.

- **Le noyau continue de tourner**, mais il écrit dans le registre 15 de la puce, qui n'est relié à rien. La liste chaînée devient un anneau de 256 cases, et la case où en est le noyau donne l'heure, à 64 µs près.
- **Un passage toutes les 4 à 15 ms :** enveloppes, hauteurs, puis la puce, où seuls les registres qui changent sont écrits.
- **Le choix d'une voix :** la même note si elle sonne déjà, sinon une voix libre, sinon une voix qui s'éteint, sinon la plus ancienne.

## L'écran, les réglages et le clavier du CPC

Leur programme est dans la mémoire normale, derrière la fenêtre des banques : une instruction suffit pour passer de l'une à l'autre.

**Après chaque onde, l'écran a droit à quelques millisecondes.** Le clavier du CPC est lu, puis une seule tâche avance : du texte, une touche du piano ou un morceau de courbe. Ce qui n'est pas fini attend l'onde suivante, et une note qui arrive passe devant.

- **Le texte :** l'écran est découpé en 27 zones. Un changement marque les siennes, et elles se réécrivent une par une, par paquets d'une dizaine de lettres pendant une note. Les lettres sont celles de la ROM du CPC, copiées au démarrage.
- **Les courbes :** chacune est une surface pleine, dont seules les lignes qui changent sont redessinées. Pendant une note, elles sont relues plusieurs fois par seconde : les ondes, le filtre et la sortie bougent avec le son.
- **Les réglages** changent directement le son qui joue : l'onde suivante est déjà calculée avec eux.

**Enregistrer** arrête le moteur et parle directement au contrôleur de disquette, car AMSDOS n'est plus en mémoire. `USER.BNK` est déjà sur la disquette : ses trois secteurs sont lus, modifiés, écrits, puis relus et comparés. Le reste de la disquette n'est jamais touché. Le son se coupe pendant trois à six secondes.

## La mémoire

| Adresse | Contenu |
|---|---|
| `#0000-#1FFF` | le moteur, première partie, et ses variables |
| `#2000-#3BFF` | niveaux de sortie, saturations |
| `#3C00-#3FFF` | la liste chaînée, les deux ondes, l'onde avant le filtre, les trois voix des accords |
| `#4000-#7FFF`, mémoire normale | le programme de l'écran et de l'éditeur, les textes, puis les 128 sons (`#6000`) |
| `#4000-#7FFF`, banque 4 | ondes : sinus, triangle, scie, carré, impulsion, puis modulation de fréquence |
| `#4000-#7FFF`, banque 5 | tables f du filtre |
| `#4000-#7FFF`, banque 6 | ondes : voyelles, scies douces, quinte, accord, orgue, cloches |
| `#4000-#7FFF`, banque 7 | enveloppes, LFO, hauteurs, résonances |
| `#8000-#90FF` | tables q du filtre, contrôle des messages |
| `#9100-#A3FF` | le moteur, deuxième partie |
| `#A400-#B3FF` | tables de l'écran, des accords et du clavier |
| `#B400-#BFFF` | tracé des courbes, pile |
| `#C000-#FFFF` | l'écran |

Les interruptions sont coupées et les ROM absentes : le moteur a toute la machine. QUITTER la rend en redémarrant le CPC.

## Ce qui est vérifié

- **Contre un modèle en Python** (`tools/modele.py`) : chaque onde calculée par le Z80 simulé est identique, point par point, et aucun point n'est sauté.
- **Justesse** de toutes les notes de 21 à 108 : 10 centièmes de demi-ton d'écart au pire.
- **Dans Caprice32, avec les ROM d'origine :** les trois disquettes, jouées au hasard avec des sons riches et des accords, donnent exactement les mêmes écritures dans la puce que le simulateur, à la microseconde près. L'enregistrement y marche aussi : le son est toujours là après un redémarrage.
- **L'écran**, comparé point par point à un dessin fait à part, pour chaque page et chaque langue, pendant qu'on joue et qu'on change les réglages.
- **Les accords** ont leur propre modèle, écrit à part : mêmes registres, au même passage, sur des parties jouées au hasard.
- **Sur un vrai CPC 6128 :** la première version du moteur, avec des démos calculées d'avance ([essai n° 1](essai-1/README.md)). Puis le synthé joué au clavier MIDI, et enfin les banques, l'éditeur et les accords ([essais n° 2 et 3](essai.md)). Beaucoup de sons riches grésillaient ; ils grésillent moins depuis la V5, mais encore. Le nouvel écran de la V6 y marche aussi ([essai n° 5](essai.md#lessai-n-5)).

## Ses limites

- Un son riche joue une seule note à la fois. Un accord doit être rangé dans la table d'ondes, avec des intervalles fixes.
- Un son à accords joue trois notes, mais avec les carrés de la puce.
- 16 niveaux de volume : du grain, surtout sur les sons doux et sur ceux dont le timbre bouge vite.
- Rien au-dessus de 7,8 kHz, et de 3,9 kHz pour les notes graves.
