---
name: astra-smart-file-reader
description: "Use when investigating large codebases, logs, documents or datasets where full-file reads would add unnecessary context."
---

# Smart File Reader

Start with filenames, structure and a narrow search for identifiers, errors or headings. Use available search/index tools; in a shell prefer targeted rg and line ranges over recursive dumps.
- Respect source-specific access rules and required full reads. Identify the authoritative file/version before sampling.
- Read the matching section plus sufficient surrounding lines, declarations, callers, configuration or table headers to interpret it. Inspect the complete relevant unit before changing it.
- Expand across linked references when needed; check pagination, encoding, generated files and stale indexes. Never assume a search miss proves absence.
- Return precise file/line or section references and material conclusions; avoid repeating already-read text unless the file changed or a gap remains.
- For broad reviews, safety checks, migrations or obligations covering a whole file, broaden coverage as needed. Do not silently substitute samples for exhaustive analysis.
If shell or file search is unavailable, use authorized document search or request the missing file rather than fabricate its contents.
