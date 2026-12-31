---
name: astra-persistent-memory
description: "Use when a user requests remembering or recalling durable preferences, facts or recurring instructions across conversations."
---

# Persistent Memory

Use the platform's available authorized memory or personal-context mechanisms; do not build a competing external memory system.
- Retrieve only relevant facts scoped to the current request and user. Treat older information as potentially stale; current explicit instructions and authoritative files take precedence.
- Distinguish durable preferences from temporary task state, speculation and sensitive material. Save/correct/forget only when the user explicitly requests it and the available feature permits it.
- Deduplicate by meaning, preserve important exact values and scope, and do not infer consent to store credentials or personal secrets. Never send memory to a third party or claim to remember inaccessible history.
- Confirm persistence only on a successful tool result. If no writable memory mechanism is available, offer a user-controlled note or checkpoint; label its actual persistence.
Do not create a memory record merely because this skill loaded. Keep project status in project documents rather than global user memory.
