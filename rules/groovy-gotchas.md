---
alwaysApply: true
description: Silent-failure traps in Hubitat Groovy the compiler does not catch
---

# Groovy Gotchas

## Required Read

- Before writing or reviewing Hubitat Groovy, or diagnosing code that saves but misbehaves, read `skills/hub-reference/rules/groovy-gotchas.md` in full.

## Boundary

- Test presence with `!= null`, never Groovy truth.
- Guard non-required device inputs against null.
- Read an `HttpResponseException` status only through a guarded helper, never `e.statusCode`.
- Never pin a `cmdVersions()` entry below the device's real command-class version.
- `@Field static` data is shared across instances and lost on reboot.
