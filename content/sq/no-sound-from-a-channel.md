---
title: No Sound from a Channel
draft: true
complexity: beginner
tags: [input, routing]
keywords: [silent, dead channel, mic not working, no signal, no audio, nothing coming out, muted, troubleshooting, no sound at all, whole board silent]
validated_against: "1.6.0"
unverified:
  - "Start Here step 2: that the meter light is above the fader is only mentioned in the 1.6.0 manual's GEQ Fader Flip section"
  - "Meter Doesn't Move, Mic and cable, and Swap parts: general advice, not from a manual"
  - "Meter Moves tip: that a closed gate or dead insert also silences PAFL is inferred. It depends on the Input to PAFL Source Point, and the manual does not give its default"
  - "Meter Moves, Main LR: the MainLR label is only in a screenshot. That a channel in a group may be off LR on purpose is general advice"
  - "Meter Moves, Gate: that the In key lights when the gate is on. The manual only says most keys light when active"
  - "Every Channel Is Silent, Main meter: that it still moves with the master fader down is inferred from Output AFL being off"
---

> [!WARNING]
> Pull the channel's fader down before you fix anything, then raise it slowly. Otherwise the sound can come back at full volume.

## Start Here

1. If every channel is silent, go to [Every Channel Is Silent](#every-channel-is-silent).
2. Watch the small meter light above the silent channel's [fader](/sq/controls/#faders) while the performer plays or speaks. For a bigger meter, press the [`Meters`](/sq/controls/#meters) screen key and touch `Input Meters`.
   - It doesn't light: go to [The Meter Doesn't Move](#the-meter-doesnt-move).
   - It lights: go to [The Meter Moves](#the-meter-moves).

> [!NOTE]
> On the `Input Meters` tab, `Input Meter Source` should be `Post Preamp`. On any other setting, a closed gate can hide a signal that is there.

## The Meter Doesn't Move

The signal is not reaching the channel. Check in this order until the meter moves.

> [!CAUTION]
> Switching phantom power on or off, or unplugging a mic, with the channel unmuted can cause a loud pop through the speakers.

1. **Mic and cable:** have someone on stage check that the mic is switched on, its battery is good, and the cable is pushed in at both ends.
2. **Preamp:** press the channel's [`Sel`](/sq/controls/#sel) key, press the [`Processing`](/sq/controls/#processing) screen key, then touch the preamp block. The next three checks are on this screen. [Setting Channel Gain](/sq/setting-channel-gain/) has the steps to change them.
3. **Source:** it should show the socket the cable is plugged into. `Unassigned` means the channel has no source.
4. **Gain:** `Gain` should not be at 0 dB for a mic.
5. **Phantom power:** condenser mics and active DIs need `48V`. If it is off, [`Mute`](/sq/controls/#mute) the channel before you turn it on.
6. **Stagebox:** if every channel from a stagebox is dead, press the [`I/O`](/sq/controls/#io) screen key and touch `Inputs`, then `Input Channel`. If the `SLink` tab says `Not Connected`, check the stagebox's power and the cable in the [`SLink`](/sq/controls/#slink) port.
7. **Swap parts:** [`Mute`](/sq/controls/#mute) the channel, then try another cable, then another mic.

## The Meter Moves

The signal reaches the channel but stops after that.

> [!TIP]
> Press the channel's [`PAFL`](/sq/controls/#pafl) key and listen in [headphones](/sq/using-pafl-and-headphones/). If you can't hear it there either, check the gate and insert first (steps 5 and 6).

> [!CAUTION]
> Unmuting a mute group or DCA unmutes every channel in it. Check that nobody else is on a live mic first.

1. **Mute:** the channel's [`Mute`](/sq/controls/#mute) key should be off. If it is lit and not flashing, press it to unmute.
2. **DCA or mute group:** if the [`Mute`](/sq/controls/#mute) key is flashing, a DCA or mute group is muting the channel. Press [`Sel`](/sq/controls/#sel), then the [`Routing`](/sq/controls/#routing) screen key. The filled numbers show which ones the channel is in. Unmute the [DCA](/sq/setting-up-a-dca-group/) on its strip, or the [mute group](/sq/setting-up-a-mute-group/) with its soft key.
3. **Faders:** the [`LR`](/sq/controls/#lr-mix) key should be lit. If not, press it, because the faders are showing another mix. Then raise the channel's [fader](/sq/controls/#faders) and the fader of any DCA it is in.
4. **Main LR:** press [`Sel`](/sq/controls/#sel), then the [`Routing`](/sq/controls/#routing) screen key. The channel's `LR` bar should be filled. If it is only an outline, touch it, then touch the `On/Off` button under `MainLR` so it is on. If the channel goes through a group, it may be off on purpose, so check the group's mute and fader instead.
5. **Gate:** press [`Sel`](/sq/controls/#sel). If the gate's [`In`](/sq/controls/#gate) key is lit, press it to turn the gate off. If the sound comes back, lower the gate's [threshold](/sq/controls/#gate) before you turn it on again.
6. **Insert:** press the [`Processing`](/sq/controls/#processing) screen key and touch the insert block. `In` should be off unless you are using an insert. If it is on, touch it to turn it off.

## Every Channel Is Silent

1. **Main fader:** press the [`LR`](/sq/controls/#lr-mix) key. It should light blue. The [master fader](/sq/controls/#master-fader) should be up and the [`Mute`](/sq/controls/#mute) key on its strip should be off.
   - If [`LR`](/sq/controls/#lr-mix) is red, the master fader is controlling the listen level instead. Press the [`Setup`](/sq/controls/#setup) screen key, touch `Mixer Config`, then `Role`, and choose `Mix Master`.
2. **Main meter:** turn off every [`PAFL`](/sq/controls/#pafl) key. The meter to the right of the touchscreen should move while someone plays. If it doesn't, go back to [Start Here](#start-here) with one channel.
3. **Output patch:** press the [`I/O`](/sq/controls/#io) screen key and touch `Outputs`, then `Mix Outs`. The left and right `LR` rows should each have a filled block under the output that feeds the speakers. If not, see [Giving a Copy of Main LR](/sq/adding-a-press-feed/#giving-a-copy-of-main-lr).
4. **Speakers:** check that the speakers or amps are on and that their cables are in those [XLR outputs](/sq/controls/#xlr-outputs).
