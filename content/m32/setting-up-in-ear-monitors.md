---
title: Setting Up In-Ear Monitors
draft: true
complexity: intermediate
tags: [monitors, output]
keywords: [iem, in ears, in-ear, wireless pack, ultranet, p16, personal mixer, transmitter]
unverified:
  - "Linking a pair of MixBuses for a stereo in-ear mix is not described in the manual"
  - "Steps 2-5 use the v4 OUTPUT tab wording from the press feed guide; the manual (v3-era) calls it ANALOG OUT with a fourth encoder"
  - "Pre Fader tap point per bus pair comes from the press feed guide, not the manual"
---

There are two ways to feed in-ear monitors. A wireless transmitter takes a mix from a console output, and a personal mixer lets each performer build their own mix.

> [!NOTE]
> The screen steps follow the v4 wording in [Adding a Press Feed](/m32/adding-a-press-feed/) where it covers the same screens, and the older manual otherwise. If a screen looks different on your firmware, check the manual.

## A Mix for a Wireless Transmitter

1. Plug the transmitter into an [XLR output](/m32/controls/#xlr-outputs) you are not already using.
2. Press the [`ROUTING`](/m32/controls/#routing) button.
3. Press the [right arrow](/m32/controls/#page-arrows) until the `OUTPUT` tab is displayed.
4. Use [encoder 1](/m32/controls/#encoder-1) to change to the output the transmitter is plugged into.
5. Use the [third encoder](/m32/controls/#encoder-3) to select the MixBus for this performer, then press the encoder to confirm.
6. Select any input channel, then press the [`VIEW`](/m32/controls/#bus-send-view) button in the `BUS SENDS` section.
7. Set the tap point for the MixBus pair to `Pre Fader`.
8. Repeat steps 6 and 7 for every channel that will be in the mix.
9. Turn the MixBus fader up to 0dB.
10. Build the mix with [`Sends on Faders`](/m32/controls/#sends-on-faders). See [Sending a Channel to a Monitor Mix](/m32/channel-to-monitor-mix/).

> [!WARNING]
> The tap point is shared by each pair of MixBuses (1/2, 3/4, etc.). Do not use a pair that you set to `Post Fader` for something like a press feed.

> [!NOTE]
> Pre fader means the in-ear mix stays the same when you move the faders for the house mix.

For a stereo mix, use a pair of MixBuses and a pair of outputs, one for left and one for right. See [Linking a Stereo Pair](/m32/linking-a-stereo-pair/) for linking.

## A Personal Mixer (P16 / Ultranet)

A P16 personal mixer gets up to 16 separate channels. Each performer then mixes their own levels on their own unit.

1. Plug the personal mixer, or a P16 distribution box, into the [`P16` port](/m32/controls/#ultranet) on the back of the console.
2. Press the [`ROUTING`](/m32/controls/#routing) button and press the [right arrow](/m32/controls/#page-arrows) until you are on the `P16` tab.
3. Use [encoder 1](/m32/controls/#encoder-1) to pick which of the 16 P16 channels to set.
4. Use [encoder 3](/m32/controls/#encoder-3) to pick a category, such as `Direct Out` or `Mix Bus`.
5. Use [encoder 4](/m32/controls/#encoder-4) to pick the signal, then press the encoder to confirm.
6. Use [encoder 5](/m32/controls/#encoder-5) to pick the tap point, such as `Pre-Fader`.
7. Repeat for each of the 16 channels.

> [!TIP]
> The 16 channels don't have to be single inputs. Send a few mixes, like drums, keys and vocals, so each performer can balance the groups.

### From a Stage Box

If the P16 unit is plugged into the `P16` port of an S16 stage box on [`AES50 A`](/m32/controls/#aes50):

1. Press the [`ROUTING`](/m32/controls/#routing) button and press the [right arrow](/m32/controls/#page-arrows) until you are on the `AES50 A` tab.
2. Turn [encoder 5](/m32/controls/#encoder-5) to `P16 1-8` and press it.
3. Turn [encoder 6](/m32/controls/#encoder-6) to `P16 9-16` and press it.
4. Set up the `P16` tab as above.

> [!NOTE]
> The P16 signals on the S16 come from `AES50` channels 33 to 48.
