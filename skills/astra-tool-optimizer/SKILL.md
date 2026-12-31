---
name: astra-tool-optimizer
description: "Use when multi-step tool work, repetitive queries or high-volume command outputs could waste resources."
---

# Tool Optimizer

Choose the smallest tool operation that returns reliable evidence. Batch independent compatible reads; do not batch dependent actions blindly.
- Use supported limits, field selection, filters and pagination. Prefer exact identifiers and focused queries; expand on partial or ambiguous results. Reuse a current result rather than reissue the same call.
- For large shell outputs, capture raw output locally when appropriate and preserve exit status. Inspect summaries, errors and relevant surrounding lines; retain the raw locator for follow-up. Never let a pipe/filter hide failures or claim a truncated result proves success.
- Avoid retry loops: diagnose errors, change the approach, stop when blocked. Never repeat uncertain writes; verify state using the authorized route.
- Do not install proxies, hooks or external services automatically. Use only available, authorized tools, following their access, safety and verification rules.
Report meaningful failures and missing coverage; the objective is fewer redundant operations, not fewer necessary checks.
