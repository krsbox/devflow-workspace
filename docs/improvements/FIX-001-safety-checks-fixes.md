```markdown
# Improvement Proposal: Fixes for test_safety_checks failures

- **ID**: FIX-001
- **Category**: Bugfix
- **Status**: In Progress
- **Priority**: High
- **Author**: Copilot
- **Reviewers**: Gemini, AmazonQ, Warp, Copilot
- **Date**: 2025-10-22

---

## What?

This proposal documents a small, focused set of bugfixes addressing failing tests in `test_safety_checks.py` and hardening the rule loading pipeline.

The changes include:

- Small bugfixes to pass the existing failing tests in `packages/devflow-intelligence`.
- New regression tests:
  - Verify an Issue created with a `file` field yields a `.target` attribute as expected.
  - Verify loading a rules JSON that contains `category` and `enabled` fields works and does not break when extra/unknown keys are present.
- Harden `_load_rules` implementation to:
  - Tolerate and ignore unknown keys in rules JSON to maintain backward compatibility.
  - Normalize fields: ensure `enabled` defaults to `true` when missing, keep `category` optional, and map severity values to the canonical set (critical, high, medium, low, info).
  - Provide backward-compatible shims for internal data classes (`Issue`, `CustomRule`) so older callers continue to work.

## Why?

The project prefers a tolerant rule loader and backward-compatible internal data structures. Fixing the failing tests and adding regression coverage prevents future regressions and keeps the rules system flexible for extensions or external rules with extra metadata.

## How?

Implementation steps (this aligns with the project TODOs):

1. Update `packages/devflow-intelligence` codebase:
   - Harden `_load_rules` to ignore unknown JSON keys and provide sensible defaults.
   - Add mapping/validation for `severity` values.
   - Ensure `Issue` and `CustomRule` constructors accept both old and new fields.

2. Add tests under `packages/devflow-intelligence/tests`:
   - test_issue_file_yields_target: covers Issue(file=...) yields `.target`.
   - test_load_rules_with_extra_keys: ensures rules JSON with `category`, `enabled`, and unknown keys loads without error and produces expected `CustomRule` values.

3. Run full package test suite and project quality gates: `make test`, `make lint`, `make type-check`, `make check-all`.

4. Fix any additional failures surfaced by the tests.

5. Prepare a PR with the changes, reference `FIX-001` and tag reviewers: Gemini, AmazonQ, Warp, Copilot.

---

## Acceptance criteria

- All tests in `packages/devflow-intelligence` pass locally.
- New regression tests cover the behaviors mentioned above.
- `make check-all` passes (lint, type-check, tests).
- No breaking changes to public APIs; internal shims are backward compatible.

## Migration notes

No migration is required for existing rules or stored data. The loader ignores unknown keys, so adding optional fields to rule files will not break compatibility.

## Discussion & History

Add comments, review notes, and link to the PR once created.

```
