<div align="center">

# CPC-Wave

**A wavetable synthesizer for the Amstrad CPC 6128**

Play it from a MIDI keyboard, or from the CPC's own keys.
It comes with 112 ready-made sounds, three-note chords and an editor to make your own.

<img src="docs/img/chargement-en.png" width="50%" alt="The loading picture: a sea of waves under a setting sun"> <img src="docs/img/jeu-en.png" width="48%" alt="The synth while playing: the sounds, both waves, the filter, the envelope, the output and a piano">

🎧 **[Hear the 112 sounds](https://christophecruz.github.io/CPC-Wave/#sounds)** · 💾 **[Download the disk](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-en.dsk)** · 📖 **[Read the user guide](docs/guide.md)**

🇬🇧 English · [🇫🇷 Français](README.fr.md) · [🇪🇸 Español](README.es.md)

</div>

## 🧰 What you need

| To… | You need |
|---|---|
| **hear it** | nothing: every sound plays on [the website](https://christophecruz.github.io/CPC-Wave/) |
| **play it on the CPC's keys** | a CPC 6128, with a Gotek or its own disk drive |
| **play it from a MIDI keyboard** | the same, plus a 6N138 MIDI module, a 5 V Pro Micro, two 470 Ω resistors and a printer port connector |

> **It works on a real CPC 6128** ([the tests](#tests)). V6 changes the whole screen: **it is still waiting for its first run on the real CPC.** Some sounds still crackle: this is being improved.

## 💾 Getting started

1. **Disk.** Copy [`cpc-wave-v6-en.dsk`](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-en.dsk) to your Gotek or to a real disk. It also comes in [French](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-fr.dsk) and [Spanish](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-es.dsk).
2. **Start.** Type `RUN"WAVE`. The synth appears after about twenty seconds.
3. **Play.** The bottom row of the keyboard plays the white notes. `↑` `↓` select a sound, `←` `→` a bank. `f2` to `f5` open its settings, `f6` saves it.

**To play from a MIDI keyboard**, do this first:

1. **Wiring.** Connect the module and the Pro Micro to the printer port, as shown [below](#wiring). The CPC is neither opened nor modified.
2. **Firmware.** Unzip [`promicro-v3.0.zip`](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/promicro-v3.0.zip), open `promicro.ino` in the Arduino IDE, select the “Arduino Leonardo” board and upload. Chords need this version 3.0.
3. **Power.** Turn on the Pro Micro, then type `RUN"WAVE`. `MIDI:ON` shows at the top of the screen.

On a Gotek with the HxC firmware, [always give a new disk image a new name](docs/guide.md#gotek): otherwise loading may fail.

## 🎹 What it can do

| ![A chord sound: three voices, three notes](docs/img/accords-en.png) | ![The filter page](docs/img/reglages-en.png) | ![The page that saves a sound](docs/img/enregistrer-en.png) |
|---|---|---|
| **Three-note chords**, with the chip's square waves. | **Every setting on the screen.** You hear and see each change while you play. | **Your own sounds**, saved on the disk: sixteen slots. |

- **Rich sounds, one note at a time:** two wavetable oscillators, drive, a resonant filter, two envelopes and an LFO.
- **It follows your keyboard:** velocity, pitch and modulation wheels, pedal, programs 1 to 128.
- **It answers quickly:** 11 to 14 ms from key to sound, 4 to 6 ms for chords (median values, in simulation).

## 🎵 The sound banks

| No. | Bank | For |
|---|---|---|
| 1 | Essentials | a good start: one sound of each kind |
| 2 | Basses | acid, FM, wobble, sub… |
| 3 | Leads | playing a tune |
| 4 | Pads | long notes that keep moving |
| 5 | Keys | pianos, organs, bells |
| 6 | Voices, FX | vowels, wind, sirens, lasers |
| 7 | Chords | three notes at once |
| 8 | User | your own sounds |

Two reference pages: [the 112 sounds](docs/sounds.md), with what the wheel does on each one, and [the settings of a sound](docs/settings.md).

<a id="wiring"></a>

## 🔌 The wiring

![Wiring diagram: MIDI keyboard, 6N138 module, Pro Micro and printer port of the CPC 6128](docs/img/cablage-en.png)

| From | To | |
|---|---|---|
| Pro Micro **VCC** | module **VCC** | 5 V |
| Pro Micro **GND** | module **GND** | ground |
| module **RX** | Pro Micro **RXI** (pin 0) | the notes from the keyboard |
| Pro Micro **GND** | CPC, any pin from **19 to 26** | ground |
| Pro Micro **TXO** (pin 1) | CPC **11** (BUSY), through 470 Ω | the notes, when the CPC asks for them |
| CPC **1** (STROBE), through 470 Ω | Pro Micro **2** | **the CPC's request** |

It is the build of [CPC-MIDI](https://cpc-midi.slr-ai.com/tutorial.html), whose tutorial shows every step. **The STROBE wire, optional there, is required here.**

## 🧠 How it works

The CPC's sound chip can only make square waves and noise. But it has a volume control: change it 15,625 times per second, and you can draw any wave you like.

- **Everything is computed live.** While one wave plays, the Z80 computes the next one, filter included.
- **The CPC asks for the notes.** It cannot listen to a MIDI line while it plays. The Pro Micro keeps the notes and hands them over when the CPC sends a pulse on STROBE.

To go further (in French): [the sound engine](docs/moteur.md) and [the link with the Pro Micro](docs/liaison.md).

<a id="tests"></a>

## 🧪 The tests

| | What was tested | On the real CPC 6128 |
|---|---|---|
| 1 | [The engine](docs/essai-1/README.md), with six demos computed beforehand | 🟢 same sound as the simulation (24 December 2026) |
| 2 | The synth with a MIDI keyboard, sixteen sounds | 🟢 it works (29 December 2026) |
| 3 | [The banks, the editor, the chords](docs/essai.md) | 🟢 it works, but some sounds crackle (30 December 2026) |
| 4 | The same sounds with less crackle (V5) | 🟢 less crackle, but still some (30 December 2026) |
| 5 | The new screen, in the style of SEQ-16 (V6) | ⏳ still to be tried |

The automatic tests compare the simulated Z80 with a separate model, point by point. The real disk also runs in the Caprice32 emulator, with the original ROMs.

<a id="dev"></a>

## 🛠️ For developers

You need [RASM](https://github.com/EdouardBERGE/rasm), Python with `numpy` and `z80`, and the [CPC-DISK](https://github.com/ChristopheCruz/CPC-DISK) project in the folder next to this one.

```bash
RASM=/path/to/rasm PYTHON=python3 ./build.sh     # the three disks (Linux, or WSL on Windows)

python tools/test_moteur.py       # the rich sounds, compared with the model
python tools/test_accords.py      # the chords
python tools/test_filtre.py       # the filter never overflows
python tools/test_tranches.py     # one point every 64 µs, on every path
python tools/test_ecran.py        # the screen pixel by pixel, the settings, the keys
python tools/test_disque.py       # the disk, from RUN"WAVE to saving a sound
python tools/test_liaison.py      # the firmware, in a simulated Pro Micro
python tools/test_ensemble.py     # the whole chain: MIDI bytes, Pro Micro, disk, CPC
python tools/test_docs.py         # links, pictures, reference pages
python tools/test_site.py         # the website
```

`test_liaison` and `test_ensemble` also need `node` and `avr8js` (`npm install avr8js`, then `AVR8JS` = its folder).

The website is made from this repository: `tools/gen_audio.py` records the 112 sounds with the real engine, `tools/gen_site.py` writes the pages.

| Folder | Contents |
|---|---|
| `build/` | the ready-to-use disks, one per language |
| `promicro/` | the Pro Micro firmware (Arduino) |
| `src/` | the CPC program (Z80 assembly, rasm); `moteur.asm` is written by `tools/gen_moteur.py` |
| `tools/` | the sounds, what builds the disk and the website, the simulated CPC and the tests |
| `docs/` | the user guide, the references, the technical notes and the website |

## 🔗 More CPC projects

- **[SEQ-16](https://seq16.slr-ai.com/):** a 4-voice chiptune sequencer, to compose your own songs on the CPC ([code](https://github.com/ChristopheCruz/CPC-SEQ-16)).
- **[CPC-MIDI](https://cpc-midi.slr-ai.com/):** play the CPC's sound chip from a MIDI keyboard. CPC-Wave uses the same wiring, plus the STROBE wire ([code](https://github.com/ChristopheCruz/CPC-MIDI)).
- **[CPC DISK](https://github.com/ChristopheCruz/CPC-DISK):** a disk editor for your PC. It opens and edits `.dsk` images, and prepares the USB stick of a Gotek ([overview](https://seq16.slr-ai.com/#pc)).

## 📜 Licence

[MIT](LICENSE). The titles use Press Start 2P and the website also uses VT323, both under the OFL ([1](docs/OFL-PressStart2P.txt), [2](docs/OFL-VT323.txt)).

The idea comes from wavetable synths such as Serum, a product of Xfer Records. This project is not connected with them and contains nothing from their software. Amstrad, Schneider, CPC and Arduino are trademarks of their respective owners.
