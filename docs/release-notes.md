# CPC-Wave V6

## English

A wavetable synthesizer for the Amstrad CPC 6128, played from a MIDI keyboard or from the CPC's own keys.

> **The new screen is still to be tried on a real CPC.** The sounds, the banks and the chords already work on one; the screen has only run in simulation so far.

**New since V4, the disk offered until now**

- **A new screen** in the style of [SEQ-16](https://seq16.slr-ai.com/): the list of sounds on the left, moving curves on the right, a piano at the bottom.
- **Five settings pages**, `f2` to `f6`: waves, filter, volume, LFO and disk. Every change is heard and seen while you play.
- **Simpler keys:** `↑` `↓` choose a sound or a setting, `←` `→` a bank or a value.
- **Less crackle:** about a third less noise, in simulation. On a real CPC the sounds crackle less, but still do.

**What it does**

- **112 ready-to-use sounds** in seven banks, plus sixteen slots on the disk for your own.
- **Rich sounds, one note at a time:** two wavetable oscillators, drive, a resonant filter, two envelopes and an LFO, all computed live by the Z80.
- **Chords of three notes** with the chip's square waves.
- **MIDI:** velocity, pitch and modulation wheels, pedal, programs 1 to 128, filter and envelope controllers.

**Files**

| File | For |
|---|---|
| `cpc-wave-v6-en.dsk` | the disk, in English |
| `promicro-v3.0.zip` | the Pro Micro firmware, to open in the Arduino IDE |
| `promicro-v3.0.hex` | the same firmware, already compiled |

**To start:** copy the disk to your Gotek or to a real floppy, then type `RUN"WAVE`. On a Gotek with the HxC firmware, always give a new disk image a new name.

**To play from a MIDI keyboard**, you need the [CPC-MIDI](https://cpc-midi.slr-ai.com/tutorial.html) build with the STROBE wire, and version 3.0 of the firmware in the Pro Micro. If you already installed it for V4 or V5, there is nothing to do.

The [user guide](guide.md) explains the rest.

## Français

Un synthé à tables d'ondes pour l'Amstrad CPC 6128, joué au clavier MIDI ou avec les touches du CPC.

> **Le nouvel écran reste à essayer sur un vrai CPC.** Les sons, les banques et les accords y marchent déjà ; l'écran n'a tourné qu'en simulation.

**Nouveau depuis la V4, la disquette proposée jusqu'ici**

- **Un nouvel écran** dans le style de [SEQ-16](https://seq16.slr-ai.com/fr/) : la liste des sons à gauche, des courbes qui bougent à droite, un piano en bas.
- **Cinq pages de réglages**, de `f2` à `f6` : ondes, filtre, volume, LFO et disquette. Chaque changement s'entend et se voit pendant que tu joues.
- **Des touches plus simples :** `↑` `↓` choisissent un son ou un réglage, `←` `→` une banque ou une valeur.
- **Moins de grésillement :** environ un tiers de bruit en moins, en simulation. Sur un vrai CPC, les sons grésillent moins, mais encore.

**Ce qu'il sait faire**

- **112 sons prêts à jouer** dans sept banques, et seize places sur la disquette pour les tiens.
- **Des sons riches, une note à la fois :** deux oscillateurs à tables d'ondes, une saturation, un filtre résonant, deux enveloppes et un LFO, calculés en direct par le Z80.
- **Des accords de trois notes** avec les carrés de la puce.
- **MIDI :** force de frappe, molettes de hauteur et de modulation, pédale, programmes 1 à 128, contrôleurs du filtre et de l'enveloppe.

**Les fichiers**

| Fichier | Pour |
|---|---|
| `cpc-wave-v6-fr.dsk` | la disquette, en français |
| `promicro-v3.0.zip` | le firmware du Pro Micro, à ouvrir dans l'IDE Arduino |
| `promicro-v3.0.hex` | le même firmware, déjà compilé |

**Pour commencer :** copie la disquette sur ton Gotek ou sur une vraie disquette, puis tape `RUN"WAVE`. Sur un Gotek avec le firmware HxC, donne toujours un nouveau nom à une nouvelle image.

**Pour jouer au clavier MIDI**, il faut le montage de [CPC-MIDI](https://cpc-midi.slr-ai.com/fr/tutoriel.html) avec le fil STROBE, et la version 3.0 du firmware dans le Pro Micro. Si tu l'as déjà mise pour la V4 ou la V5, il n'y a rien à faire.

Le [mode d'emploi](guide.fr.md) explique le reste.

## Español

Un sintetizador de tablas de ondas para el Amstrad CPC 6128, tocado con un teclado MIDI o con las teclas del CPC.

> **La nueva pantalla aún no se ha probado en un CPC real.** Los sonidos, los bancos y los acordes ya funcionan en uno; la pantalla solo ha funcionado en simulación.

**Nuevo desde la V4, el disco ofrecido hasta ahora**

- **Una pantalla nueva** al estilo de [SEQ-16](https://seq16.slr-ai.com/es/): la lista de sonidos a la izquierda, curvas que se mueven a la derecha, un piano abajo.
- **Cinco páginas de ajustes**, de `f2` a `f6`: ondas, filtro, volumen, LFO y disco. Cada cambio se oye y se ve mientras tocas.
- **Teclas más sencillas:** `↑` `↓` eligen un sonido o un ajuste, `←` `→` un banco o un valor.
- **Menos chisporroteo:** alrededor de un tercio menos de ruido, en simulación. En un CPC real los sonidos chisporrotean menos, pero todavía lo hacen.

**Lo que sabe hacer**

- **112 sonidos listos para tocar** en siete bancos, y dieciséis lugares en el disco para los tuyos.
- **Sonidos ricos, una nota a la vez:** dos osciladores de tablas de ondas, una saturación, un filtro resonante, dos envolventes y un LFO, calculados en directo por el Z80.
- **Acordes de tres notas** con las ondas cuadradas del chip.
- **MIDI:** fuerza de pulsación, ruedas de tono y de modulación, pedal, programas 1 a 128, controladores del filtro y de la envolvente.

**Los archivos**

| Archivo | Para |
|---|---|
| `cpc-wave-v6-es.dsk` | el disco, en español |
| `promicro-v3.0.zip` | el firmware del Pro Micro, para abrir en el IDE de Arduino |
| `promicro-v3.0.hex` | el mismo firmware, ya compilado |

**Para empezar:** copia el disco en tu Gotek o en un disquete real y escribe `RUN"WAVE`. En un Gotek con el firmware HxC, da siempre un nombre nuevo a cada imagen nueva.

**Para tocar con un teclado MIDI** hace falta el montaje de [CPC-MIDI](https://cpc-midi.slr-ai.com/es/tutorial.html) con el cable STROBE, y la versión 3.0 del firmware en el Pro Micro. Si ya la pusiste para la V4 o la V5, no hay nada que hacer.

La [guía de uso](guide.es.md) explica el resto.
