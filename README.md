# SpaceWheel

Five spaces on a wheel, each an impulse response or a coded reverb, and a motion program that moves your sound from one space to the next: in a
circle, back and forth, at random, in a step sequence you write, or by hand. It can follow the host's tempo or run free.
Spread puts the left and right channels at different points of the wheel, so each ear hears a different space and the
two chase each other around the stereo field. VST3 and standalone, mono or stereo.

## The five slots
Each slot holds one impulse response (WAV, AIFF or FLAC, any sample rate, up to 20 seconds), or a coded room that needs no file.
**Source** sets what the slot plays:
* **Real IR**: the impulse response itself, through a convolver. The truest, and the most work for the computer.
* **Light IR**: the real first part of the IR (about 90 ms after its first sound, sample for sample), and then a coded tail tuned to it.
* **Coded copy**: all code. SpaceWheel measures the IR (how loud each octave is, how long it rings, where the first echoes are)
  and tunes its own reverb to match. The least work. Hold the mouse over the slot's name to see how close it came. An IR that
  does not fade evenly (gated or reversed) is reported there, and is better left as the real IR.
* **Coded rooms**: Radio Studio, Echo Chamber, Steel Plate, Dance Hall, Ballroom, Picture Palace, Train Station and Cathedral.
  An IR that was loaded stays in the slot underneath, so you can go back to it.

IRs shorter than about 0.2 s, such as speaker cabinets, have no tail to code and always play as they are. Sessions from before
0.2.0 open with every slot on Real IR and sound the same as before.

CPU for five slots that all ring (3.6 s stereo IRs, 48 kHz, one core of a 2.1 GHz Xeon): Real IR 21 %, Light IR 7 %, Coded copy 3 %.

* **Load** a mono or stereo file. A file named like `Hall_L.wav` / `Hall_R.wav`, `Room Left` / `Room Right`,
  `Plate-L` / `Plate-R` or `Cab (L)` / `Cab (R)` loads together with its partner as one stereo IR.
* **L+R** joins any two mono files into one stereo IR (the one named right goes right; different sample rates are matched).
* **Drop** files on a slot: one file loads there, two files become its left / right pair, more files fill that slot
  and the ones after it.
* **< and >** step the slot through the loaded folder.
* **Clear** empties the slot. The **Slot** switch takes it out of the wheel without unloading it.
* **Level** and **Pan** for each space.
* **Start** trims up to 500 ms off the start of the IR, **Length** sets how long it is (10 ms to 20 s, *Full* = all of it,
  with a short fade at the end) and **Size** stretches or squeezes it in time (50 to 200 %), like a bigger or smaller room.
  In a light or coded space, Length sets how long the space rings instead of cutting it off.
  These work on a copy, never on your files.

## Folders
**Load folder...** (or drop a folder anywhere on the window) reads every IR in a folder and its sub-folders, joins
left / right files into pairs, and puts the first five into slots 1 to 5. Each slot can then step through the whole
folder with its own < and > buttons, so a folder of 40 rooms becomes a library for the wheel.

## Saved with your session and presets
**Store IRs in session** (on by default) keeps the five impulse responses themselves in the session and in presets
(compressed, lossless), so they open with the same sound on another computer or after the files have moved. Turn it off
to keep sessions small: then only the file paths are saved and the files are loaded again.

## Motion
* **Mode**
  * *Rotate*: 1, 2, 3, 4, 5 and round again (slots that are off or empty are skipped).
  * *Ping-pong*: 1 to 5 and back.
  * *Random*: a different space every step.
  * *Sequence*: the steps of the sequence grid, in order.
  * *Manual*: the **Morph** knob moves once around the wheel. Automate it or ride it live.
* **Tempo sync** on: one step is a **Division** of the host's tempo (1/16 to 8 bars, with triplets), locked to the
  host's timeline while it plays. Off: one step is the **Rate** time (50 ms to 60 s).
* **Glide**: how much of each step is spent moving to the next space. 0 % jumps, 100 % is always on the move.
* **Fade curve**: *Linear*, *Equal power* (steady loudness), *S-curve* (lingers at each end) or *Exponential*
  (dB-even, the two spaces meet at -6 dB).
