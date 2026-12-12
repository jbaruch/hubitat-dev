---
alwaysApply: true
description: When to use attributes/sendEvent vs state/atomicState in Hubitat apps and drivers
---

# State vs. Attributes

## Required Read

- Before choosing between `sendEvent` attributes and `state`, or judging a device's liveness or a value's freshness, read `skills/hub-reference/rules/state-vs-attributes.md` in full.

## Boundary

- Never derive liveness from a value attribute's timestamp.
- Keep device references and other live objects out of `state`.
- Confirm an implausible reading against the raw frame; never dismiss it as noise.
