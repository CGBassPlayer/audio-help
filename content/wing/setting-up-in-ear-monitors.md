---
title: Setting Up In-Ear Monitors
draft: true
complexity: advanced
tags: [monitors, output]
keywords: [iem, in ears, ears, personal mix, stereo mix, wing q, wireless pack, mix for singer]
validated_against: "3.1"
unverified:
  - "Sending the mix steps 3 and 4: left and right shown as separate items is taken from the manual's screenshot of the MONITOR group, not a bus"
  - "Protecting ears: the manual lists Speaker Manager as an effect for in-ear systems, but does not say which slots it fits in or promise that its limiter is a hard ceiling"
  - "Letting the performer mix step 3: the manual does not describe the screens in the WING Q app"
---

Each performer's in-ear mix is a bus. The WING has 16 stereo buses, so each performer can have their own mix in stereo.

> [!WARNING]
> Turn the bus fader and the pack volume all the way down before the performer puts on their ears. Raise them slowly.

## Building the Mix

1. Press the [`BUS MASTER`](/wing/controls/#bus-master) button beside the center faders, then the [`SELECT`](/wing/controls/#select) button on the performer's bus
2. Press the [`HOME`](/wing/controls/#home) button and touch the grid of channels in the center of the screen to open the `Bus Feed Configuration`
3. Select the channels for the mix, touch `TAP/PRE` under `SET SEND MODE`, then touch `APPLY`
4. Check that each channel's tap point is before the fader. It is in the menu at the top left of the channel's `Bus Sends` screen. This keeps the mix steady when you move the channel faders for the house.
5. Press the [`SOF FLIP`](/wing/controls/#sof-flip) button with the bus selected, then unmute and raise the channels the performer asks for. Steps are in [Sending a Channel to a Monitor Mix](/wing/channel-to-monitor-mix/).

> [!TIP]
> To pan a channel in the mix, open its `Bus Sends` screen and touch the pan knob for the bus. `LINK SEND PAN TO CHANNEL PAN` keeps it matched to the channel's own pan.

## Sending the Mix to the Pack

1. Press the [`ROUTING`](/wing/controls/#routing) button
2. Touch the `OUTPUTS` button at the top of the screen
3. Touch the output for the left side of the pack, then choose the left side of the bus on the right
4. Touch the output for the right side of the pack, then choose the right side of the bus

> [!NOTE]
> The [outputs on the back](/wing/controls/#xlr-outputs) are mono. A stereo bus needs two of them for one pack.

## Protecting Ears

1. Select the bus and press the [`HOME`](/wing/controls/#home) button
2. Touch `INS 2`, the insert point after the fader. A limiter in `INS 1` would come before the fader, so raising the bus fader could still make the pack louder.
3. Choose an empty slot in the `FX PROCESSOR` menu, then `Speaker Manager` in the `FX TYPE` menu. It is made for PA, wedge and in-ear systems.
4. Open its `LIMITER` page, turn it on and lower the threshold until it catches the loud peaks

> [!WARNING]
> The limiter reduces peaks. It does not guarantee a safe level. Set the limiter and volume on the pack as well.

## Letting the Performer Mix Themselves

1. Connect the console to your router with an Ethernet cable in one of the [Ethernet ports](/wing/controls/#network), and the performer's phone to the same network
2. Press the [`SETUP`](/wing/controls/#setup) button, touch the `REMOTE` Tab and set the console's network mode under `NETWORK`
3. Open the WING Q app on the phone and connect to the console

> [!NOTE]
> WING Q is Behringer's app for personal monitor mixes. It controls buses and matrices. Up to 16 devices can control the console at once.
