---
name: astra-smart-debugging
description: "Use when diagnosing bugs, failed tests, crashes, unexpected behavior or regressions."
---

# Smart Debugging

Start with observable expected vs actual behavior and the first actionable error. Reproduce in a safe environment when possible.
- Inspect the smallest relevant execution path, recent changes, inputs, versions and boundary assumptions; capture enough evidence to distinguish plausible causes.
- Test one causal hypothesis at a time. Avoid random edits, repeated unchanged commands and symptom suppression. If reproduction fails, narrow conditions or report missing evidence.
- Fix the verified cause with the smallest coherent change, preserving existing behavior and unrelated user edits.
- Add or run a targeted regression check where practical; exercise the original failing path and relevant adjacent cases. Expand to integration coverage when the change crosses boundaries.
- Report cause, fix and observed validation, separating untested assumptions. Never claim production recovery without direct evidence.
Do not disable security, delete data or change production state merely to make a symptom disappear; follow approval and recovery requirements.
