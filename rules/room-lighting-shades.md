---
alwaysApply: true
description: Room Lighting activator devices used to group shades — Act==Off is a valid one-position preset, not a broken toggle
---

# Room Lighting Shade Groups

## Required Read

- Before judging, configuring or debugging a Room Lighting instance that drives shades, or one whose scheduled off does nothing, read `skills/hub-reference/rules/room-lighting-shades.md` in full.

## Boundary

- `Act == Off` on a shade group is a valid one-position preset, not a defect.
- `prevRunTime` advancing does not prove a Room Lighting off ran; verify at the member device.
