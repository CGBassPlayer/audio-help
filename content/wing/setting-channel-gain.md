---
title: Setting Channel Gain
draft: true
complexity: beginner
tags: [input]
keywords: [too quiet, too loud, clipping, distortion, phantom power, 48v, preamp, trim, no sound]
validated_against: "3.1"
unverified:
  - "4-Channel Section: the manual says it controls a selected bank of four channels, but not how to choose the bank"
  - "Touch screen step 4: the GAIN knob on the HOME screen only shows in the product photo. The manual's screenshot has a USB Source and shows TRIM only"
  - "Phantom power step 4: holding the button comes from the Quick Start Guide, not the firmware 3.1 manual"
---

On the WING, gain belongs to the Source (the physical input), not the channel. If two channels use the same Source, they share its gain. Use `TRIM` for a digital level change on the channel itself.

## Using the 4-Channel Section

The 4-Channel Section is in the upper right corner of the console. It controls the four channels named on its small screen.

1. Press the [`GAIN 48V`](/wing/controls/#gain-48v) button at the top of the 4-Channel Section
2. Turn the [knob](/wing/controls/#four-channel-knobs) under the channel's name to set the preamp gain
3. If your microphone or DI needs phantom power, press the [button](/wing/controls/#four-channel-keys) under that knob

## Using the Touch Screen

1. Press the [`SELECT`](/wing/controls/#select) button on the channel you want to set
2. Press the [`HOME`](/wing/controls/#home) button
3. Check that the Source shown in the `INPUT` block is correct
4. Turn the [knob under the screen](/wing/controls/#screen-knobs) that matches `GAIN` to set the level
5. If you need to change the trim, turn the [knob under the screen](/wing/controls/#screen-knobs) that matches `TRIM`. It adjusts the level up to 18 dB up or down.

> [!TIP]
> If `GAIN` is not shown, set it on the Source instead. Press [`ROUTING`](/wing/controls/#routing), touch `SOURCES`, touch the Source and change `GAIN` there.

> [!NOTE]
> The [meters on the fader strips](/wing/controls/#strip-meters) show the level from -60 dB up to clip. Aim to stay out of clip on your loudest part.

## Turning On Phantom Power

1. Press the [`ROUTING`](/wing/controls/#routing) button
2. Touch the `SOURCES` button at the top of the screen
3. Choose the Source group, then touch the Source for your input
4. Touch and hold the `+48V` button

> [!WARNING]
> Phantom power can damage some microphones, such as ribbons. Check before you turn it on.
