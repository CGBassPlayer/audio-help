---
title: Digital Input Splits
complexity: advanced
tags: [input, routing]
keywords: [monitor console, foh, share inputs, slink, tie lines]
validated_against: "1.6.0"
---

## With a Stagebox

> [!WARNING]
> Doing a digital split with a stagebox requires the monitor console to have a second SLink port, which is added with the SLink I/O Card.

**On the monitor console:**

1. Press the [`I/O`](/sq/controls/#io) Button
2. Select `Inputs` on the left side
3. Select the `Input Channel` submenu on the left side
4. Select `SLink` on the top menu
5. Touch `Patch` and set up the patching for your input channels
6. Select `Tie Lines`
7. Select `SLink` on the left side
8. Select `I/O Port` on the top menu
9. Map up to the first 64 channels 1-to-1

**On the FOH console:**

1. Press the [`I/O`](/sq/controls/#io) Button
2. Select `Inputs` on the left side
3. Select the `Input Channel` submenu on the left side
4. Select `SLink` on the top menu
5. Touch `Patch` and set up the patching for your input channels

> [!NOTE]
> The monitor console controls the preamp gain, so it must be set correctly there. FOH only has trim for these channels, and its [gain knob](/sq/controls/#preamp) adjusts the trim.

## Without a Stagebox

**On the monitor console:**

1. Press the [`I/O`](/sq/controls/#io) Button
2. Select `Inputs` on the left side
3. Select the `Input Channel` submenu on the left side
4. Select `Local` on the top menu
5. Touch `Patch` and set up the patching for your input channels
6. Select `Tie Lines`
7. Select `Local` on the left side
8. Select `SLink` on the top menu
9. Map up to the first 64 channels 1-to-1

**On the FOH console:**

1. Press the [`I/O`](/sq/controls/#io) Button
2. Select `Inputs` on the left side
3. Select the `Input Channel` submenu on the left side
4. Select `SLink` on the top menu
5. Touch `Patch` and set up the patching for your input channels
