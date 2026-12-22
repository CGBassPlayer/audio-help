---
title: Sending a Channel to a Monitor Mix
draft: true
complexity: beginner
tags: [monitors, routing]
keywords: [can't hear myself, wedge, in ears, iem, sends on faders, sof flip]
validated_against: "3.1"
---

A monitor mix on the WING is a bus. Use Sends on Faders to turn the channel faders into send levels for that bus.

> [!WARNING]
> Each send on a bus has a mode: `TAP`, `POST` or `GROUP`. In `POST`, the send follows the channel fader, so the channel has to be up on the mains too. In `TAP`, the send comes from the channel's tap point, which is usually set pre-fader for monitor mixes. In `GROUP`, there is no separate send level, so this guide does not work.

1. Press the [`BUS MASTER`](/wing/controls/#bus-master) button beside the center faders so the buses are on the faders. Use the [arrow buttons](/wing/controls/#layer-arrows) in the same column to get to the higher buses.
2. Press the [`SELECT`](/wing/controls/#select) button on your monitor bus
3. Press the [`SOF FLIP`](/wing/controls/#sof-flip) button
4. Press the [`MUTE`](/wing/controls/#mute) button to unmute each channel you want in the mix. While [`SOF FLIP`](/wing/controls/#sof-flip) is on, this turns the send to this bus on or off.
5. Move the [fader](/wing/controls/#channel-faders) of each channel to the level you want
6. Press the [`SOF FLIP`](/wing/controls/#sof-flip) button again to go back to normal mixing

> [!NOTE]
> Sends on Faders also works the other way. Select a channel, press [`SOF FLIP`](/wing/controls/#sof-flip), and the bus faders show the send level of that channel to each bus.

> [!NOTE]
> Muting a channel in normal mixing also cuts it from the monitor mix, unless its send is in `TAP` mode with `IGNORE CHANNEL MUTE` on.

> [!IMPORTANT]
> The bus has to be routed to an output before anyone hears it. See [Adding Another Output](/wing/add-another-output/). Make sure the bus fader is up as well.
