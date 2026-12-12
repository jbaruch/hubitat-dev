---
alwaysApply: true
description: Z-Wave device firmware (OTA) updates on Hubitat — a failed OR stalled flash can hang the whole controller; prerequisites, vendor-latest sourcing, and the mandatory watchdog/canary/RSSI-floor guardrails
---

# Z-Wave Firmware Updates

## Required Read

- Before checking, sourcing or flashing Z-Wave device firmware, read `skills/hub-reference/rules/zwave-firmware-update.md` in full.

## Boundary

- Flash only through the hub's native zwaveJS updater, one batch per radio.
- Every flash runs the no-progress watchdog, the post-failure canary probe and the per-hop RSSI floor.
- Source images from the vendor with its change log, never from the hub's auto-discovery alone.
- Never flash a device whose own link is weak or unmeasured unless attended.
