---
title: Setting Up a Cue Wedge
draft: true
complexity: intermediate
tags: [monitors, output]
keywords: [cue wedge, listen wedge, solo speaker, listen out, check monitors, pafl]
---

A cue wedge is a small speaker next to the mix position that plays your PAFL (cue) signal. With it you can hear what a performer hears in their wedge or in-ears, without headphones.

## Connecting the Speaker

The SQ has a dedicated `Listen` bus that is fed by PAFL. Patch it to an output socket.

1. Plug a powered speaker into an output you are not already using.
2. Press the [`I/O`](/sq/controls/#io) screen key and touch `Outputs`, then `Listen Out`.
3. Touch `Patch`.
4. Touch the block where the `Listen M` row meets the output socket for a single speaker. For a pair, use `Listen L` and `Listen R`.

> [!NOTE]
> The headphone jack is fed from PAFL too, so the speaker and your headphones play the same thing.

## Setting the Level

1. Press the [`Setup`](/sq/controls/#setup) screen key, touch the `Audio` tab, then the `PAFL` tab.
2. Touch `Listen Level` and adjust it with the [touchscreen rotary](/sq/controls/#screen-encoder).

> [!TIP]
> To control the level with the [master fader](/sq/controls/#master-fader) instead, set `Master Fader Mode` to `Listen Level` in `Setup`, then `Mixer Config`, then the `Role` tab. The [`LR` mix key](/sq/controls/#lr-mix) lights red while it is in this mode.

## Hearing a Monitor Mix

1. On the same `PAFL` tab, turn on `Output AFL` if you want to hear the mix after its fader. Off is pre fade.
2. Turn on `PAFL Follow Mix` so the cue follows whichever mix you select.
3. Press the [`PAFL`](/sq/controls/#pafl) key on the aux's master strip to listen to that mix.
4. Press it again when you are done.

## Lining It Up with the Mains

1. On the same `PAFL` tab, touch the `Delay` value and adjust it with the [touchscreen rotary](/sq/controls/#screen-encoder), up to 682.6 ms.

> [!NOTE]
> The delay lines the speaker up with the sound from the stage, which reaches you later than the signal at the console. Fine tune it by ear.

See [Using PAFL and Headphones](/sq/using-pafl-and-headphones/) for the other PAFL options.
