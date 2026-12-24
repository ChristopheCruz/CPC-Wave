# CPC-SERUM

Un synthé à tables d'ondes pour l'Amstrad CPC 6128, joué au clavier MIDI.
Projet en cours ; « CPC-SERUM » est un nom de travail.

![Le son Wobble en plein jeu](docs/img/son03.png)

## Où en est-on

- **Le moteur sonore marche sur un vrai CPC 6128.** Essai n° 1, le 24 décembre 2026 : six démos, le même son que dans la simulation ([mesures](docs/essai-1/README.md)).
- **Le synthé se joue au clavier MIDI**, à travers le Pro Micro de [CPC-MIDI](https://github.com/ChristopheCruz/CPC-MIDI), ou avec les touches du CPC. Cette version réussit tous ses essais en simulation, mais **elle n'a pas encore tourné sur un vrai CPC** : c'est l'[essai n° 2](docs/essai.md).
- **Une démo de Noël** l'accompagne : huit airs, les seize sons et un père Noël au clavier. Elle se charge sur un vrai CPC ; reste à l'écouter jusqu'au bout.

## Jouer

1. Mets le programme [promicro/promicro.ino](promicro/promicro.ino) dans le Pro Micro, une seule fois. MIDITEST continue de marcher avec lui.
2. Mets [build/serum.dsk](build/serum.dsk) sur ta disquette ou ta clé Gotek. Sur un Gotek HxC, donne-lui **un nouveau nom à chaque version** ([pourquoi, et comment](docs/jouer.md#3-mettre-la-disquette-sur-un-gotek)).
3. Tape `RUN"SERUM`.

Tout est expliqué dans le [mode d'emploi](docs/jouer.md) : mise à jour du Pro Micro, molettes, touches du CPC, les seize sons.

## La démo de Noël

![La démo de Noël](docs/img/noel.png)

Tape `RUN"NOEL`, ou appuie sur RETURN dans le synthé. Il n'y a rien à brancher. Avec un clavier MIDI, tu peux jouer par-dessus : la mélodie te laisse la place et le groupe t'accompagne.

ESPACE passe à l'air suivant, ESC mène au synthé. [Les airs, et comment ça marche](docs/noel.md).

## Ce que sait faire le synthé

- **Une note à la fois, mais riche :** deux oscillateurs à tables d'ondes, une saturation, un filtre résonant, deux enveloppes, un LFO, plus une sous-basse et un souffle sur les deux autres voies de la puce.
- **Seize sons :** basses, solos, voix, cordes, nappe, orgue, cloche, accord, flûte.
- **Il répond vite :** une douzaine de millisecondes entre la touche et le son, moins de 18 neuf fois sur dix (en simulation, avec le vrai programme du Pro Micro).
- **L'écran vit pendant le jeu :** les ondes, le filtre, les enveloppes, le LFO et la sortie, tels qu'ils sont calculés.

Tout est calculé par le Z80 pendant que tu joues : 15 625 points par seconde envoyés à la puce, sans un trou.

## En savoir plus

| Document | Contenu |
|---|---|
| [docs/jouer.md](docs/jouer.md) | le mode d'emploi |
| [docs/noel.md](docs/noel.md) | la démo de Noël |
| [docs/essai.md](docs/essai.md) | la fiche de l'essai n° 2 |
| [docs/moteur.md](docs/moteur.md) | comment le CPC calcule le son |
| [docs/liaison.md](docs/liaison.md) | comment les notes arrivent du Pro Micro |
| [docs/essai-1](docs/essai-1/README.md) | le premier essai sur un vrai CPC |

## Les étapes

1. ~~La disquette d'essai, à écouter sur le vrai CPC.~~
2. Jouer au clavier MIDI : **à essayer sur le vrai CPC**.
3. Modifier les sons à l'écran et les enregistrer sur disquette.
4. Un mode accords, avec plusieurs notes à la fois.
5. Un vrai nom, puis la publication en français, en anglais et en espagnol.

## Fabriquer la disquette

Il faut [RASM](https://github.com/EdouardBERGE/rasm), Python avec `numpy` et `z80`, et le projet CPC-DISK dans le dossier voisin.

```
RASM=/chemin/rasm PYTHON=python3 ./build.sh        (Linux, ou WSL sous Windows)
```

Les essais, tous en simulation :

```
python tools/test_moteur.py        les notes, les réglages, les seize sons, comparés à un modèle
python tools/test_ecran.py         l'écran point par point, les touches du CPC
python tools/test_filtre.py        le filtre ne déborde jamais
python tools/test_tranches.py      le découpage du programme en tranches de 64 µs
python tools/test_noel.py          la démo de Noël : chaque note, l'écran entier, le clavier MIDI par-dessus
python tools/test_disque.py        la disquette, de RUN"SERUM et RUN"NOEL aux premières notes
python tools/test_liaison.py       le programme du Pro Micro, dans une puce simulée
python tools/test_ensemble.py      toute la chaîne : octets MIDI, Pro Micro, disquette, CPC
```

Les deux derniers demandent aussi `node` et `avr8js` (`npm install avr8js`, puis `AVR8JS` = son dossier).

## Crédits

Police : [Press Start 2P](docs/OFL-PressStart2P.txt), licence SIL OFL 1.1.

Serum est un produit de Xfer Records. Ce projet n'a aucun lien avec eux et ne contient rien de leur logiciel.
