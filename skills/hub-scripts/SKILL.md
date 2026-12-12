---
name: hub-scripts
description: Shared Python scripts the other hubitat-dev skills run against a Hubitat hub (deploy, pull, log and radio tails, device commands and usage, mesh and firmware). Use it through those skills; each script's module docstring is its input/output contract.
---

# Hub Scripts

Support files for the other hubitat-dev skills; not a procedure of its own.

- Each skill names the script it runs, as `skills/hub-scripts/<script>.py`.
- A script's module docstring states its arguments, output and exit codes.
- `README.md` lists the scripts and the hub connection config they share (`hubs.json`).
