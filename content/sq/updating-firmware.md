---
title: Updating the Firmware
draft: true
complexity: intermediate
tags: [setup]
keywords: [firmware, update, upgrade, usb]
---

Do this at home, not in the middle of load in.

> [!WARNING]
> The firmware on the SQ and the SQ MixPad and SQ4You apps must match in their first two digits (1.5.3 and 1.5.5 work together, 1.5.3 and 1.4.3 do not). Update the apps too.

## Preparing the USB Drive

1. Plug a new or FAT formatted USB drive into the [`SQ-Drive` port](/sq/controls/#sq-drive) on the front of the console.
2. Press the [`Utility`](/sq/controls/#utility) screen key and touch `USB Utility`.
3. On the `Status/Format` tab, both windows should say `Ready`. If they don't, see the note below.
4. Touch `Format` and follow the on-screen instructions. This erases the drive.
5. Remove the drive and plug it into a computer.
6. Download the latest firmware from allen-heath.com. Make sure it is for your model.
7. Unzip it and copy the file ending in `.bin` to the root of the drive, not into a folder. Only one firmware file should be on the drive.
8. Eject the drive and plug it back into the SQ.

> [!NOTE]
> If the windows don't say `Ready`, the USB mode needs to be `SQ-Drive`. On firmware 1.5 or later, press the [`Setup`](/sq/controls/#setup) screen key, touch the `Audio` tab, then the `USB` tab. Touch the `USB Mode` value, pick `SQ-Drive` and touch `Apply`. Older firmware does this on the [`I/O`](/sq/controls/#io) screen, on the `USB` tab.

## Updating

1. Press the [`Utility`](/sq/controls/#utility) screen key and touch `USB Utility`.
2. Touch the `Firmware Update` tab. It shows the version it found on the drive.
3. Touch `Update`.
4. Follow the on-screen instructions and touch `Restart` when asked.
5. Check the version on the home screen. It is also on the `Diagnostics` tab under `Utility`, then `General`.
