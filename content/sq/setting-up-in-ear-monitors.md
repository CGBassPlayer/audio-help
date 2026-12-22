---
title: Setting Up In-Ear Monitors
draft: true
complexity: intermediate
tags: [monitors, output]
keywords: [iem, in ears, in-ear, wireless pack, me-1, me-500, personal mixer, transmitter]
unverified:
  - "Pre Fade key toggling all sends from the mix strip is from the sends section; the resulting state is not shown"
  - "Restart warning after Apply: not in the 1.6.0 manual"
validated_against: "1.6.0"
---

There are two ways to feed in-ear monitors. A wireless transmitter takes a mix from a console output, and an A&H ME personal mixer lets each performer build their own mix.

## A Mix for a Wireless Transmitter

An aux mix feeds the transmitter. Most in-ears are stereo, so make the aux stereo first.

1. Press the [`Setup`](/sq/controls/#setup) screen key and touch the `Mixer Config` tab.
2. Touch `Mix Stereo`.
3. Touch the `Mono/Stereo` button for the aux so it is stereo, then touch `Apply`.

> [!WARNING]
> Applying this change restarts the console's core and interrupts audio. Do not do this during a show.

4. Press the [`Mix` key](/sq/controls/#mix-keys) for the aux. The faders now show each channel's send to it.
5. Hold the [`Pre Fade`](/sq/controls/#pre-fade) key and press the [`Sel`](/sq/controls/#sel) key of the aux's master strip to change all the sends to pre fade.
6. Raise each channel in the mix and set the aux master to 0 dB.
7. Press the [`I/O`](/sq/controls/#io) screen key and touch `Outputs`, then `Mix Outs`.
8. Touch `Patch`, then touch the blocks where the aux row meets the output sockets for the transmitter, one for left and one for right.

> [!NOTE]
> Pre fade means the in-ear mix stays the same when you move the faders for the house mix. Check the `Pre/Post` buttons on the `Routing` screen if a send doesn't act like it, because the key toggles the sends.

See [Sending a Channel to a Monitor Mix](/sq/channel-to-monitor-mix/) for building the mix.

## An ME Personal Mixer

ME-1 and ME-U units take 40 channels, and ME-500 units take 16. Each performer mixes their own levels.

1. Plug the ME unit into the [`SLink` port](/sq/controls/#slink), or into the monitor or expander port of an AR2412 or AB168.
2. Press the [`I/O`](/sq/controls/#io) screen key and touch `Outputs`.
3. Touch `Direct Outs` to send channels, or `Mix Outs` to send mixes.
4. Touch the `ME` tab.
5. Touch `Patch`, then touch the blocks to patch what you want to send.

> [!NOTE]
> An ME-500 automatically assigns the first 16 sources it receives to its 16 keys. Patch stereo sources to odd and even channel pairs. Set them to stereo in `Mixer Config` first.

> [!TIP]
> If you also want an unprocessed copy of an input going to the ME system, a tie line can send it there without using a channel. On the [`I/O`](/sq/controls/#io) screen, touch `Tie Lines`, then the `ME` tab, and patch the input on the left to the ME channel at the top.
