---
alwaysApply: true
description: How code vs. devices differ across multiple Hubitat hubs, and the deploy concurrency stamp
---

# Multi-Hub Topology

## Required Read

- Before deploying, pulling or tailing code on a hub, editing a device across hubs, or exporting a device to HomeKit, read `skills/hub-reference/rules/multi-hub-topology.md` in full.

## Boundary

- Target each code operation at one hub by IP.
- With Hub Security on, every hub HTTP and WebSocket call needs a session cookie from `POST /login` first.
- On a rejected deploy `version`, re-pull and reconcile; never retry with an incremented number.
- Never hand-build `POST /device/update`.
- Export a device to HomeKit only from the hub that owns it, never from a mesh mirror.
