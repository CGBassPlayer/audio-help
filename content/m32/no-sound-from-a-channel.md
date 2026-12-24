---
title: No Sound from a Channel
draft: true
complexity: beginner
tags: [input, routing]
keywords: [silent, dead channel, mic not working, no signal, no audio, nothing coming out, muted, troubleshooting, no sound at all, whole board silent]
unverified:
  - "Start Here step 2, and Every Channel Is Silent step 3: that these meters show input and main bus level is from the M32 (2014) and M32R LIVE (2020) manuals, both before v4"
  - "Meter Doesn't Move, Phantom power, and Meter Moves, Mute and Mute group: no source says the buttons light when on"
  - "Meter Doesn't Move, Mic and cable, Stagebox and Swap parts: general advice, not from a manual"
  - "Meter Moves, Mute group on consoles without the buttons: encoders on the MUTE GRP screen are from the M32R LIVE manual, before v4"
  - "Meter Moves, Main LR: the button assigning the channel is from the M32 and M32R LIVE manuals, before v4. That it is lit when assigned is not stated"
  - "Meter Moves, Gate: button and red GATE light are from the M32 and M32R LIVE manuals, before v4"
  - "Meter Moves, Insert: a console photo of the v4 CONFIG tab shows Insert on encoder 6, but not whether you turn or press it"
  - "Meter Moves tip: that solo is taken after the gate and insert is inferred from the manuals (before v4), not stated"
  - "Every Channel Is Silent, Main fader: main MUTE is from the M32 manual, before v4"
---

> [!NOTE]
> This guide assumes the v4 firmware.

> [!WARNING]
> Pull the channel's fader down before you fix anything, then raise it slowly. Otherwise the sound can come back at full volume.

## Start Here

1. If every channel is silent, go to [Every Channel Is Silent](#every-channel-is-silent).
2. Press the [`SELECT`](/m32/controls/#select) button on the silent channel. Watch the meter by the [`GAIN`](/m32/controls/#gain) knob while the performer plays or speaks.
   - It doesn't move: go to [The Meter Doesn't Move](#the-meter-doesnt-move).
   - It moves: go to [The Meter Moves](#the-meter-moves).

## The Meter Doesn't Move

The signal is not reaching the channel. Check in this order until the meter moves.

> [!CAUTION]
> Switching phantom power on or off, or unplugging a mic, with the channel unmuted can cause a loud pop through the speakers.

1. **Mic and cable:** have someone on stage check that the mic is switched on, its battery is good, and the cable is pushed in at both ends.
2. **Gain:** the [`GAIN`](/m32/controls/#gain) knob should not be all the way down. To set it, see [Setting Channel Gain](/m32/setting-channel-gain/).
3. **Phantom power:** condenser mics and active DIs need it, and the [`48V`](/m32/controls/#48v) button should be lit. If it is off, [`MUTE`](/m32/controls/#mute) the channel first, then follow [Setting Channel Gain](/m32/setting-channel-gain/).
4. **Source:** on the screen, go to the `CONFIG` tab. `SOURCE` should show the input the cable is plugged into. If not, see [Changing a Channel Assignment](/m32/change-channel-assignment/).
5. **Stagebox:** if every channel from a stagebox is dead, check its power and the cable in the [`AES50`](/m32/controls/#aes50) port.
6. **Swap parts:** [`MUTE`](/m32/controls/#mute) the channel, then try another cable, then another mic.

## The Meter Moves

The signal reaches the channel but stops after that.

> [!TIP]
> Press the channel's [`SOLO`](/m32/controls/#solo) button and listen in [headphones](/m32/using-solo-and-headphones/). If you can't hear it there either, check the gate and insert first (steps 6 and 7).

> [!CAUTION]
> Unmuting a mute group or DCA unmutes every channel in it. Check that nobody else is on a live mic first.

1. **Mute:** the channel's [`MUTE`](/m32/controls/#mute) button should not be lit. Press it to unmute.
2. **Mute group:** no [`MUTE GROUP`](/m32/controls/#mute-groups) button should be lit for a group this channel is in. Press it to unmute. If your console doesn't have these buttons, press [`MUTE GRP`](/m32/controls/#mute-grp) and press the encoder for the group. See [Setting Up a Mute Group](/m32/setting-up-a-mute-group/).
3. **DCA:** press [`GROUP DCA 1-8`](/m32/controls/#group-dca). If a DCA is muted or its fader is down, hold its [`SELECT`](/m32/controls/#select) button. If your channel's [`SELECT`](/m32/controls/#select) button flashes, that DCA is the cause. Unmute it or raise its fader. See [Setting Up a DCA Group](/m32/setting-up-a-dca-group/).
4. **Fader:** [`SENDS ON FADERS`](/m32/controls/#sends-on-faders) should not be flashing. If it is, press it, because the faders are showing a monitor mix. Then raise the channel's [fader](/m32/controls/#fader).
5. **Main LR:** press [`SELECT`](/m32/controls/#select) on the channel. The [stereo bus button](/m32/controls/#stereo-bus) should be lit. If not, press it. If the channel goes through a subgroup, it may be off on purpose, so check the subgroup's mute and fader instead.
6. **Gate:** if the red light in the `GATE` section stays on while the performer plays, press the [`GATE`](/m32/controls/#gate) button to turn the gate off. If the sound comes back, lower the [threshold](/m32/controls/#gate-threshold) before you turn it on again.
7. **Insert:** on the `CONFIG` tab, `Insert` should be off unless you are using one. If it is on, use [encoder 6](/m32/controls/#encoder-6) to turn it off.

## Every Channel Is Silent

1. **Main fader:** the [main fader](/m32/controls/#main-fader) should be up and its [`MUTE`](/m32/controls/#mute) button should not be lit.
2. **Mutes:** check the [mute groups](/m32/controls/#mute-groups) and the [DCAs](/m32/controls/#group-dca), as in steps 2 and 3 above.
3. **Main meters:** look at the main meters by the screen while someone plays. If they don't move, go back to [Start Here](#start-here) with one channel.
4. **Output patch:** press [`ROUTING`](/m32/controls/#routing), then press the [right arrow](/m32/controls/#page-arrows) until the `OUT` tab is displayed. Turn [encoder 1](/m32/controls/#encoder-1) to each output that feeds the speakers. They should be set to `Main L` and `Main R`. If not, see [Copy of Main LR](/m32/add-another-output/#copy-of-main-lr).
5. **Speakers:** check that the speakers or amps are on and that their cables are in those [XLR outputs](/m32/controls/#xlr-outputs).
