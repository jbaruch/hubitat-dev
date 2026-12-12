---
alwaysApply: true
description: Collecting and analyzing sensor data on a Hubitat hub, covering device naming, event-retention buffering, the change-filtered harvest endpoint, and when a driver is the wrong answer
---

# Data Collection

## Required Read

- Before naming devices for data collection, changing event retention, harvesting event history, or choosing a driver to obtain data, read `skills/hub-reference/rules/data-collection.md` in full.

## Boundary

- Name devices `<function> - <position>`.
- Raise `maxEvents` only through `skills/hub-scripts/hub_device_update.py`; never hand-build `POST /device/update`.
- A gap in the change-filtered event log is not liveness evidence.
