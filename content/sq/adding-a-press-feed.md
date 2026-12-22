---
title: Adding a Press Feed
draft: true
complexity: advanced
tags: [output, routing]
keywords: [media feed, press box, camera, line out, post fader]
---

If the camera person walks up 5 minutes before a show and asks "Can I get a line out?" you should probably tell them no. But in case you have to, here is how.

## Giving a Copy of Main LR

This is the quick way if you don't have time to build a dedicated mix.

1. Press the [`I/O`](/sq/controls/#io) screen key.
2. Touch `Outputs`, then `Mix Outs`.
3. Touch `Patch` at the top left of the grid.
4. Touch the block where the `LR` row meets an output socket you are not already using.
5. Verify with the person connected that they are getting a signal from you.

> [!NOTE]
> The feed follows Main LR, including its master fader. If you pull the mains down, the feed goes down too.

## Dedicated Mix

This uses an aux mix that follows your channel faders and mutes, but you can balance it separately from Main LR.

1. Press the [`Mix` key](/sq/controls/#mix-keys) for an aux you are not already using.
2. Press the [`Routing`](/sq/controls/#routing) screen key and touch `Aux Snd`.
3. Touch `All On` so every channel is sent, then touch `All Post` to set the sends post fader.
4. Turn up the faders for every channel you want in the press feed, then adjust any that sound off in the feed.
5. Press [`LR`](/sq/controls/#lr-mix) to return to the normal mix.
6. Press the [`I/O`](/sq/controls/#io) screen key and touch `Outputs`, then `Mix Outs`.
7. Touch `Patch` and touch the block where your aux row meets an output socket you are not already using.
8. Set the aux master fader to 0 dB.
9. Verify with the person connected that they are getting a signal from you.

> [!WARNING]
> Check that the aux isn't already feeding a monitor wedge or IEM, and that it isn't set to pre fade, before you use it.
