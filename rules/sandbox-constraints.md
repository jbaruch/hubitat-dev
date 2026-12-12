---
alwaysApply: true
description: What the Hubitat Groovy 2.4 sandbox forbids and the allowed-imports allow-list
---

# Sandbox Constraints

## Required Read

- Before writing or reviewing Hubitat Groovy imports or language features, read `skills/hub-reference/rules/sandbox-constraints.md` in full.

## Boundary

- No user-defined classes, threads, `sleep()`, `println()` or `getClass()`.
- Import only classes listed in `skills/hub-reference/allowed-imports.txt`.
- Groovy 2.4 language features only.
