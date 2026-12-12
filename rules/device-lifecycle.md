---
alwaysApply: true
description: Removing a Hubitat device — enumerate its usage and warn before deleting, verify after, and re-wire references onto a replacement
---

# Device Lifecycle

## Required Read

- Before removing, renaming, replacing, swapping or auditing the consumers of a Hubitat device, read `skills/hub-reference/rules/device-lifecycle.md` in full.

## Boundary

- Read the device's usage with `skills/hub-scripts/hub_device_usage.py` before any delete.
- Surface every app, dashboard, parent and child reference before deleting.
- The user performs the final delete; never click a destructive delete.
- Never report an `unknown` live-consumer result as inert.
- Swap references onto the replacement before deleting the old device.
- Re-read usage after a delete or rename, and verify the mesh mirror `label`.
