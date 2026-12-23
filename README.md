# CPC-SERUM

Un synthé à tables d'ondes pour l'Amstrad CPC 6128, joué au clavier MIDI.
Projet en cours ; « CPC-SERUM » est un nom de travail.

![L'image de chargement](docs/img/chargement.png)

## Où en est-on

**Une disquette d'essai est prête** : six sons à écouter sur un vrai CPC 6128, sans rien brancher.

1. Mets [build/serum-essai.dsk](build/serum-essai.dsk) sur ta disquette ou ta clé Gotek.
2. Tape `RUN"SERUM`.
3. Suis la [fiche d'essai](docs/essai.md) : elle dit quoi écouter.

Le programme passe tous les essais dans deux simulations indépendantes, dont une avec les ROM d'origine. **Il n'a pas encore tourné sur un vrai CPC.**

| Touche | Son | Ce que c'est |
|---|---|---|
| 1 | Aujourd'hui | la puce seule : un carré, comme dans MIDITEST |
| 2 | Acide | la même mélodie avec le nouveau moteur : un filtre résonant qui s'ouvre à chaque note |
| 3 | Wobble | un LFO ouvre et ferme le filtre et fait défiler la table d'ondes |
| 4 | Voix | la table d'ondes passe de a à é, i, o, ou |
| 5 | Unisson | deux scies un peu décalées, en arpège |
| 6 | Accords | un accord majeur contenu dans une seule onde |

![Le son 2 pendant qu'il joue](docs/img/ecran2.png)

## Ce que sait faire le moteur

- Une note à la fois : deux oscillateurs à tables d'ondes, une saturation, un filtre passe-bas résonant.
- Il calcule l'onde pendant qu'elle joue, 15 625 points par seconde, et la renouvelle 32 fois par seconde.
- Il laisse libres les deux autres voies de la puce : une sous-basse et une batterie.

Le détail est dans [docs/moteur.md](docs/moteur.md).

Dans cette maquette, les notes, les enveloppes et le LFO sont calculés d'avance sur le PC et rangés dans une partition. Le moteur, lui, tourne entièrement sur le CPC.

## Les étapes

1. **La disquette d'essai**, à écouter sur le vrai CPC.
2. Jouer au clavier MIDI, à travers le Pro Micro de [CPC-MIDI](https://github.com/ChristopheCruz/CPC-MIDI). Le CPC demandera les bits un par un avec le fil STROBE.
3. Les enveloppes, le LFO et les molettes calculés par le CPC.
4. L'écran du synthé : réglages, et sons enregistrés sur disquette.
5. Un mode accords, avec plusieurs notes à la fois.
6. Un vrai nom, puis la publication en français, en anglais et en espagnol.

## Fabriquer la disquette

Il faut [RASM](https://github.com/EdouardBERGE/rasm), Python avec `numpy`, et le projet CPC-DISK dans le dossier voisin.

```
RASM=/chemin/rasm PYTHON=python3 ./build.sh        (Linux, ou WSL sous Windows)
```

Les essais demandent aussi `pip install z80` :

```
python tools/test_serum.py --lignes 520            le programme entier, comparé au modèle
python tools/test_disque.py                        la disquette, de RUN"SERUM au menu
```

## Crédits

Police : [Press Start 2P](docs/OFL-PressStart2P.txt), licence SIL OFL 1.1.

Serum est un produit de Xfer Records. Ce projet n'a aucun lien avec eux et ne contient rien de leur logiciel.
