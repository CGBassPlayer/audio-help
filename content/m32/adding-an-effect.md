---
title: Adding Reverb or Another Effect
draft: true
complexity: intermediate
tags: [routing]
keywords: [reverb, delay, fx, effects, send]
unverified:
  - "Setting Up the Effect, all steps: only source is the 2016 manual (before v4), nothing readable found for v4. The v4.00 and v4.02 release notes change the effects screens but do not describe the encoders"
  - "Sending Channels: which knob sets a channel's bus send is not stated, so the guide uses Sends on Faders"
---

The X32 has 8 built-in effects slots. This sets up a reverb-style effect that several channels share, each sending a different amount to it. For a delay or reverb on the whole mix, this is the way to do it.

## Setting Up the Effect

1. Press the [`EFFECTS`](/m32/controls/#effects) button next to the screen.
2. Turn [encoder 6](/m32/controls/#encoder-6) to highlight the first effects slot. It gets an orange outline.
3. Turn [encoder 1](/m32/controls/#encoder-1) and [encoder 2](/m32/controls/#encoder-2) to pick the bus that feeds the left and right inputs of the effect.
4. Turn [encoder 5](/m32/controls/#encoder-5) to pick the effect, such as `Ambience`.
5. Press the [`Effects Returns`](/m32/controls/#fx-returns) fader bank button on the left side of the console.
6. Bring the `FX1L` and `FX1R` faders up to 0 dB if they are not already there.
7. Go back to the `EFFECTS` screen and press the [right arrow](/m32/controls/#page-arrows) button to open the editor for the effect. Use the encoders to adjust it.

> [!NOTE]
> The returns start out stereo linked and go to Main LR. To also send a return to another bus, select it, press [`HOME`](/m32/controls/#home), press the [right arrow](/m32/controls/#page-arrows) button to reach the `SENDS` tab, and set the levels there.

## Sending Channels to the Effect

1. Select the bus you picked in step 3, then press [`SENDS ON FADERS`](/m32/controls/#sends-on-faders) so it is flashing at you.
2. Raise each channel that should get the effect. The higher the send, the more effect you hear.
3. Press [`SENDS ON FADERS`](/m32/controls/#sends-on-faders) again to exit.

> [!WARNING]
> Use a bus that is not feeding a monitor wedge or anything else. Anything you send to that bus goes to the effect.
