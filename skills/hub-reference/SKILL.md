---
name: hub-reference
description: Grounded Hubitat reference data the other hubitat-dev skills and rules cite — hub HTTP endpoints, Playwright UI gotchas, capability contracts, the sandbox import allow-list, parent/child devices, HomeKit and Z-Wave lifecycle notes. Loaded as context for those skills and rules.
user-invocable: false
---

# Hub Reference

Process steps in order. Do not skip ahead.

## Step 1 — Read the file a rule or skill names

Read the `skills/hub-reference/<file>` a rule or skill links, in full. `rules/<rule>.md` here holds each plugin rule's full contract, which that rule's Required Read names. `capabilities.json` and `allowed-imports.txt` are also read by `skills/hub-scripts/hub_lint.py`. Finish here.
