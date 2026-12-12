---
alwaysApply: true
description: Hubitat app lifecycle callbacks and the subscribe/reinitialize idiom that keeps an app working
---

# App Lifecycle

## Required Read

- Before writing, reviewing or debugging a Hubitat app's `definition()`, lifecycle callbacks, subscriptions, schedules, settings changes or startup handling, read `skills/hub-reference/rules/app-lifecycle.md` in full.

## Boundary

- Set `menu` explicitly in every app `definition()`.
- `installed()` calls `updated()`; `updated()` calls `unsubscribe()` before re-subscribing.
- Initialize every `state.*` collection on each entry point that reads it, including `hubStartupHandler()`.
- Pass each handler name as a string that resolves to a defined method.
- Commit an installed app's configuration through a UI Done.
