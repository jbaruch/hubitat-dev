---
alwaysApply: true
description: What Hubitat's Z-Wave/Zigbee mesh metrics mean, the backend RSSI/timestamp traps, the command path vs the radio path, and what counts as a real problem
---

# Z-Wave & Zigbee Mesh Health

## Required Read

- Before diagnosing Z-Wave, Zigbee or hub-mesh health, ranking radio metrics, or removing a Z-Wave node, read `skills/hub-reference/rules/zwave-zigbee-mesh.md` in full.

## Boundary

- Rank radio metrics; never assert an invented numeric cutoff.
- A clean radio does not prove a working command path.
- Including, excluding or factory-resetting a radio device is the user's physical action; guide and confirm, never perform it.
- Never force-remove a FAILED node that has a bound `deviceId`.
- Never suggest a repeater or Z-Wave repair for a Long Range node.
- `/hub/zwaveRepair2` starts a rebuild; never call it as a status check.
