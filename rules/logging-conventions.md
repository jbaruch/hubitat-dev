---
alwaysApply: true
description: The logEnable/txtEnable logging convention and auto-disable idiom every Hubitat driver follows
---

# Logging Conventions

## Required Read

- Before adding or reviewing logging in a Hubitat app or driver, read `skills/hub-reference/rules/logging-conventions.md` in full.

## Boundary

- Guard debug logs with `logEnable` and descriptive info logs with `txtEnable`.
- Drivers turn debug logging off after 30 minutes.
- Never log secrets or tokens.
