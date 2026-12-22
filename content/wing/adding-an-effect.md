---
title: Adding a Reverb or Delay
draft: true
complexity: advanced
tags: [routing]
keywords: [effect, fx, reverb, delay, bus send, insert, vocal reverb]
validated_against: "3.1"
---

Reverbs and delays are usually used through a bus send. The channels send some of their signal to a bus, and the effect sits on that bus.

## Loading the Effect on a Bus

1. Press the [`BUS MASTER`](/wing/controls/#bus-master) button beside the center faders
2. Press the [`SELECT`](/wing/controls/#select) button on a bus you are not using
3. Press the [`HOME`](/wing/controls/#home) button
4. Touch `INS 1`, the pre-fader insert point
5. In the `FX PROCESSOR` menu, choose one of the effect slots from 1 to 8 that is empty
6. In the `FX TYPE` menu, choose the effect

> [!TIP]
> Slots 1 to 8 are the premium slots. Reverbs and delays need them, because slots 9 to 16 do not have the memory for them.

## Setting the Sends to Post-Fader

In `POST`, the amount of effect follows the channel fader, so turning a channel down turns its reverb down too.

1. With the bus still selected, press the [`HOME`](/wing/controls/#home) button
2. Touch the grid of channels in the center of the screen to open the `Bus Feed Configuration`
3. Select the channels you want to send to the effect
4. Under `SET SEND MODE`, touch `POST`
5. Touch `APPLY`

## Sending Channels to It

1. Make sure the bus is sent to a Main bus. Check the `MAIN SENDS` of the bus.
2. Press the [`SOF FLIP`](/wing/controls/#sof-flip) button with the effect bus selected
3. Press the [`MUTE`](/wing/controls/#mute) button to unmute the channels you want. This turns on their send to the bus.
4. Set their [faders](/wing/controls/#channel-faders) for how much effect you want
5. Press the [`SOF FLIP`](/wing/controls/#sof-flip) button again to exit

> [!NOTE]
> Insert points add a small delay to the signal. Effects loaded directly on a channel's `GATE`, `EQ` or `COMP` do not.

> [!NOTE]
> Touch `FX SPILL` on the `INS 1` screen to put the effect's parameters on the left fader section.
