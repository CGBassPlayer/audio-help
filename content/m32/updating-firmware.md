---
title: Updating the Firmware
draft: true
aliases: ["/x32/updating-firmware/"]
complexity: intermediate
tags: [setup]
keywords: [upgrade, new version, usb stick, console won't boot]
validated_against: "4.09"
unverified:
  - "Updating steps 3 to 5: the official v4.13 notes name the menu items, but not which encoder picks them"
---

> [!WARNING]
> Don't update right before or during a show. Don't turn the console off while it updates. Don't install a version older than the one already on the console, because newer consoles may not work with it.

## Before You Update

1. Download the latest firmware for your console from the product page at behringer.com or midasconsoles.com. Unzip it if it is a ZIP file.
2. Copy the firmware file to a USB drive formatted as FAT32. Put it in the root, not inside a folder.
3. Plug the USB drive into the [USB port](/m32/controls/#usb-port) on the top panel.
4. Press the [`SETUP`](/m32/controls/#setup) button and back up the console from the `GLOBAL` tab. You can restore the backup if the update loses your data.

## Updating

1. Press the [`SETUP`](/m32/controls/#setup) button.
2. Press the [left arrow](/m32/controls/#page-arrows) until the `GLOBAL` tab is displayed.
3. Select `Update Firmware` in the lower half of the screen.
4. Find the firmware file on the USB drive and select it.
5. Select `UPDATE`.
6. Restart the console when it asks you to.
7. Go back to the `GLOBAL` tab and check the firmware version on the left side of the screen.

## If That Doesn't Work

1. Turn the console off.
2. Plug in the USB drive with the firmware file in its root.
3. Hold the USB [`VIEW`](/m32/controls/#usb-view) button while you turn the console on.
4. Wait for the console to boot. The update runs on its own and adds 2 to 3 minutes to a normal boot.

> [!NOTE]
> If the drive has no firmware file, or the file is damaged, the console stays in update mode and won't boot. Turn it off, then back on without holding [`VIEW`](/m32/controls/#usb-view), to boot normally.
