---
title: Saving and Recalling a Scene
draft: true
complexity: beginner
tags: [setup]
keywords: [snapshot, preset, load show, save settings]
validated_against: "3.1"
unverified:
  - "Saving step 2: the manual does not say how the new snapshot gets its name"
---

The WING calls a saved scene a snapshot. A snapshot always stores all the console's settings, but when you recall it, only the settings in its scope are loaded.

To get to your snapshots, press the [`LIBRARY`](/wing/controls/#library) button and touch the `SNAP` Tab.

## Saving a New Snapshot

1. Choose where to save it using the location in the top left corner of the screen. It can be the console or a USB drive.
2. Touch `SAVE`

> [!NOTE]
> To choose which settings are loaded when the snapshot is recalled, touch `SAVE + SCOPE` instead.

## Updating a Snapshot

> [!WARNING]
> This replaces the settings in the snapshot's scope with the console's current settings.

1. Touch the snapshot you want to update
2. Touch `UPDATE`

> [!NOTE]
> To update only some settings, touch `PARTIAL UPDATE` and pick them in the window.

## Recalling a Snapshot

> [!WARNING]
> Recalling a snapshot changes the current settings, which can be heard if audio is running. Only the settings in the snapshot's scope change, and anything protected with the `GLOBAL` button stays as it is.

1. Touch the snapshot you want to recall
2. Touch `LOAD`

> [!NOTE]
> The console asks you to confirm if `CONFIRM LIBRARY LOAD` is on in [`SETUP`](/wing/controls/#setup), `GENERAL`.

> [!CAUTION]
> `RESTORE` is not the same as `LOAD`. It loads everything in the snapshot, ignoring its scope and overwriting the settings protected with `GLOBAL`. Use `PARTIAL LOAD` to load only the settings you pick.
