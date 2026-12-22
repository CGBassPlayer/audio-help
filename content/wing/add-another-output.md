---
title: Adding Another Output
draft: true
complexity: intermediate
tags: [output, routing]
keywords: [line out, press feed, camera feed, extra output, video, matrix, mult box]
validated_against: "3.1"
unverified:
  - "Copy of the Main Mix steps 5 and 6: left and right shown as separate items is taken from the manual's screenshot of the MONITOR group, not a Main bus"
  - "Mono feed: the manual says a User Signal can be a sum of left and right, but we have not written out the steps to set one up"
---

## Copy of the Main Mix

> [!CAUTION]
> This output has no volume control of its own. Use a matrix if you need one.

1. Press the [`ROUTING`](/wing/controls/#routing) button
2. Touch the `OUTPUTS` button at the top of the screen
3. Choose an output group in the drop-down menu on the left, such as `LOCAL OUT` for the [XLR outputs](/wing/controls/#xlr-outputs) on the back
4. Touch an output you are not already using
5. On the right, choose the left side of the signal to send, such as a Main bus
6. Touch another unused output and choose the right side

> [!IMPORTANT]
> Each output carries one side of a stereo mix. If the other person only takes one cable, anything panned to the other side is missing. A User Signal set to `L+R` can be sent instead to give them both sides in mono.

## Using a Matrix

This gives the output its own volume control.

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
