# Fiche d'essai

But : savoir si le moteur sonne sur un vrai CPC 6128 comme dans la simulation.

## Avant de commencer

- Il faut un CPC de 128 Ko (6128).
- Rien à brancher. Si le Pro Micro est déjà sur la prise imprimante, laisse-le.
- Écoute d'abord sur le haut-parleur, puis sur la prise casque si tu peux : la voix principale est au centre, la sous-basse à gauche, la batterie à droite.

## Lancer

Tape `RUN"SERUM`. L'image de chargement apparaît, puis le menu.

![Le menu](img/ecran0.png)

Les touches 1 à 6 sont celles du haut du clavier, sans MAJ. ESPACE arrête le son, ESC redémarre le CPC.

## Ce qu'il faut écouter

| À faire | Normal | À me signaler |
|---|---|---|
| 1, puis 2 | la même mélodie, au même tempo et à la même hauteur ; le son 2 est plus riche | la hauteur ou le tempo changent |
| 2, pendant une minute | la mélodie tourne en boucle sans accroc | un blanc, un plantage, un écran abîmé |
| 3 | le son s'ouvre et se ferme en rythme | des craquements |
| 4 | des voyelles ; les notes tenues sont lisses | un ronronnement ou des tics réguliers |
| 5 | un arpège qui devient plus brillant | des notes fausses |
| 6 | des accords majeurs | des notes fausses |
| S, pendant n'importe quel son | l'écran affiche « STROBE oui », le son repart et **ne change pas** | le son devient différent, bruyant ou muet |

L'essai de la touche S est important pour la suite. Il envoie des impulsions sur la prise imprimante en même temps que le son, sans perdre de temps de calcul. C'est ainsi que le CPC demandera les notes au Pro Micro.

Sur les six sons, il est normal d'entendre un peu de grain : la puce n'a que 16 niveaux de volume.

## Ce que j'aimerais savoir

1. Le programme démarre-t-il et les six sons jouent-ils ?
2. Quel son te plaît le plus, et lequel le moins ?
3. Entends-tu un ronronnement, des tics ou un souffle ? Sur quels sons ?
4. La touche S change-t-elle quelque chose ?

## Si tu peux enregistrer

Un enregistrement au téléphone près du haut-parleur suffit : une vingtaine de secondes des sons 1, 2 et 4. Il sera comparé à la simulation, pour repérer ce qui diffère.
