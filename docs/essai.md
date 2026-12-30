# Les essais sur un vrai CPC 6128

| | Date | Ce qui a été essayé | Résultat |
|---|---|---|---|
| [n° 1](essai-1/README.md) | 24 décembre 2026 | le moteur, avec six démos calculées d'avance (étiquette `essai-1`) | bon : le même son que la simulation |
| n° 2 | 29 décembre 2026 | le synthé au clavier MIDI, seize sons (étiquette `essai-2`) | bon |
| n° 3 | 30 décembre 2026 | les 112 sons, l'éditeur, l'enregistrement et les accords (disquette « V4 ») | **bon, mais beaucoup de sons grésillent** |
| n° 4 | à faire | les mêmes sons avec moins de grésillement (disquette « V5 »), et un test de la puce | |

## L'essai n° 3

La disquette « V4 » marche sur un vrai CPC 6128, avec un clavier MIDI, un Pro Micro (version 3.0) et un Gotek. C'est un avis d'ensemble : les points de la liste ci-dessous n'ont pas été notés un par un.

**Le défaut : beaucoup de sons riches grésillent.** La V5 le réduit : voir la suite.

## L'essai n° 4, à faire

**La disquette « V5 ».** Seule la dernière étape du calcul change, celle qui choisit un des 16 volumes de la puce ([le détail](moteur.md#le-calcul-dune-onde)). En simulation, le bruit audible baisse d'environ un tiers, à volume égal. Les sons les plus parlants : Voix (banque 1), Acoustique (banque 2) et Brume (banque 4).

**Le test de la puce.** Une petite disquette à part demande à la vraie puce si elle accepte d'être écrite plus directement. Si elle répond oui, le moteur pourra envoyer deux volumes par point au lieu d'un : en simulation, il resterait moins de la moitié du bruit de la V4.

## Ce qu'il faut essayer sur une nouvelle disquette

1. Le Pro Micro contient [la bonne version](guide.fr.md#2-mettre-à-jour-le-pro-micro) : dans le moniteur série, `c` répond `CPC-MIDI v3.0`.
2. La disquette est sur le Gotek [sous un nouveau nom](guide.fr.md#gotek). C'est une copie : l'essai écrit dessus.
3. `RUN"WAVE` la lance.

| À faire | Normal |
|---|---|
| Regarder l'image de chargement | le numéro de la disquette en haut à droite, une barre qui avance en bas |
| Regarder le voyant MIDI, en haut à droite | il se remplit dès le démarrage |
| **Les banques** : f1 à f6, puis les seize sons de chacune | des sons propres, différents, à peu près au même volume |
| La molette de modulation sur une note tenue | le timbre change, sauf sur Vent, Mer et Pluie |
| **Les accords** : f7, puis trois touches ensemble | trois notes, sans retard |
| Des accords plaqués vite, avec et sans la pédale | tout s'arrête quand on relâche |
| **L'éditeur** : RETURN, f3, puis Coupure avec ← et → pendant une note | le son s'assombrit et s'éclaircit tout de suite |
| **Enregistrer** : f7, un nom, une place, Enregistrer | trois à six secondes de silence, « Enregistré ! », et le son est dans la banque 8 |
| Éteindre, relancer, f8 | le son enregistré est toujours là |
| Jouer deux minutes sans arrêt | tout continue |

## Si des notes manquent

Laisse le synthé tourner et branche aussi le Pro Micro au PC. Dans le moniteur série, tape `c`, joue vingt notes, puis tape `c` encore une fois. Les deux réponses disent si les notes arrivent au Pro Micro et si le CPC les a prises.

## Ce que les essais ont appris

- **Un nouveau nom pour chaque disquette.** La première disquette de l'essai n° 2 ne se chargeait pas bien, avec le chargeur HxC d'un Gotek. Cause probable : elle portait le même nom que la précédente, ce que le HxC ne supporte pas. Depuis, chaque disquette a son numéro à l'écran, et le chargeur contrôle chaque fichier.
- **Une note perdue, trouvée en simulation et corrigée avant l'essai n° 3 :** quand quatre notes arrivaient presque en même temps, par exemple un accord plaqué, la dernière pouvait être ignorée.
