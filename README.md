<div align="center">

![CPC-WAVE: a sea of waves under a setting sun](docs/img/chargement-en.png)

```
Ready
RUN"WAVE
█
```

**A wavetable synthesizer for the Amstrad CPC 6128, played from a MIDI keyboard.**
The Z80 computes the wave while you play: two oscillators, a resonant filter, two envelopes and an LFO. 112 sounds are ready to use, and an editor lets you make your own.

![Platform](https://img.shields.io/badge/Amstrad-CPC%206128-000080?style=flat-square&labelColor=FFFF00)
![Engine](https://img.shields.io/badge/15%2C625%20points-per%20second-000080?style=flat-square&labelColor=00FFFF)
![Sounds](https://img.shields.io/badge/112%20sounds-ready%20to%20play-000080?style=flat-square&labelColor=FF8000)
![Language](https://img.shields.io/badge/Z80-rasm%20assembler-000080?style=flat-square&labelColor=00FF00)
![Firmware](https://img.shields.io/badge/firmware-Pro%20Micro%20v3.0-000080?style=flat-square&labelColor=FF00FF)

🇬🇧 English · [🇫🇷 Français](README.fr.md) · [🇪🇸 Español](README.es.md)

📖 **[The user guide](docs/guide.md)** · 🎵 [The 112 sounds](docs/sounds.md) · 🎛️ [The editor's settings](docs/settings.md)

</div>

> **Where are we?** The synth has been playing on a real CPC 6128 since 29 December 2026. The sound banks, the editor and the chords came later: so far they have only run in simulation ([the tests](#tests)).

## 🎹 What it can do

| ![A rich sound while playing: both waves, the filter, the envelopes, the output](docs/img/jeu-en.png) | ![A chord sound: three voices, three notes](docs/img/accords-en.png) |
|---|---|
| **Rich sounds, one note at a time.** The screen shows the waves, the filter and the envelopes as they are computed. | **Three-note chords**, with the chip's square waves, a pattern and a vibrato. |
| ![The editor, filter page](docs/img/reglages-en.png) | ![The page that saves a sound](docs/img/enregistrer-en.png) |
| **An editor.** RETURN opens it, and you hear every change while you play. | **Your sounds on the disk.** Sixteen slots, in a bank of your own. |

- **It answers quickly:** 11 to 14 ms from key to sound, 3 to 5 ms for chords (median values, in simulation).
- **It follows your keyboard:** velocity, pitch and modulation wheels, pedal, programs 1 to 128.
- **It also plays without any hardware**, from the CPC's own keys.
- **It comes in three languages:** English, French and Spanish.

## 🎵 The sound banks

| Key | Bank | For |
|---|---|---|
| `f1` | Essentials | a good start: one sound of each kind |
| `f2` | Basses | acid, FM, wobble, sub… |
| `f3` | Leads | playing a tune |
| `f4` | Pads | long notes that keep moving |
| `f5` | Keys | pianos, organs, bells |
| `f6` | Voices, FX | vowels, wind, sirens, lasers |
| `f7` | Chords | three notes at once |
| `f8` | User | your own sounds |

The full list, with what the wheel does on each one: [the 112 sounds](docs/sounds.md).

## 🔌 The wiring

It is the [CPC-MIDI](https://cpc-midi.slr-ai.com/tutorial.html) build, **plus the STROBE wire**, which is required here.

| From | To | |
|---|---|---|
| Pro Micro **VCC** | module **VCC** | 5 V |
| Pro Micro **GND** | module **GND** | ground |
| module **RX** | Pro Micro **RXI** (pin 0) | notes from the keyboard |
| Pro Micro **GND** | CPC, any pin from **19 to 26** | ground |
| Pro Micro **TXO** (pin 1) | CPC **11** (BUSY), through 470 Ω | the notes, when the CPC asks for them |
| CPC **1** (STROBE), through 470 Ω | Pro Micro **2** | **the CPC's request** |

## 💾 Getting started

1. **Firmware.** Put [`promicro/promicro.ino`](promicro/promicro.ino) in the Pro Micro with the Arduino IDE (“Arduino Leonardo” board). Chords need version 3.0.
2. **Disk.** Copy [`cpc-wave-en.dsk`](build/cpc-wave-en.dsk) to your Gotek or to a real disk. It also exists in [French](build/cpc-wave-fr.dsk) and [Spanish](build/cpc-wave-es.dsk). On a Gotek with the HxC firmware, [always give it a new name](docs/guide.md#gotek).
3. **Start.** Power the Pro Micro, then type `RUN"WAVE`.
4. **Play.** `f1` to `f8` select a bank, `↑` `↓` a sound. Off you go!

📖 **[The user guide](docs/guide.md)** covers every step, and what to do if something goes wrong.

## 🧠 How it works

The CPC's sound chip can only make square waves and noise. But it has a volume control: change it 15,625 times per second, and you can draw any wave you like.

- **Everything is computed live.** While one wave plays, the Z80 computes the next one, filter included. Not a single point is missing, even when the screen is moving.
- **No hiss.** Each wave holds a whole number of cycles of the note and plays in a loop.
- **The CPC asks for the notes.** It cannot listen to a MIDI line while it plays. The Pro Micro keeps the notes and hands them over when the CPC sends a pulse on STROBE.

To go further (in French): [the sound engine](docs/moteur.md) and [the link with the Pro Micro](docs/liaison.md).

<a id="tests"></a>

## 🧪 The tests

| | What was tested | On the real CPC 6128 |
|---|---|---|
| 1 | [The engine](docs/essai-1/README.md), with six demos computed beforehand | 🟢 same sound as the simulation (24 December 2026) |
| 2 | The synth with a MIDI keyboard, sixteen sounds | 🟢 it works (29 December 2026) |
| 3 | [The banks, the editor, the chords](docs/essai.md) | ⚪ to do |

The automatic tests compare the simulated Z80 with a separate model, point by point. The real disk also runs in the Caprice32 emulator, with the original ROMs.

## 🛠️ Building and testing

You need [RASM](https://github.com/EdouardBERGE/rasm), Python with `numpy` and `z80`, and the [CPC-DISK](https://github.com/ChristopheCruz/CPC-DISK) project in the folder next to this one.

```bash
RASM=/path/to/rasm PYTHON=python3 ./build.sh     # the three disks (Linux, or WSL on Windows)

python tools/test_moteur.py       # the rich sounds, compared with the model
python tools/test_accords.py      # the chords
python tools/test_filtre.py       # the filter never overflows
python tools/test_tranches.py     # one point every 64 µs, on every path
python tools/test_ecran.py        # the screen pixel by pixel, the editor, the keys
python tools/test_disque.py       # the disk, from RUN"WAVE to saving a sound
python tools/test_liaison.py      # the firmware, in a simulated Pro Micro
python tools/test_ensemble.py     # the whole chain: MIDI bytes, Pro Micro, disk, CPC
python tools/test_docs.py         # links, pictures, reference pages
```

`test_liaison` and `test_ensemble` also need `node` and `avr8js` (`npm install avr8js`, then `AVR8JS` = its folder).

## 📁 Layout

| Folder | Contents |
|---|---|
| `build/` | the ready-to-use disks, one per language |
| `promicro/` | the Pro Micro firmware (Arduino) |
| `src/` | the CPC program (Z80 assembly, rasm); `moteur.asm` is written by `tools/gen_moteur.py` |
| `tools/` | the sounds, what builds the disk, the simulated CPC and the tests |
| `docs/` | the user guide, the references, the technical notes |

See also [CPC-MIDI](https://github.com/ChristopheCruz/CPC-MIDI), the MIDI interface, [SEQ-16](https://github.com/ChristopheCruz/CPC-SEQ-16), the chiptune sequencer, and [CPC-DISK](https://github.com/ChristopheCruz/CPC-DISK), the disk editor.

## 📜 Licence

[MIT](LICENSE). The letters of the title come from Press Start 2P, under the [OFL](docs/OFL-PressStart2P.txt).

The idea comes from wavetable synths such as Serum, a product of Xfer Records. This project is not connected with them and contains nothing from their software. Amstrad, Schneider, CPC and Arduino are trademarks of their respective owners.
