---
title: "DCA, Subgroup, Mute Group, Aux or Matrix?"
complexity: beginner
tags: [groups, routing]
keywords: [vca, which one, difference, versus, submix, group fader, control several channels, monitor mix, extra speaker, lobby, stream]
---

## Controlling Several Channels

- To turn them up and down with one fader, use a DCA.
- To compress or EQ them together, use a subgroup.
- To silence them with one button, use a mute group.

If you're not sure, use a DCA, because it doesn't change where any audio goes.

You can use more than one. The drums can be in a subgroup, a DCA and a mute group at once.

## Sending Sound Somewhere

- Use an aux for something that needs its own balance of channels, such as a wedge, in-ears or an effect.
- Use a matrix for something that needs a mix you already have, with its own level, EQ or delay, such as a delay speaker, a fill or a lobby.

For a stream or a recording, use a matrix if the main mix already sounds right in it. Use an aux if some channels need to be louder or quieter than they are in the room.

## How a DCA Works

A DCA is a remote control for the levels of its channels. No audio goes through it, so you can't put EQ or compression on it.

- Post-fade sends follow it. Turn down a vocal DCA and the vocal reverb goes down too.
- Pre-fade sends don't follow its fader, so most monitor mixes stay the same.

> [!NOTE]
> On the WING, muting a DCA only mutes its channels if the `DCA MUTEGROUPS` setting is on.

Set one up on the [X32 / M32](/m32/setting-up-a-dca-group/) or [SQ](/sq/setting-up-a-dca-group/).

## How a Subgroup Works

A subgroup mixes its channels into one bus, then sends that bus to the main mix. The audio goes through it, so one compressor or EQ can work on all of it.

- Take the channels out of the main mix, or they are heard twice: once directly, and once through the subgroup.
- It uses up a bus, which leaves you one fewer for monitor mixes.
- Post-fade sends from the channels don't follow it. Turn down a vocal subgroup and the reverb stays up.

## How a Mute Group Works

A mute group turns channels on and off without changing their levels, so everything comes back where it was.

> [!WARNING]
> Muting a channel can also cut it from the monitors. Check what the performers lose before you use it during a show.

Set one up on the [X32 / M32](/m32/setting-up-a-mute-group/) or [SQ](/sq/setting-up-a-mute-group/).

## How an Aux and a Matrix Differ

An aux is fed by channels. Each channel has its own send level, so the balance can be different from the main mix.

A matrix is fed by mixes that are already made, such as Main LR. When you fix something in the main mix, the matrix gets the fix too.

- On the X32, M32 and SQ, only mixes can feed a matrix. On the WING, channels can also be sent to one directly.
- You only get a few. The SQ has 3 stereo or 6 mono, the X32 and M32 have 6, and the WING has 8 stereo.

Set up an aux on the [X32 / M32](/m32/channel-to-monitor-mix/) or [SQ](/sq/channel-to-monitor-mix/). Set up a matrix on the [X32 / M32](/m32/add-another-output/) or [SQ](/sq/matrix-for-a-delay-speaker/).

The [Audio Glossary](/basics/glossary/) has the name each console uses for these.