* **Spread**: the right channel runs ahead of the left. At 100 % each ear is on a different space.
* **Tails**: *Ring out* feeds the motion into the spaces, so each space's tail rings on after the wheel has moved on
  (the most natural). *Follow* switches the spaces' outputs, tails included (tighter, more rhythmic).
* **Mix** (dry / wet) and **Output**.

## Sequence
Up to 16 steps (**Steps** sets how many are played). For each step:
* the top cell is the **slot** (click for the next, right-click for the previous, or use the mouse wheel),
* the middle cell is the **length** in steps of the Rate or Division (1/4 to 4),
* the bottom bar is the **glide** into the next step (drag up or down).
Steps that point at an empty or switched-off slot are skipped.

## The wheel display
Each space has its figure on the wheel, which lights up by how much of it you hear. The ivory dot is the left channel
(and the whole signal when Spread is 0), the red dot the right channel. The display redraws at most 20 times a second
and only when something moves, so it costs next to nothing.

## Presets
The bar at the top right has the factory presets (motion only: they never change your slots, Mix or Output) and
your own. **Save** stores everything, including the impulse responses when *Store IRs in session* is on, in
`Documents / Umberfield Presets / SpaceWheel`. **Delete** moves one of your presets to the trash.

## Processing
Each slot is a zero-latency convolver, a 16-line feedback delay network per channel (`Source/dsp/CodedSpace.h`), or both. A slot that is silent for longer than its tail is switched off until the wheel
comes back to it, so only the spaces you can hear use the CPU.

## The panel
From the engraved SpaceWheel drawing in the Umberfield brand set. `art/make-panel.py` cuts it into the pictures in `Source/assets`.
Fonts: Old Standard and Barlow Condensed (SIL Open Font License, texts in `Source/assets`).

## Build
```
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release --parallel
ctest --test-dir build -C Release
```
The VST3 is in `build/SpaceWheel_artefacts/Release/VST3`, the standalone in `.../Standalone`. The Windows installer
script is `installer/SpaceWheel.iss` (the CI workflow builds it).

## Installing (Windows, Mac and Linux)

Every push builds all three on GitHub. Open the run under **Actions** and download from its artifacts:

- **SpaceWheel-Windows** (from *Build*): run `SpaceWheel-Setup.exe`. The VST3 goes to `C:\Program Files\Common Files\VST3\Umberfield Audio`, the app to
  `C:\Program Files\Umberfield Audio`, with a Desktop shortcut if you want one.
  A copy from before the Umberfield Audio folder is removed. The bare VST3 is in the download too.
- **SpaceWheel-Mac** (from *Build Mac*): open `SpaceWheel-Mac.pkg`, for Intel and Apple Silicon, macOS 11 or later. It installs the VST3, the Audio
  Unit (Logic, GarageBand), and the app in *Applications / Umberfield Audio* with a Desktop shortcut if you want one. It is not signed with an Apple developer account, so the first time macOS
  blocks it: open *System Settings > Privacy & Security* and click *Open Anyway*.
- **SpaceWheel-Linux** (from *Build*): unpack `SpaceWheel-Linux.tar.gz` and run `./install.sh`. The VST3 goes to `~/.vst3/Umberfield Audio`, the app to
  the applications menu, with a Desktop shortcut if you want one.
  `./install.sh --uninstall` removes it. Built on Ubuntu 24.04 (needs glibc 2.39 or later).

## Bookends

The strip along the bottom puts the two amplifiers of Umberto's hand-built pedal around the whole plugin: a MOSFET booster with a
fixed 5k resistor in front and a Fetzer Valve JFET stage behind, with a volume knob ahead of the JFET. It is off by default and then a plain wire, so songs
saved before it sound the same. **Volume** at 0 dB is as loud as without Bookends; higher is louder and warmer. Switched on, the
two stages add about one sample of delay (0.02 ms), which is not reported to the host. Factory presets leave the strip as it is.
