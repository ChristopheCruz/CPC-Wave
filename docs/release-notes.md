# CPC-Wave 1.0

*Notes de publication, pas encore publiées. Le programme marche sur un vrai CPC ([essai n° 3](essai.md)). La ligne « Known issue » sera à retirer quand les sons ne grésilleront plus.*

## English

A wavetable synthesizer for the Amstrad CPC 6128, played from a MIDI keyboard or from the CPC's own keys.

- **112 ready-to-use sounds** in seven banks: essentials, basses, leads, pads, keys, voices and effects, chords.
- **Rich sounds, one note at a time:** two wavetable oscillators, drive, a resonant filter, two envelopes, an LFO, plus a sub and noise. The Z80 computes everything live, 15,625 points per second.
- **Chords of three notes** with the chip's square waves.
- **An editor on the screen**, with every change heard while you play. Sixteen slots on the disk for your own sounds.
- **MIDI:** velocity, pitch and modulation wheels, pedal, programs 1 to 128, filter and envelope controllers.

**You need** a CPC 6128 and, for MIDI, the [CPC-MIDI](https://cpc-midi.slr-ai.com/tutorial.html) build with the STROBE wire. Put version 3.0 of the firmware in the Pro Micro: it is required for chords, and MIDITEST still works with it.

**To start:** copy `cpc-wave-en.dsk` to your Gotek or to a real disk, then type `RUN"WAVE`. On a Gotek with the HxC firmware, always give a new disk image a new name.

**Known issue:** some sounds crackle. This is being improved.

The [user guide](guide.md) explains the rest.

## Français

Un synthé à tables d'ondes pour l'Amstrad CPC 6128, joué au clavier MIDI ou avec les touches du CPC.

- **112 sons prêts à l'emploi** dans sept banques : essentiels, basses, solos, nappes, claviers, voix et effets, accords.
- **Des sons riches, une note à la fois :** deux oscillateurs à tables d'ondes, une saturation, un filtre résonant, deux enveloppes, un LFO, plus une sous-basse et du bruit. Le Z80 calcule tout en direct, 15 625 points par seconde.
- **Des accords de trois notes** avec les carrés de la puce.
- **Un éditeur à l'écran**, où chaque changement s'entend pendant le jeu. Seize places sur la disquette pour tes propres sons.
- **MIDI :** force de frappe, molettes de hauteur et de modulation, pédale, programmes 1 à 128, contrôleurs du filtre et de l'enveloppe.

**Il te faut** un CPC 6128 et, pour le MIDI, le montage de [CPC-MIDI](https://cpc-midi.slr-ai.com/fr/tutoriel.html) avec le fil STROBE. Mets la version 3.0 du firmware dans le Pro Micro : elle est nécessaire pour les accords, et MIDITEST marche toujours avec elle.

**Pour commencer :** copie `cpc-wave-fr.dsk` sur ton Gotek ou sur une vraie disquette, puis tape `RUN"WAVE`. Sur un Gotek avec le firmware HxC, donne toujours un nouveau nom à une nouvelle image.

**Défaut connu :** des sons grésillent. C'est en cours d'amélioration.

Le [mode d'emploi](guide.fr.md) explique le reste.

## Español

Un sintetizador de tablas de ondas para el Amstrad CPC 6128, tocado con un teclado MIDI o con las teclas del CPC.

- **112 sonidos listos para usar** en siete bancos: esenciales, bajos, solos, fondos, teclados, voces y efectos, acordes.
- **Sonidos ricos, una nota a la vez:** dos osciladores de tablas de ondas, una saturación, un filtro resonante, dos envolventes, un LFO, más un subgrave y ruido. El Z80 lo calcula todo en directo, 15 625 puntos por segundo.
- **Acordes de tres notas** con las ondas cuadradas del chip.
- **Un editor en pantalla**, donde cada cambio se oye mientras tocas. Dieciséis lugares en el disco para tus propios sonidos.
- **MIDI:** fuerza de pulsación, ruedas de tono y de modulación, pedal, programas 1 a 128, controladores del filtro y de la envolvente.

**Necesitas** un CPC 6128 y, para el MIDI, el montaje de [CPC-MIDI](https://cpc-midi.slr-ai.com/es/tutorial.html) con el cable STROBE. Pon la versión 3.0 del firmware en el Pro Micro: hace falta para los acordes, y MIDITEST sigue funcionando con ella.

**Para empezar:** copia `cpc-wave-es.dsk` en tu Gotek o en un disco real y escribe `RUN"WAVE`. En un Gotek con el firmware HxC, da siempre un nombre nuevo a cada imagen nueva.

**Defecto conocido:** algunos sonidos chisporrotean. Se está mejorando.

La [guía de uso](guide.es.md) explica el resto.
