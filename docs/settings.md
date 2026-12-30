# The settings of a sound

**English** · [Français](settings.fr.md) · [Español](settings.es.md)

f2 to f6 open the pages of the current sound. You can keep playing: every change is heard at once. The names are those on the screen.

| Key | Effect |
|---|---|
| ↑ ↓ | select a setting |
| ← → | change its value; faster if you hold the key down, in steps of ten with SHIFT |
| DEL | go back to the original sound |
| f1 or ESC | go back to playing |

The path of the sound: the two oscillators are added, then go through the drive, the filter and the volume. The second envelope and the LFO make no sound: they move everything else.

## The rich sounds (banks 1 to 6)

### f2. WAVE

Two oscillators each read one frame of a wave. A family is a series of frames: moving through it changes the tone. MOTION moves the frame being read, during the note; two units make one frame. In MOTION, the LFO, ENVELOPE 2 and WHEEL settings, ignoring their signs, cannot exceed 63 together.

![The WAVE page](img/ondes-en.png)

| Heading | Setting | What it does | Values |
|---|---|---|---|
| **WAVE A** | FAMILY | the family of frames of oscillator A (see [the waves](#ondes)) | 11 families |
|  | FRAME | the starting frame, within that family | depends on the family |
| **WAVE B** | FAMILY | the family of oscillator B | 11 families |
|  | FRAME | its starting frame | depends on the family |
|  | FOLLOW A | B's frame moves along with A's | OFF · ON |
|  | OCTAVE | +1: B plays one octave higher | 0 · +1 |
|  | DETUNE | the detune between A and B, in beats per second | 0.06 to 6.6 Hz or - |
|  | PHASE | the offset of B; 32 is half a turn. With the SAW and SAW - waves, it is the pulse width | 0 to 63 |
|  | LFO > PHASE | how much the LFO moves that offset | -63 to +63 |
| **MOTION** | LFO | the LFO moves it | -63 to +63 |
|  | ENVELOPE 2 | the second envelope moves it | -63 to +63 |
|  | WHEEL | the modulation wheel moves it | -63 to +63 |
|  | NOTE | the pitch of the note moves it | -32 to +32 |
| **A + B** | DRIVE | the drive, before the filter | OFF · SOFT · HARD · FOLD |

### f3. FILTER

One step of cutoff is a little more than a semitone. In FILTER, the LFO, ENVELOPE 2 and WHEEL settings, ignoring their signs, cannot exceed 63 together.

![The FILTER page](img/reglages-en.png)

| Heading | Setting | What it does | Values |
|---|---|---|---|
| **FILTER** | TYPE | LOW: what lies below the cutoff goes through; BAND: only what surrounds it | LOW · BAND |
|  | CUTOFF | the cutoff frequency; 54: the filter is open | 0 to 54 |
|  | RESONANCE | the resonance: the bump at the cutoff | 0 to 14 |
|  | ENVELOPE 2 | what the second envelope adds to the cutoff | -63 to +63 |
|  | LFO | what the LFO adds to it | -63 to +63 |
|  | WHEEL | what the modulation wheel adds to it | -63 to +63 |
|  | VELOCITY | what a hard key press adds to it | -40 to +40 |
|  | TRACKING | how much the cutoff follows the pitch of the note; 27: fully | 0 to 27 |
| **ENVELOPE 2** | ATTACK | the rise of the second envelope | 1.0 ms to 16 s |
|  | DECAY | its fall | 1.0 ms to 16 s |
|  | SUSTAIN | its sustain level | 0 to 63 |
|  | RELEASE | its end, once the key is released | 1.0 ms to 16 s |

### f4. VOL

![The VOL page](img/volume-en.png)

| Heading | Setting | What it does | Values |
|---|---|---|---|
| **ENVELOPE** | ATTACK | the time to reach full volume | 1.0 ms to 16 s |
|  | DECAY | the time to fall to the sustain level | 1.0 ms to 16 s |
|  | SUSTAIN | the volume while the key is held, in dB; OFF: the sound dies away by itself | 0 to -47 dB or OFF |
|  | RELEASE | the time to fade once the key is released | 1.0 ms to 16 s |
| **LEVEL** | VOLUME | the volume reduction, in dB | 0 to -30 dB |
|  | VELOCITY | how much a soft key press lowers the volume | 0 to 63 |
|  | GAIN | the strength of the signal sent to the chip; too strong, and the peaks are clipped | LOW · MEDIUM · HIGH |
| **SUB BASS** | VOLUME | the volume of the sub, a square wave on another channel of the chip | 0 to 15 |
|  | OCTAVE | -1: it plays one octave lower | 0 · -1 |
| **NOISE** | VOLUME | the volume of the noise, on the last channel of the chip | 0 to 15 |
|  | GRAIN | the noise goes from the finest (0) to the deepest (31) | 0 to 31 |
|  | LENGTH | its length after the attack; -: as long as the note | 1.0 ms to 16 s or - |

### f5. LFO

![The LFO page](img/lfo-en.png)

| Heading | Setting | What it does | Values |
|---|---|---|---|
| **LFO** | SPEED | the speed of the LFO, in cycles per second | 0.06 to 31 Hz |
|  | SHAPE | its shape; SQUARE: it jumps between two values, RANDOM: it jumps at random | SINE · TRIANG. · UP · DOWN · SQUARE · RANDOM |
|  | RETRIGGER | ON: it starts again on every note | OFF · ON |
|  | FADE IN | the time it takes to reach full strength at the start of each note | 1.0 ms to 16 s |
| **VIBRATO** | DEPTH | the depth of the vibrato; 63: one semitone | 0 to 63 |
|  | WHEEL | the vibrato added by the modulation wheel | 0 to 63 |
| **TREMOLO** | DEPTH | the depth of the tremolo, in steps of 1.5 dB | 0 to 16 |
| **NOTE** | TRANSPOSE | the pitch, in semitones | -24 to +24 |
|  | GLIDE | the time per semitone to glide from one tied note to the next; -: no glide | 1.0 to 128 ms or - |
|  | LEGATO | ON: the envelopes do not restart between two tied notes | OFF · ON |

<a id="ondes"></a>

### The waves

The first two families go together, and so do the other nine: moving from one group to the other changes both oscillators.

| Family | Frames | What it is |
|---|---|---|
| BASIC | 32 | from the roundest to the richest: sine, triangle, saw, square, pulse |
| FM | 32 | frequency modulation, from the purest to the most metallic |
| VOICE | 32 | vowels: ah, ay, ee, oh, oo |
| SAW | 8 | a saw that gets softer and softer, for high notes |
| SAW - | 8 | the same, upside down; with SAW on the other oscillator, it makes a pulse |
| 4 CYC | 1 | four cycles: the root of a major chord, with CHORD on the other oscillator |
| CHORD | 1 | the two other notes of that chord |
| 2 CYC | 1 | two cycles: the root of a fifth, with 3 CYC on the other oscillator |
| 3 CYC | 1 | the other note of that fifth |
| ORGAN | 4 | an organ, with more and more drawbars |
| BELL | 8 | a bell, more and more metallic |

## The chord sounds (bank 7)

Each note is a square wave on its own channel of the chip: no wavetables and no filter.

### f2. ARP

| Heading | Setting | What it does | Values |
|---|---|---|---|
| **ARPEGGIO** | NOTES | four pitches played in a loop (see [the patterns](#motifs)) | OFF · 8 · 8 8 · 5 8 · MINOR · MAJOR · 8 -8 · TRILL |
|  | SPEED | how many times the pattern plays per second | 0.06 to 31 Hz |
| **JUMP** | START | the note starts this many semitones away from its pitch, then joins it | -24 to +24 |
|  | LENGTH | the time it takes to get there | 1.0 ms to 16 s |
| **NOTE** | DETUNE | the spread between the three voices, in sixteenths of a semitone | 0 to 15 |
|  | TRANSPOSE | the pitch, in semitones | -24 to +24 |

### f3. NOISE

| Heading | Setting | What it does | Values |
|---|---|---|---|
| **NOISE** | MODE | noise on the attack: with the note, or alone in its place | OFF · WITH · ONLY |
|  | GRAIN | the noise goes from the finest (0) to the deepest (31) | 0 to 31 |
|  | LENGTH | its length after the attack; -: as long as the note | 1.0 ms to 16 s or - |

### f4. VOL

| Heading | Setting | What it does | Values |
|---|---|---|---|
| **ENVELOPE** | ATTACK | the time to reach full volume | 1.0 ms to 16 s |
|  | DECAY | the time to fall to the sustain level | 1.0 ms to 16 s |
|  | SUSTAIN | the volume while the key is held, in dB; OFF: the sound dies away by itself | 0 to -47 dB or OFF |
|  | RELEASE | the time to fade once the key is released | 1.0 ms to 16 s |
| **LEVEL** | VOLUME | the volume reduction, in dB | 0 to -30 dB |
|  | VELOCITY | how much a soft key press lowers the volume | 0 to 63 |

### f5. LFO

| Heading | Setting | What it does | Values |
|---|---|---|---|
| **LFO** | SPEED | the speed of the LFO, in cycles per second | 0.06 to 31 Hz |
|  | SHAPE | its shape; SQUARE: it jumps between two values, RANDOM: it jumps at random | SINE · TRIANG. · UP · DOWN · SQUARE · RANDOM |
|  | RETRIGGER | ON: it starts again on every note | OFF · ON |
|  | FADE IN | the time it takes to reach full strength at the start of each note | 1.0 ms to 16 s |
| **VIBRATO** | DEPTH | the depth of the vibrato; 63: one semitone | 0 to 63 |
|  | WHEEL | the vibrato added by the modulation wheel | 0 to 63 |
| **TREMOLO** | DEPTH | the depth of the tremolo, in steps of 1.5 dB | 0 to 16 |

<a id="motifs"></a>

### The patterns

| Pattern | Starting from C |
|---|---|
| 8 | C, C (high), C, C (high) |
| 8 8 | C, C (high), C (higher), C (high) |
| 5 8 | C, G, C (high), G |
| MINOR | C, Eb, G, C (high) |
| MAJOR | C, E, G, C (high) |
| 8 -8 | C, C (high), C, C (low) |
| TRILL | C, C#, C, C# |

## f6. DISK

This page saves the sound to the disk, in one of the sixteen slots of bank 8 ([user guide, part 10](guide.md#save)).

| Key | Effect |
|---|---|
| ↑ ↓ | select the slot; what is there will be replaced |
| COPY | write the name, ten letters at most; ENTER when done |
| ENTER | save |
| DEL | go back to the original sound |

*Page written by [tools/gen_docs.py](../tools/gen_docs.py), from the program.*
