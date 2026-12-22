---
title: Adding Reverb or Another Effect
draft: true
aliases: ["/x32/adding-an-effect/"]
complexity: intermediate
tags: [routing]
keywords: [reverb, delay, echo, fx, effects, vocal effect, send]
unverified:
  - "Setting Up the Effect, all steps: from the M32 LIVE manual (2018) and X32 manual, both before v4. The v4 notes change how the effects screen looks but do not mention its encoders"
---

This sets up a reverb or similar effect that several channels share, each with its own send level.

## Setting Up the Effect

1. Press the [`EFFECTS`](/m32/controls/#effects) button next to the screen.
2. Turn [encoder 6](/m32/controls/#encoder-6) to highlight the first effects slot. It gets an orange outline.
3. Turn [encoder 1](/m32/controls/#encoder-1) and [encoder 2](/m32/controls/#encoder-2) to pick the bus that feeds the left and right inputs of the effect. Press each encoder to confirm.
4. Turn [encoder 5](/m32/controls/#encoder-5) to pick the effect, such as `Ambience`, then press it to confirm.
5. Press the [`Effects Returns`](/m32/controls/#fx-returns) fader bank button on the left side of the console.
6. Bring the `FX1L` and `FX1R` faders up to 0 dB.
7. Go back to the `EFFECTS` screen and press the [right arrow](/m32/controls/#page-arrows) button to open the editor for the effect. Use the encoders to adjust it.

> [!NOTE]
> The returns start out stereo linked and go to Main LR. To also send a return to another bus, select it, press [`HOME`](/m32/controls/#home), press the [right arrow](/m32/controls/#page-arrows) button to reach the `SENDS` tab, and set the levels there.

## Sending Channels to the Effect

1. Select the bus you picked in step 3, then press [`SENDS ON FADERS`](/m32/controls/#sends-on-faders) so it flashes.
2. Raise each channel that should get the effect.
3. Press [`SENDS ON FADERS`](/m32/controls/#sends-on-faders) again to exit.

> [!TIP]
> To set one channel, select it and turn the [`BUS SENDS` knob](/m32/controls/#bus-send-knobs) for that bus instead.

> [!WARNING]
> Use a bus that is not feeding a monitor wedge or anything else. Anything you send to that bus goes to the effect.
