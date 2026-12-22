---
title: Adding Another Output
draft: true
complexity: intermediate
tags: [output, routing]
keywords: [line out, press feed, camera feed, extra output, video, matrix, mult box]
validated_against: "3.1"
unverified:
  - "Simple way steps 5 and 6: left and right shown as separate items is taken from the manual's screenshot of the MONITOR group, not a Main bus"
  - "Mono feed: the manual says a User Signal can be a sum of left and right, but we have not written out the steps to set one up"
---

If someone asks for a line out of the main mix, such as the press or a camera operator, route it to a spare output.

## The Simple Way

> [!CAUTION]
> This method does not give you a separate volume control. If the level is wrong for the person on the other end, you have to fix it somewhere else.

1. Press the [`ROUTING`](/wing/controls/#routing) button
2. Touch the `OUTPUTS` button at the top of the screen
3. Choose an output group in the drop-down menu on the left, such as `LOCAL OUT` for the [XLR outputs](/wing/controls/#xlr-outputs) on the back
4. Touch an output you are not already using
5. On the right, choose the left side of the signal to send, such as a Main bus
6. Touch another unused output and choose the right side

> [!IMPORTANT]
> Each output carries one side of a stereo mix. If the other person only takes one cable, anything panned to the other side is missing. A User Signal set to `L+R` can be sent instead to give them both sides in mono.

## With Its Own Level Using a Matrix

> [!TIP]
> Use this if you need a volume control for the feed.

1. Press the [`MAIN MATRIX`](/wing/controls/#main-matrix) button beside the center or right faders. The matrices come after the four Mains, so use the [arrow buttons](/wing/controls/#layer-arrows) if you do not see them.
2. Press the [`SELECT`](/wing/controls/#select) button on a matrix you are not using
3. Press the [`HOME`](/wing/controls/#home) button
4. Touch the grid of channels in the center of the screen to open the `Matrix Feed Configuration`
5. Select the Main bus you want to feed it
6. Set `SEND ENABLE` to `SET ON` and `SEND LEVEL` to `SET TO 0 dB`
7. Touch `APPLY`
8. Route the matrix to an unused output as in the steps above
9. Raise the matrix fader and check with the person connected that they are getting a signal

> [!NOTE]
> A matrix cannot be sent to a bus or to another matrix.
