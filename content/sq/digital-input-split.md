---
title: Digital Input Splits
complexity: advanced
tags: [input, routing]
keywords: [monitor console, foh, share inputs, slink, tie lines]
unverified:
  - "Without a Stagebox step 8: sends to I/O Port, which needs an option card, but nothing uses the built-in SLink port in this setup. May need to be SLink"
  - "Mapping only the first 64 channels: the manual gives SLink (gigaACE) and the SLink card 128 channels"
  - "FOH only having trim: the manual says trim is local to each console, but not that gain is missing on the FOH side"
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
> FOH only has trim for gain control, so the monitor console must set the gain correctly.

## Without a Stagebox

**On the monitor console:**

1. Press the [`I/O`](/sq/controls/#io) Button
2. Select `Inputs` on the left side
3. Select the `Input Channel` submenu on the left side
4. Select `Local` on the top menu
5. Touch `Patch` and set up the patching for your input channels
6. Select `Tie Lines`
7. Select `Local` on the left side
8. Select `I/O Port` on the top menu
9. Map up to the first 64 channels 1-to-1

**On the FOH console:**

1. Press the [`I/O`](/sq/controls/#io) Button
2. Select `Inputs` on the left side
3. Select the `Input Channel` submenu on the left side
4. Select `SLink` on the top menu
5. Touch `Patch` and set up the patching for your input channels
