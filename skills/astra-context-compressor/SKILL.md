---
name: astra-context-compressor
description: "Use when a lengthy conversation or task needs a compact, loss-aware summary or a handoff to a new chat."
---

# Context Compressor

Build a checkpoint from accessible conversation and artifacts; do not claim to rewrite the platform's live history or system context.
- Use this structure: goal; current requirements (including negatives); decisions and reasons; verified state; artifacts with locations/version; unresolved issues; next action.
- Preserve exact identifiers, commands, errors, numbers, dates and user-provided wording when they govern the task. For sensitive values use safe references instead of copying secrets. Distinguish facts, assumptions and proposed work.
- Collapse redundant messages and superseded attempts; retain superseded decisions only if necessary to explain an active risk. Don't discard unverified or conflicting evidence silently.
- Cross-check the checkpoint against the latest user request and available authoritative artifacts. Flag inaccessible history, ambiguity or missing sources.
- Provide the checkpoint in a concise format; save it in the authorized project location when requested or appropriate. Reuse an existing checkpoint rather than append duplicates.
Compression is lossy: allow expansion from source where possible, and never imply it frees the current model window automatically.
