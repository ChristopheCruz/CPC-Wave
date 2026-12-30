# User guide

**English** · [Français](guide.fr.md) · [Español](guide.es.md)

CPC-Wave is a synthesizer for the Amstrad CPC 6128. You play it with a MIDI keyboard, or with the CPC's own keys.

![The synth while playing](img/jeu-en.png)

## 1. The hardware

- A CPC 6128: the 128K are required.
- The [CPC-MIDI](https://cpc-midi.slr-ai.com/tutorial.html) build: a MIDI module and a Pro Micro, on the printer port.
- **The STROBE wire is required here:** printer port pin 1, a 470 Ω resistor, Pro Micro pin 2. MIDITEST could do without it.

Without this build the synth still works: the CPC's keys play the notes.

## 2. Updating the Pro Micro

**Chords from the MIDI keyboard need version 3.0.** With 2.0 everything else works, but a chord sound plays only one note at a time. MIDITEST works with both.

1. Connect the Pro Micro to the PC by USB.
2. Open [promicro/promicro.ino](../promicro/promicro.ino) in the Arduino IDE.
3. In **Tools**, select the **Arduino Leonardo** board and its port.
4. Click **Upload**.
5. Open the serial monitor and type `c`. The answer must start with `CPC-MIDI v3.0`.

With `arduino-cli`, replace COM10 with your port:

```
arduino-cli upload -b arduino:avr:leonardo -p COM10 -i promicro/promicro-v3.0.hex
```

If the IDE cannot see the board, connect RST to GND twice in a row: it then waits for a program for 8 seconds.

<a id="gotek"></a>

## 3. Putting the disk on a Gotek

The disk comes in three languages: `cpc-wave-en.dsk`, `cpc-wave-fr.dsk` and `cpc-wave-es.dsk`.

With the HxC firmware, the Gotek remembers **where** each image is on the USB stick, not its name. If you replace an image with another of the same name, reading becomes unpredictable: one program may work and another may not ([explanation](https://github.com/keirf/flashfloppy/wiki/Image-Navigation-Modes)).

1. Copy the disk to the stick **under a new name**, without overwriting the old one.
2. On the CPC, open the HxC loader: `RUN"HXC`.
3. Choose a slot with Ctrl + left or right arrow.
4. Go to the new image and press SPACE.
5. Press ESC, then Y when it asks “Save ?”.

If you did replace an image, repeat steps 2 to 5 before using it.

## 4. Starting

1. Power the Pro Micro.
2. Type `RUN"WAVE`. The picture below appears, then the synth, after about twenty seconds. The version number is at the top right, and a bar moves along under the picture.
3. Look at the **MIDI** light, at the top right. It fills in as soon as the Pro Micro answers.

![The loading screen](img/chargement-en.png)

If a file cannot be read, the loader tries four times, then shows its name and the error. On a Gotek, select the image again ([part 3](#gotek)).

Until the Pro Micro receives something from the MIDI keyboard, it plays C, E, G every 4 seconds. This is normal, and a handy way to check the wiring.

## 5. Choosing a sound

The synth has **112 ready-to-use sounds**, in seven banks of sixteen. The eighth bank is for yours.

| Key | Bank | MIDI programs |
|---|---|---|
| f1 | Essentials | 1 to 16 |
| f2 | Basses | 17 to 32 |
| f3 | Leads | 33 to 48 |
| f4 | Pads | 49 to 64 |
| f5 | Keys | 65 to 80 |
| f6 | Voices, FX | 81 to 96 |
| f7 | Chords | 97 to 112 |
| f8 | User | 113 to 128 |

- **On the CPC:** f1 to f8 (the numeric keypad) select the bank, TAB goes to the next one, ↑ and ↓ select the sound.
- **On the MIDI keyboard:** programs 1 to 128.

The full list, with what the wheel does on each sound: [the 112 sounds](sounds.md).

## 6. Playing from the MIDI keyboard

| Gesture | Effect |
|---|---|
| A key | The note. The harder you play, the louder the sound, and often the brighter. |
| A second key without releasing the first | The new note takes over. Some sounds glide from one to the other. |
| Pitch wheel | Two semitones up or down. |
| Modulation wheel | Opens the filter, changes the wave or adds vibrato, depending on the sound. |
| Pedal | Holds the notes. |

Releasing the last key stops the sound, even if others are still held. Chords are the exception: each note has its own voice there.

If your keyboard has knobs, they work too: volume (controller 7), resonance (71), release (72), attack (73), filter cutoff (74). All MIDI channels are received.

## 7. Playing chords

![Three voices, three notes](img/accords-en.png)

The sounds of bank 7 play **up to three notes at once**, one per channel of the sound chip. A fourth key takes the place of the oldest note.

These sounds are simpler than the others: square waves, with no wavetables and no filter. They have their envelope, a vibrato, a short repeating pattern, a pitch jump at the start and noise on the attack.

## 8. Playing with the CPC's keys

- **Bottom row of the keyboard:** the white notes, starting from a C. The row just above plays the black ones.
- **Row under the digits:** the next octave. The digits play the black notes.
- **← and →:** one octave down, one octave up.
- **SPACE:** silences the sound.
- **ESC:** quits. The synth asks first: ESC again restarts the CPC, SPACE stays.

## 9. Editing a sound

![The editor, filter page](img/reglages-en.png)

**RETURN** opens the editor on the current sound. You can keep playing: every change is heard at once.

| Key | Effect |
|---|---|
| ↑ ↓ | select a setting |
| ← → | change its value; faster if you hold the key |
| f1 to f7, or TAB | change page (f1 to f5 for a chord sound) |
| ESC | close the editor |

A star after the name is a reminder that the sound has changed. It stays that way until you select another one.

Every setting is explained in [the editor's settings](settings.md).

## 10. Saving a sound

![The “Sound” page](img/enregistrer-en.png)

1. Keep the synth's disk in drive A. It must not be write-protected.
2. In the editor, go to the last page (**f7**, or **f5** for a chord sound).
3. To change the name, press RETURN on the first line, type, then RETURN. Ten letters at most.
4. Choose a **slot**, from 1 to 16. The line below shows what is already there, and will be replaced.
5. Go to **Save** and press RETURN.

The sound stops for three to six seconds while the disk is written. The message “Saved!” confirms it. The sound is now in bank 8, and will be there next time you start.

The original sounds never change. **Undo edits** cancels your changes.

To take your sounds to a new version of the synth, copy the file `USER.BNK` from one disk to the other.

## 11. The screen

- **Osc A, Osc B:** the frame read by each oscillator. It changes as the sound moves through its waves.
- **Filter:** what goes through, from low on the left to high on the right. The bump is the resonance.
- **Vol, Env, LFO:** the volume, the second envelope and the LFO, one over the other.
- **Output:** the wave sent to the chip.
- **Voice 1, 2, 3:** for a chord sound, the square wave of each voice; their volumes are in the fourth frame.
- **Piano:** the notes being played.

## 12. If it does not work

| What you see | What to check |
|---|---|
| “This file cannot be read or is damaged.” | On an HxC Gotek, select the image again ([part 3](#gotek)). |
| The MIDI light stays empty | Is the Pro Micro powered? Does it have version 3.0? Is the STROBE wire connected? |
| The light is on, but there are no notes | Does the RX light of the Pro Micro blink when you play? If not, look at the MIDI module or its cable. |
| A chord sound plays only one note | The Pro Micro still has version 2.0 ([part 2](#2-updating-the-pro-micro)). |
| “Protected” when saving | Remove the write protection of the disk, or of the image on the USB stick. |
| “No disk” | Drive A is empty, or no image is selected on the Gotek. |
| “No USER.BNK” | This is not the synth's disk. |
| “Disk error” | Writing failed. Try again, or use a copy of the disk. |
| “This program needs a 128K CPC (6128).” | The program does not run on a 464 or a 664. |

To make sure of the STROBE wire: while the synth is running, type `c` several times in the serial monitor. The number of pulses (`impulsions`) must go up.
