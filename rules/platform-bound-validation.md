---
alwaysApply: true
description: Behavior-scoped authority for testing Hubitat runtime paths that CI cannot host faithfully
---

# Platform-Bound Validation

## Required Read

- Before deciding test coverage for Hubitat runtime behavior, relying on `testing-standards`' Platform-Bound Untestable Carve-Out, or writing a live-hub validation procedure, read `skills/hub-reference/rules/platform-bound-validation.md` in full.

## Boundary

- This rule is the consuming-plugin authority of record for that carve-out.
- The exemption covers only the smallest invocation layer of scheduler, lifecycle-dispatch and live device behavior.
- Deterministic logic in the same file stays under CI tests.
- Keep live-hub procedures in `docs/manual-validation.md`, linked from the PR test plan with the observed result.
