# Ingestion Skill

## Purpose

Ingest user-provided files from `input/`, summarize relevant content, extract candidate terminology/rules/workflows/entities, and connect those sources to the LLM Wiki and validation workflow.

## Arguments

```yaml
input_docs_path: input/
wiki_path: wiki/
allowed_file_types:
  - pdf
  - md
  - txt
  - csv
  - xlsx
  - png
  - jpg
  - html
link_to_rules: true
mark_source: user-provided
```

## Ingestion Workflow

1. Inventory files in `input/`.
2. Determine file type and safe extraction method.
3. Extract useful text, table summaries, image descriptions, or metadata.
4. Summarize content in `wiki/ingested-docs/<source-slug>.md`.
5. Extract candidate business rules and workflows.
6. Link content to existing wiki pages.
7. Create tasks for Business Rule Extractor or Validation Agent when relevant.
8. Update source inventory in `wiki/references/ingested-source-inventory.md`.

## Source Summary Template

```markdown
# Ingested Source: <Filename>

## Source Metadata
- File:
- Type:
- Ingested:
- Source authority: user-provided | authoritative-user-provided | background-context | unknown
- Limitations:

## Summary

## Extracted Terminology

## Candidate Business Rules
| Candidate | Source Evidence | Rule Type | Confidence | Next Step |
|---|---|---|---:|---|

## Workflows Mentioned

## Entities Mentioned

## Potential Conflicts With Crawled Evidence

## Links to Wiki Pages
```

## Authority Rules

- If the user explicitly says a document is authoritative, mark it `authoritative-user-provided`.
- Otherwise mark it `user-provided` or `background-context`.
- Do not treat a document as overriding live UI evidence without validation.
- Create contradiction tasks when documents and UI disagree.

## Sensitive Data Rules

Do not copy credentials, tokens, secrets, private keys, or sensitive identifiers into wiki pages. Summarize or redact instead.
