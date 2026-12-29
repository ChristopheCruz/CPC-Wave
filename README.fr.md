<div align="center">

![CPC-WAVE : une mer d'ondes sous un soleil couchant](docs/img/chargement-fr.png)

```
Ready
RUN"WAVE
█
```

**Un synthé à tables d'ondes pour l'Amstrad CPC 6128, joué au clavier MIDI.**
Le Z80 calcule l'onde pendant que tu joues : deux oscillateurs, un filtre résonant, deux enveloppes, un LFO. 112 sons sont prêts à l'emploi, et un éditeur permet de créer les tiens.

![Plateforme](https://img.shields.io/badge/Amstrad-CPC%206128-000080?style=flat-square&labelColor=FFFF00)
![Moteur](https://img.shields.io/badge/15%20625%20points-par%20seconde-000080?style=flat-square&labelColor=00FFFF)
![Sons](https://img.shields.io/badge/112%20sons-pr%C3%AAts%20%C3%A0%20jouer-000080?style=flat-square&labelColor=FF8000)
![Langage](https://img.shields.io/badge/Z80-assembleur%20rasm-000080?style=flat-square&labelColor=00FF00)
![Firmware](https://img.shields.io/badge/firmware-Pro%20Micro%20v3.0-000080?style=flat-square&labelColor=FF00FF)

🇫🇷 Français · [🇬🇧 English](README.md) · [🇪🇸 Español](README.es.md)

📖 **[Le mode d'emploi](docs/guide.fr.md)** · 🎵 [Les 112 sons](docs/sounds.fr.md) · 🎛️ [Les réglages de l'éditeur](docs/settings.fr.md)

</div>

> **Où en est-on ?** Le synthé se joue sur un vrai CPC 6128 depuis le 29 décembre 2026. Les banques de sons, l'éditeur et les accords sont venus après : ils n'ont encore tourné qu'en simulation ([les essais](#essais)).

## 🎹 Ce qu'il sait faire

| ![Un son riche en plein jeu : les deux ondes, le filtre, les enveloppes, la sortie](docs/img/jeu-fr.png) | ![Un son à accords : trois voix, trois notes](docs/img/accords-fr.png) |
|---|---|
| **Des sons riches, une note à la fois.** L'écran montre les ondes, le filtre et les enveloppes tels qu'ils sont calculés. | **Des accords de trois notes**, avec les carrés de la puce, un motif et un vibrato. |
| ![L'éditeur, page du filtre](docs/img/reglages-fr.png) | ![La page qui enregistre un son](docs/img/enregistrer-fr.png) |
| **Un éditeur.** RETURN l'ouvre, et chaque changement s'entend pendant que tu joues. | **Tes sons sur la disquette.** Seize places, dans une banque à toi. |

- **Il répond vite :** 11 à 14 ms entre la touche et le son, 3 à 5 ms pour les accords (valeurs médianes, en simulation).
- **Il suit ton clavier :** force de frappe, molettes de hauteur et de modulation, pédale, programmes 1 à 128.
- **Il se joue aussi sans matériel**, avec les touches du CPC.
- **Il existe en trois langues :** français, anglais, espagnol.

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

La liste complète, avec l'effet de la molette sur chacun : [les 112 sons](docs/sounds.fr.md).

## 🔌 Le montage

C'est celui de [CPC-MIDI](https://cpc-midi.slr-ai.com/fr/tutoriel.html), avec **le fil STROBE en plus** : ici, il est indispensable.

| De | Vers | |
|---|---|---|
| Pro Micro **VCC** | module **VCC** | 5 V |
| Pro Micro **GND** | module **GND** | masse |
| module **RX** | Pro Micro **RXI** (broche 0) | les notes du clavier |
| Pro Micro **GND** | CPC, une broche de **19 à 26** | masse |
| Pro Micro **TXO** (broche 1) | CPC **11** (BUSY), par 470 Ω | les notes, quand le CPC les demande |
| CPC **1** (STROBE), par 470 Ω | Pro Micro **2** | **la demande du CPC** |

## 💾 Démarrer

1. **Firmware.** Mets [`promicro/promicro.ino`](promicro/promicro.ino) dans le Pro Micro, avec l'IDE Arduino (carte « Arduino Leonardo »). La version 3.0 est nécessaire pour les accords.
2. **Disquette.** Copie [`cpc-wave-fr.dsk`](build/cpc-wave-fr.dsk) sur ton Gotek ou sur une vraie disquette. Elle existe aussi en [anglais](build/cpc-wave-en.dsk) et en [espagnol](build/cpc-wave-es.dsk). Sur un Gotek avec le firmware HxC, [donne-lui toujours un nouveau nom](docs/guide.fr.md#gotek).
3. **Lancement.** Alimente le Pro Micro, puis tape `RUN"WAVE`.
4. **Jeu.** `f1` à `f8` choisissent une banque, `↑` `↓` un son. Joue !

📖 **[Le mode d'emploi](docs/guide.fr.md)** détaille chaque étape, avec les pannes possibles.

## 🧠 Comment ça marche

La puce sonore du CPC ne sait faire que des carrés et du bruit. Mais elle a un réglage de volume : en le changeant 15 625 fois par seconde, on dessine l'onde qu'on veut.

- **Tout est calculé en direct.** Pendant qu'une onde joue, le Z80 calcule la suivante, filtre compris. Aucun point ne manque, même quand l'écran bouge.
- **Pas de souffle.** Chaque onde contient un nombre entier de périodes de la note et tourne en boucle.
- **C'est le CPC qui demande les notes.** Il ne peut pas écouter une ligne MIDI pendant qu'il joue. Le Pro Micro les garde et les donne quand le CPC envoie une impulsion sur STROBE.

Pour aller plus loin : [le moteur sonore](docs/moteur.md) et [la liaison avec le Pro Micro](docs/liaison.md).

<a id="essais"></a>

## 🧪 Les essais

| | Ce qui a été essayé | Sur le vrai CPC 6128 |
|---|---|---|
| 1 | [Le moteur](docs/essai-1/README.md), avec six démos calculées d'avance | 🟢 le même son que la simulation (24 décembre 2026) |
| 2 | Le synthé au clavier MIDI, seize sons | 🟢 ça marche (29 décembre 2026) |
| 3 | [Les banques, l'éditeur, les accords](docs/essai.md) | ⚪ à faire |

Les tests automatiques comparent le Z80 simulé à un modèle écrit à part, point par point. La vraie disquette tourne aussi dans l'émulateur Caprice32, avec les ROM d'origine.

## 🛠️ Fabriquer et tester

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
```

`test_liaison` et `test_ensemble` demandent aussi `node` et `avr8js` (`npm install avr8js`, puis `AVR8JS` = son dossier).

## 📁 Organisation

| Dossier | Contenu |
|---|---|
| `build/` | les disquettes prêtes à l'emploi, une par langue |
| `promicro/` | le firmware du Pro Micro (Arduino) |
| `src/` | le programme du CPC (assembleur Z80, rasm) ; `moteur.asm` est écrit par `tools/gen_moteur.py` |
| `tools/` | les sons, ce qui fabrique la disquette, le CPC simulé et les tests |
| `docs/` | le mode d'emploi, les références, les notes techniques |

Voir aussi [CPC-MIDI](https://github.com/ChristopheCruz/CPC-MIDI), le montage MIDI, [SEQ-16](https://github.com/ChristopheCruz/CPC-SEQ-16), le séquenceur chiptune, et [CPC-DISK](https://github.com/ChristopheCruz/CPC-DISK), l'éditeur de disquettes.

## 📜 Licence

[MIT](LICENSE). Les lettres du titre viennent de Press Start 2P, sous licence [OFL](docs/OFL-PressStart2P.txt).

L'idée vient des synthés à tables d'ondes comme Serum, un produit de Xfer Records. Ce projet n'a aucun lien avec eux et ne contient rien de leur logiciel. Amstrad, Schneider, CPC et Arduino sont des marques de leurs propriétaires respectifs.
