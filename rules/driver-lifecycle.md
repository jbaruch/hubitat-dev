---
alwaysApply: true
description: Hubitat driver lifecycle, the capability contract, and the parse() dispatch pattern
---

# Driver Lifecycle

## Required Read

- Before writing, reviewing or debugging a Hubitat driver's capabilities, callbacks, `parse()`, outbound commands, built-in driver behavior or app-driven virtual devices, read `skills/hub-reference/rules/driver-lifecycle.md` in full.

## Boundary

- Implement every command a declared capability requires.
- On a zwaveJS hub, branch `parse()` on JSON input before calling `zwave.parse()`.
- Confirm a lock from a bolt-derived attribute, never from `lock` alone.
- Never hold app-owned latched state on the built-in `Virtual Motion Sensor`.
