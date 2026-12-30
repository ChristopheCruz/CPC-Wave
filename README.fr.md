<div align="center">

# CPC-Wave

**Un synthé à tables d'ondes pour l'Amstrad CPC 6128**

Il se joue au clavier MIDI, ou avec les touches du CPC.
Il offre 112 sons prêts à jouer, des accords de trois notes et un éditeur pour créer les tiens.

<img src="docs/img/chargement-fr.png" width="50%" alt="L'image de chargement : une mer d'ondes sous un soleil couchant"> <img src="docs/img/jeu-fr.png" width="48%" alt="Le synthé en plein jeu : les deux ondes, le filtre, les enveloppes, la sortie et un piano">

🎧 **[Écouter les 112 sons](https://christophecruz.github.io/CPC-Wave/fr/#sounds)** · 💾 **[Télécharger la disquette](https://github.com/ChristopheCruz/CPC-Wave/raw/main/build/cpc-wave-fr.dsk)** · 📖 **[Lire le mode d'emploi](docs/guide.fr.md)**

🇫🇷 Français · [🇬🇧 English](README.md) · [🇪🇸 Español](README.es.md)

</div>

## 🧰 Ce qu'il te faut

| Pour… | Il faut |
|---|---|
| **l'écouter** | rien : tous les sons jouent sur [le site](https://christophecruz.github.io/CPC-Wave/fr/) |
| **en jouer avec les touches du CPC** | un CPC 6128, avec un Gotek ou son lecteur de disquettes |
| **en jouer au clavier MIDI** | la même chose, plus un module MIDI 6N138, un Pro Micro 5 V, deux résistances de 470 Ω et une fiche pour la prise imprimante |

> **Il marche sur un vrai CPC 6128**, avec les banques, l'éditeur et les accords ([les essais](#essais)). **Des sons grésillent encore :** c'est en cours d'amélioration.

## 💾 Commencer

1. **Disquette.** Copie [`cpc-wave-fr.dsk`](https://github.com/ChristopheCruz/CPC-Wave/raw/main/build/cpc-wave-fr.dsk) sur ton Gotek ou sur une vraie disquette. Elle existe aussi en [anglais](https://github.com/ChristopheCruz/CPC-Wave/raw/main/build/cpc-wave-en.dsk) et en [espagnol](https://github.com/ChristopheCruz/CPC-Wave/raw/main/build/cpc-wave-es.dsk).
2. **Lancement.** Tape `RUN"WAVE`. Le synthé arrive après une vingtaine de secondes.
3. **Jeu.** La rangée du bas du clavier joue les notes blanches. `f1` à `f8` choisissent une banque, `↑` `↓` un son, `RETURN` ouvre l'éditeur.

**Pour jouer au clavier MIDI**, fais d'abord ceci :

1. **Câblage.** Relie le module et le Pro Micro à la prise imprimante, comme [plus bas](#wiring). Le CPC n'est ni ouvert, ni modifié.
2. **Firmware.** Ouvre [`promicro.ino`](promicro/promicro.ino) dans l'IDE Arduino, choisis la carte « Arduino Leonardo » et téléverse. Les accords demandent la version 3.0.
3. **Alimentation.** Allume le Pro Micro, puis tape `RUN"WAVE`. Le voyant MIDI, en haut à droite de l'écran, se remplit.

Sur un Gotek avec le firmware HxC, [donne toujours un nouveau nom à une nouvelle disquette](docs/guide.fr.md#gotek) : sinon, le chargement peut échouer.

## 🎹 Ce qu'il sait faire

| ![Un son à accords : trois voix, trois notes](docs/img/accords-fr.png) | ![L'éditeur, page du filtre](docs/img/reglages-fr.png) | ![La page qui enregistre un son](docs/img/enregistrer-fr.png) |
|---|---|---|
| **Des accords de trois notes**, avec les carrés de la puce. | **Un éditeur.** Chaque changement s'entend pendant que tu joues. | **Tes propres sons**, enregistrés sur la disquette : seize places. |

- **Des sons riches, une note à la fois :** deux oscillateurs à tables d'ondes, une saturation, un filtre résonant, deux enveloppes et un LFO.
- **Il suit ton clavier :** force de frappe, molettes de hauteur et de modulation, pédale, programmes 1 à 128.
- **Il répond vite :** 11 à 14 ms entre la touche et le son, 3 à 5 ms pour les accords (valeurs médianes, en simulation).

## 🎵 Les banques de sons

| Touche | Banque | Pour |
|---|---|---|
| `f1` | Essentiels | commencer : un son de chaque sorte |
| `f2` | Basses | acide, FM, wobble, sous-basse… |
| `f3` | Solos | jouer une mélodie |
| `f4` | Nappes | tenir de longues notes qui bougent |
| `f5` | Claviers | pianos, orgues, cloches |
| `f6` | Voix et FX | voyelles, vent, sirènes, lasers |
| `f7` | Accords | trois notes à la fois |
| `f8` | Perso | tes propres sons |

Deux pages de référence : [les 112 sons](docs/sounds.fr.md), avec l'effet de la molette sur chacun, et [les réglages de l'éditeur](docs/settings.fr.md).

<a id="wiring"></a>

## 🔌 Le câblage

![Schéma de câblage : clavier MIDI, module 6N138, Pro Micro et prise imprimante du CPC 6128](docs/img/cablage-fr.png)

| De | Vers | |
|---|---|---|
| Pro Micro **VCC** | module **VCC** | 5 V |
| Pro Micro **GND** | module **GND** | masse |
| module **RX** | Pro Micro **RXI** (broche 0) | les notes du clavier |
| Pro Micro **GND** | CPC, une broche de **19 à 26** | masse |
| Pro Micro **TXO** (broche 1) | CPC **11** (BUSY), par 470 Ω | les notes, quand le CPC les demande |
| CPC **1** (STROBE), par 470 Ω | Pro Micro **2** | **la demande du CPC** |

C'est le montage de [CPC-MIDI](https://cpc-midi.slr-ai.com/fr/tutoriel.html), dont le tutoriel montre chaque étape. **Le fil STROBE, facultatif là-bas, est indispensable ici.**

## 🧠 Comment ça marche

La puce sonore du CPC ne sait faire que des carrés et du bruit. Mais elle a un réglage de volume : en le changeant 15 625 fois par seconde, on dessine l'onde qu'on veut.

- **Tout est calculé en direct.** Pendant qu'une onde joue, le Z80 calcule la suivante, filtre compris.
- **C'est le CPC qui demande les notes.** Il ne peut pas écouter une ligne MIDI pendant qu'il joue. Le Pro Micro les garde et les donne quand le CPC envoie une impulsion sur STROBE.

Pour aller plus loin : [le moteur sonore](docs/moteur.md) et [la liaison avec le Pro Micro](docs/liaison.md).

<a id="essais"></a>

## 🧪 Les essais

| | Ce qui a été essayé | Sur le vrai CPC 6128 |
|---|---|---|
| 1 | [Le moteur](docs/essai-1/README.md), avec six démos calculées d'avance | 🟢 le même son que la simulation (24 décembre 2026) |
| 2 | Le synthé au clavier MIDI, seize sons | 🟢 ça marche (29 décembre 2026) |
| 3 | [Les banques, l'éditeur, les accords](docs/essai.md) | 🟢 ça marche, mais des sons grésillent (30 décembre 2026) |

Les tests automatiques comparent le Z80 simulé à un modèle écrit à part, point par point. La vraie disquette tourne aussi dans l'émulateur Caprice32, avec les ROM d'origine.

<a id="dev"></a>

## 🛠️ Pour les développeurs

Il faut [RASM](https://github.com/EdouardBERGE/rasm), Python avec `numpy` et `z80`, et le projet [CPC-DISK](https://github.com/ChristopheCruz/CPC-DISK) dans le dossier voisin.

```bash
RASM=/chemin/rasm PYTHON=python3 ./build.sh      # les trois disquettes (Linux, ou WSL sous Windows)

python tools/test_moteur.py       # les sons riches, comparés au modèle
python tools/test_accords.py      # les accords
python tools/test_filtre.py       # le filtre ne déborde jamais
python tools/test_tranches.py     # un point toutes les 64 µs, sur tous les chemins
python tools/test_ecran.py        # l'écran point par point, l'éditeur, les touches
python tools/test_disque.py       # la disquette, du RUN"WAVE à l'enregistrement d'un son
python tools/test_liaison.py      # le firmware, dans un Pro Micro simulé
python tools/test_ensemble.py     # toute la chaîne : octets MIDI, Pro Micro, disquette, CPC
python tools/test_docs.py         # les liens, les images, les pages de référence
python tools/test_site.py         # le site web
```

`test_liaison` et `test_ensemble` demandent aussi `node` et `avr8js` (`npm install avr8js`, puis `AVR8JS` = son dossier).

Le site est fabriqué avec ce dépôt : `tools/gen_audio.py` enregistre les 112 sons avec le vrai moteur, `tools/gen_site.py` écrit les pages.

| Dossier | Contenu |
|---|---|
| `build/` | les disquettes prêtes à l'emploi, une par langue |
| `promicro/` | le firmware du Pro Micro (Arduino) |
| `src/` | le programme du CPC (assembleur Z80, rasm) ; `moteur.asm` est écrit par `tools/gen_moteur.py` |
| `tools/` | les sons, ce qui fabrique la disquette et le site, le CPC simulé et les tests |
| `docs/` | le mode d'emploi, les références, les notes techniques et le site |

## 🔗 Les autres projets CPC

- **[SEQ-16](https://seq16.slr-ai.com/fr/) :** un séquenceur chiptune à quatre voix, pour composer tes morceaux sur le CPC ([code](https://github.com/ChristopheCruz/CPC-SEQ-16)).
- **[CPC-MIDI](https://cpc-midi.slr-ai.com/fr/) :** pour jouer de la puce sonore du CPC au clavier MIDI. CPC-Wave reprend son câblage, avec le fil STROBE en plus ([code](https://github.com/ChristopheCruz/CPC-MIDI)).
- **[CPC DISK](https://github.com/ChristopheCruz/CPC-DISK) :** un éditeur de disquettes pour PC. Il ouvre et modifie les images `.dsk`, et prépare la clé USB d'un Gotek ([présentation](https://seq16.slr-ai.com/fr/#pc)).

## 📜 Licence

[MIT](LICENSE). Les titres utilisent la police Press Start 2P et le site utilise aussi VT323, toutes deux sous licence OFL ([1](docs/OFL-PressStart2P.txt), [2](docs/OFL-VT323.txt)).

L'idée vient des synthés à tables d'ondes comme Serum, un produit de Xfer Records. Ce projet n'a aucun lien avec eux et ne contient rien de leur logiciel. Amstrad, Schneider, CPC et Arduino sont des marques de leurs propriétaires respectifs.
