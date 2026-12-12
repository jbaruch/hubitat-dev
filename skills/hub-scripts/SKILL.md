---
name: hub-scripts
description: Shared Python scripts the other hubitat-dev skills run against a Hubitat hub (deploy, pull, log and radio tails, device commands and usage, mesh and firmware). Loaded as context for those skills; each script's module docstring is its input/output contract.
user-invocable: false
---

# Hub Scripts

Process steps in order. Do not skip ahead.

## Step 1 — Run the script a skill names

Run the script at the `skills/hub-scripts/<script>.py` path the calling skill gives, with that skill's arguments. The script's module docstring states its arguments, output and exit codes; `README.md` here lists the scripts and the `hubs.json` connection config they share. Finish here.
