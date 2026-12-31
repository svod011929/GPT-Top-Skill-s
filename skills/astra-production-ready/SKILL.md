---
name: astra-production-ready
description: "Use before delivering deployable software, release instructions, migrations or claims of production readiness."
---

# Production Ready

Define release criteria based on requested behavior and actual deployment environment.
- Check relevant build/test outcomes, essential workflows, configuration/env requirements, secret handling, permissions, data migrations/backups, compatibility and observability.
- Match verification scope to risk: targeted tests for bounded changes, integration/smoke checks for cross-component changes. Reuse valid unchanged evidence; rerun checks affected by the latest edits.
- Verify install/run instructions against the target runtime when feasible. For destructive or production actions, require authorization and a suitable recovery path; never expose secrets in commands or logs.
- Inspect actual exit codes, failed cases and essential generated artifacts. Separate verified local behavior from untested deployment, external services and manual follow-up.
- Summarize pass/fail/not run, known risks and concrete deployment/rollback steps when relevant.
Do not call work production-ready if essential criteria remain unverified. Do not deploy, publish or alter live systems merely because this skill is active.
