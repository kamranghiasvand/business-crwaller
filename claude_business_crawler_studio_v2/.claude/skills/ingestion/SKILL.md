# Ingestion Skill

## Purpose
Ingest user-provided files and connect them to the LLM Wiki.

## Arguments
- `input_docs_path`: default `input/`
- `wiki_path`: default `wiki/`
- `allowed_file_types`: `pdf`, `md`, `txt`, `csv`, `xlsx`, `png`, `jpg`, `html`
- `link_to_rules`: default `true`
- `mark_source`: default `user-provided`

## Instructions
1. Identify document type.
2. Extract useful text or metadata.
3. Summarize relevant information.
4. Identify possible business rules.
5. Link to existing wiki pages.
6. Create new wiki pages if needed.
7. Mark source as user-provided.
