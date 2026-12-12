---
alwaysApply: true
description: Driving the Hubitat web UI with Playwright for UI-only operations — silent-failure traps, authoritative state, and misleading field values
---

# UI Automation

## Required Read

- Before driving the hub web UI with Playwright, committing an app's configuration, or removing an app, read `skills/hub-reference/rules/ui-automation.md` in full.

## Boundary

- Target only the operator's own hub on the local network.
- Read a Maker API token from the environment; never hardcode, echo or log it.
- Use a grounded HTTP endpoint before the UI; never guess endpoint paths.
- Never hand-serialize `_action_update`.
- Read the confirm dialog before an irreversible action, and re-read state after every mutation.
