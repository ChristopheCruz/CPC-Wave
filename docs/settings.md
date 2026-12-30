# The editor's settings

**English** · [Français](settings.fr.md) · [Español](settings.es.md)

RETURN opens the editor on the current sound. f1 to f7 select a page, ↑↓ a setting, ←→ change its value. The names are those on the screen.

The path of the sound: the two oscillators are added, then go through the drive, the filter and the volume. The second envelope and the LFO make no sound: they move everything else.

## The rich sounds (banks 1 to 6)

### f1. Waves

Two oscillators each read one frame of a wave. A family is a series of frames: moving through it changes the tone.

| Setting | What it does | Values |
|---|---|---|
| Wave A | the family of frames of oscillator A (see [the waves](#ondes)) | 11 families |
| Frame A | the starting frame, within that family | depends on the family |
| Wave B | the family of oscillator B | 11 families |
| Frame B | its starting frame | depends on the family |
| B link | B's frame moves along with A's | off · on |
| Oct. B | +1: B plays one octave higher | 0 · +1 |
| Detune | the detune between A and B, in beats per second | 0.06 to 6.6 Hz or - |
| Phase B | the offset of B; 32 is half a turn. With the “saw” and “saw-” waves, it is the pulse width | 0 to 63 |
| LFO>Ph. | how much the LFO moves that offset | -63 to +63 |
| Drive | the drive, before the filter | off · soft · hard · fold |

### f2. Motion

What moves the frame being read, during the note. Two units make one frame. The first three settings, ignoring their signs, cannot exceed 63 together.

| Setting | What it does | Values |
|---|---|---|
| LFO | by the LFO | -63 to +63 |
| Env. 2 | by the second envelope | -63 to +63 |
| Wheel | by the modulation wheel | -63 to +63 |
| Note | by the pitch of the note | -32 to +32 |

### f3. Filter

One step of cutoff is a little more than a semitone. Env. 2, LFO and Wheel, ignoring their signs, cannot exceed 63 together.

| Setting | What it does | Values |
|---|---|---|
| Type | low: what lies below the cutoff goes through; band: only what surrounds it | low · band |
| Cutoff | the cutoff frequency; 54: the filter is open | 0 to 54 |
| Reson. | the resonance: the bump at the cutoff | 0 to 14 |
| Env. 2 | what the second envelope adds to the cutoff | -63 to +63 |
| LFO | what the LFO adds to it | -63 to +63 |
| Wheel | what the modulation wheel adds to it | -63 to +63 |
| Veloc. | what a hard key press adds to it | -40 to +40 |
| Track | how much the cutoff follows the pitch of the note; 27: fully | 0 to 27 |

### f4. Envelopes

| Setting | What it does | Values |
|---|---|---|
| Attack | the time to reach full volume | 1.0ms to 16s |
| Decay | the time to fall to the sustain level | 1.0ms to 16s |
| Sustain | the volume while the key is held, in dB; “off”: the sound dies away by itself | 0 to -47 or off |
| Release | the time to fade once the key is released | 1.0ms to 16s |
| Attack2 | the rise of the second envelope | 1.0ms to 16s |
| Decay 2 | its fall | 1.0ms to 16s |
| Sust. 2 | its sustain level | 0 to 63 |
| Releas2 | its end, once the key is released | 1.0ms to 16s |

### f5. LFO, note

| Setting | What it does | Values |
|---|---|---|
| LFO Hz | the speed of the LFO, in cycles per second | 0.06 to 31 Hz |
| Shape | its shape; the last three: it falls, it jumps between two values, it jumps at random | sine · tri · up · down · squar · rand |
| Retrig | “on”: it starts again on every note | off · on |
| Fade in | the time it takes to reach full strength at the start of each note | 1.0ms to 16s |
| Vibrato | the depth of the vibrato; 63: one semitone | 0 to 63 |
| Vib.whl | the vibrato added by the modulation wheel | 0 to 63 |
| Tremolo | the depth of the tremolo, in steps of 1.5 dB | 0 to 16 |
| Transp. | the pitch, in semitones | -24 to +24 |
| Glide | the time per semitone to glide from one tied note to the next; “-”: no glide | 1.0ms to 128ms or - |
| Legato | “on”: the envelopes do not restart between two tied notes | off · on |

### f6. Levels

| Setting | What it does | Values |
|---|---|---|
| Volume | the volume reduction, in dB | 0 to -30 |
| Veloc. | how much a soft key press lowers the volume | 0 to 63 |
| Gain | the strength of the signal sent to the chip; too strong, and the peaks are clipped | low · mid · high |
| Sub | the volume of the sub, a square wave on another channel of the chip | 0 to 15 |
| Sub oct | -1: it plays one octave lower | 0 · -1 |
| Noise | the volume of the noise, on the last channel of the chip | 0 to 15 |
| Grain | the noise goes from the finest (0) to the deepest (31) | 0 to 31 |
| Length | its length after the attack; “-”: as long as the note | 1.0ms to 16s or - |

<a id="ondes"></a>

### The waves

The first two families go together, and so do the other nine: moving from one group to the other changes both oscillators.

| Family | Frames | What it is |
|---|---|---|
| basic | 32 | from the roundest to the richest: sine, triangle, saw, square, pulse |
| FM | 32 | frequency modulation, from the purest to the most metallic |
| voice | 32 | vowels: ah, ay, ee, oh, oo |
| saw | 8 | a saw that gets softer and softer, for high notes |
| saw- | 8 | the same, upside down; with “saw” on the other oscillator, it makes a pulse |
| 4 cyc | 1 | four cycles: the root of a major chord, with “chord” on the other oscillator |
| chord | 1 | the two other notes of that chord |
| 2 cyc | 1 | two cycles: the root of a fifth, with “3 cyc” on the other oscillator |
| 3 cyc | 1 | the other note of that fifth |
| organ | 4 | an organ, with more and more drawbars |
| bell | 8 | a bell, more and more metallic |

## The chord sounds (bank 7)

Each note is a square wave on its own channel of the chip: no wavetables and no filter.

### f1. Voices

| Setting | What it does | Values |
|---|---|---|
| Pattern | four pitches played in a loop (see [the patterns](#motifs)) | off · 8 · 8 8 · 5 8 · minor · major · 8 -8 · trill |
| Pat. Hz | how many times the pattern plays per second | 0.06 to 31 Hz |
| Jump | the note starts this many semitones away from its pitch, then joins it | -24 to +24 |
| Length | the time it takes to get there | 1.0ms to 16s |
| Detune | the spread between the three voices, in sixteenths of a semitone | 0 to 15 |
| Transp. | the pitch, in semitones | -24 to +24 |

### f2. Envelope

| Setting | What it does | Values |
|---|---|---|
| Attack | the time to reach full volume | 1.0ms to 16s |
| Decay | the time to fall to the sustain level | 1.0ms to 16s |
| Sustain | the volume while the key is held, in dB; “off”: the sound dies away by itself | 0 to -47 or off |
| Release | the time to fade once the key is released | 1.0ms to 16s |

### f3. LFO

| Setting | What it does | Values |
|---|---|---|
| LFO Hz | the speed of the LFO, in cycles per second | 0.06 to 31 Hz |
| Shape | its shape; the last three: it falls, it jumps between two values, it jumps at random | sine · tri · up · down · squar · rand |
| Retrig | “on”: it starts again on every note | off · on |
| Fade in | the time it takes to reach full strength at the start of each note | 1.0ms to 16s |
| Vibrato | the depth of the vibrato; 63: one semitone | 0 to 63 |
| Vib.whl | the vibrato added by the modulation wheel | 0 to 63 |
| Tremolo | the depth of the tremolo, in steps of 1.5 dB | 0 to 16 |

### f4. Levels

| Setting | What it does | Values |
|---|---|---|
| Volume | the volume reduction, in dB | 0 to -30 |
| Veloc. | how much a soft key press lowers the volume | 0 to 63 |
| Noise | noise on the attack: with the note, or alone in its place | off · with · only |
| Grain | the noise goes from the finest (0) to the deepest (31) | 0 to 31 |
| Length | its length after the attack; “-”: as long as the note | 1.0ms to 16s or - |

<a id="motifs"></a>

### The patterns

| Pattern | Starting from C |
|---|---|
| 8 | C, C (high), C, C (high) |
| 8 8 | C, C (high), C (higher), C (high) |
| 5 8 | C, G, C (high), G |
| minor | C, Eb, G, C (high) |
| major | C, E, G, C (high) |
| 8 -8 | C, C (high), C, C (low) |
| trill | C, C#, C, C# |

## The last page: Sound

f7 for a rich sound, f5 for a chord sound.

| Line | What it does |
|---|---|
| (the name) | RETURN to write it, RETURN again when done |
| Slot | the slot in bank 8, from 1 to 16 |
| → | what is already there, and will be replaced |
| Save | RETURN: the sound is written to the disk |
| Undo edits | RETURN: the sound goes back to what it was |

*Page written by [tools/gen_docs.py](../tools/gen_docs.py), from the program.*
