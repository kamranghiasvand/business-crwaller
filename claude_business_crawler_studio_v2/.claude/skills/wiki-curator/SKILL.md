# Wiki Curator Skill

## Purpose
Maintain an incremental LLM Wiki optimized for future Claude context loading.

## Arguments
- `wiki_path`: default `wiki/`
- `deduplicate`: default `true`
- `update_index`: default `true`
- `preserve_history`: default `true`

## Instructions
The wiki must be concise, link-rich, evidence-backed, incrementally updateable, and structured around entities, workflows, and rules.

When updating:
1. Preserve existing evidence.
2. Add new evidence.
3. Update confidence.
4. Add changelog entry.
5. Link related pages.
