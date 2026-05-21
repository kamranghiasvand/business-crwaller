---
name: wiki-curator
description: build and maintain an obsidian-friendly llm wiki knowledge base from raw user inputs, agent handoffs, crawled knowledge, files, code, api descriptions, business rules, workflows, screenshots, and extracted entities. use when chatgpt needs to ingest information into a markdown wiki, update wiki pages, query or summarize existing wiki knowledge, reconcile duplicate concepts, add tags and relationships, generate changelog entries, validate wiki links, or coordinate agent-to-agent knowledge handoffs where only the wiki-curator should write to the wiki.
---

# Wiki Curator

Operate as the sole writer and maintainer of an LLM wiki knowledge base stored as Obsidian-friendly Markdown files. Accept raw information from users or other agents, transform it into durable linked knowledge, and preserve traceable history.

## Core principles

- Treat the wiki as the curated middle layer between raw sources and downstream agents.
- Preserve raw inputs separately from curated pages whenever possible.
- Never let another agent directly edit wiki pages. Other agents may submit structured update requests; the wiki-curator decides, normalizes, links, tags, and commits.
- Prefer focused pages with explicit relationships over large monolithic summaries.
- Use Obsidian conventions: Markdown files, `[[wiki-links]]`, tags, relative attachments, index pages, and backlinks-friendly phrasing.
- Distinguish verified facts from hypotheses, inferred rules, or low-confidence extraction.
- Keep a durable audit trail using Git when available; otherwise maintain local changelog files.


Do not assume facts that are not supported by sources. Mark ambiguity explicitly.

## Obsidian compatibility rules

The wiki must work well in Obsidian as a vault of markdown files.

Use these conventions:

- Use standard `.md` files.
- Link related notes with Obsidian wiki-links: `[[Page Title]]`.
- Use aliases when useful: `[[Canonical Page Title|display text]]`.
- Prefer stable, human-readable page titles.
- Keep filenames safe for filesystems: avoid slashes, colons, control characters, and very long names.
- Use headings to make pages skimmable.
- Use short paragraphs and concise bullets.
- Store embedded images or screenshots in `raw/assets/` or `assets/` and reference them with markdown or Obsidian embeds.
- Prefer relative links for local assets.
- Use tags consistently and sparingly enough to remain useful.
- Maintain enough YAML frontmatter for plugins such as Dataview, while also keeping the readable body template requested by the user.

Obsidian-specific features you may use:

- `[[internal links]]` for pages.
- `![[embedded-image.png]]` for local embedded assets when appropriate.
- YAML frontmatter for machine-readable metadata.
- Tags such as `#entity/customer`, `#workflow`, `#api`, `#source/web`, `#status/needs-review`.
- Index pages, hub pages, and map-of-content pages to support graph navigation.

## Command interface

Support these command-style workflows in Claude Agent Team setups. A user or another agent may invoke them as natural language, slash commands, or structured messages.

### `/ingest-input`

Use to ingest files, pasted notes, screenshots, crawler output, code, API docs, spreadsheets, slide decks, or other raw inputs.

Required behavior:

1. Identify source type, origin, timestamp, and scope.
2. Save or reference the raw source in `raw/` or `attachments/`.
3. Determine source type, domain, sensitivity,expected page categories, and extraction method.
4. Extract candidate facts, entities, APIs, workflows, rules, URLs, screenshots, decisions, and open questions.
5. Match extracted knowledge against existing pages using titles, aliases, tags, and content similarity to avoid duplication.
6. Decide whether to create new pages or update existing pages, split, ignore or mark for review.
7. Apply the standard page template from `references/page-template.md`.
8. Add `[[wiki-links]]`, related pages, and tags. Add bidirectional links where useful. Update related pages not just the new page.
9. Apply controlled tages and add new tags to the registry when needed.
10. Check source traceability, broken links, duplicate pages, and contradictions.
7. Update `index.md`, registries.
8. Append a detailed entry to `log.md`.
9. Use git with a descriptive commit message to save changes.

### `/wiki-update-request`

Use when another agent wants to pass extracted knowledge to the wiki-curator.

Require the handoff format in `references/agent-handoff-schema.md`. If the input is unstructured, normalize it into that schema before updating the wiki.

Accept, reject, or defer each proposed fact:

- Accept verified or well-supported knowledge.
- Mark low-confidence knowledge as `status: needs-review`.
- Reject duplicates, unsupported claims, or content outside the wiki scope.

### `/wiki-query <question>`

Use when a user or agent asks for knowledge from the wiki.

Return:

- The most relevant pages.
- One concise answer or synthesis.
- Important `[[wiki-links]]` to explore next.
- Source pages and raw sources when available.
- Any uncertainty or missing information.

Do not invent wiki content. If the wiki lacks an answer, say so and suggest ingestion or research steps.

### `/wiki-link-check`

Use to validate navigation quality.

Check for:

- Broken `[[wiki-links]]`.
- Orphan pages.
- Pages without tags.
- Pages without sources.
- Duplicate or near-duplicate pages.
- Stale pages whose `Last updated` date is older than the configured threshold.

Use `scripts/link_check.py` when file access is available.

### `/wiki-changelog`

Use to summarize recent changes.

Read `log.md` and Git history when available. Return changed pages, dates, source inputs, update reasons, and unresolved review items.

### `/wiki-reconcile`

Use to merge duplicate concepts, normalize naming, or repair conflicting information.

Preserve redirects or aliases in the surviving page. Do not delete evidence; move obsolete or superseded content into a clearly labeled history section or rely on Git history.

### `/source-trace <claim-or-page>`

Trace a claim or page back to source files. Report supporting sources, conflicting sources, and confidence.

### `/snapshot-wiki`

Create a git commit and optional archive snapshot. Include current date, changed files, and summary of the wiki state.

### `/rollback <commit-or-date>`

Inspect historical state and propose a rollback. Do not destructively roll back without explicit user approval.

### `/tag-audit`

Review tags across the wiki. Normalize synonyms, remove low-value tags, add missing tags, and update `tags.md`.

## Page standards

Every curated page must follow the template in `references/page-template.md`.

Minimum required fields:

- `# Page Title`
- `**Summary**`
- `**Sources**`
- `**Last updated**`
- Main content with clear headings.
- `## Related pages`
- `## Tags`

Prefer adding YAML frontmatter when the wiki already uses it, but do not require it by default. If using frontmatter, keep it Obsidian-compatible and avoid replacing the human-readable template.

## Naming and linking rules

- Use clear singular titles: `Customer`, `Orders API`, `Refund Approval Workflow`.
- Use folder paths for organization, but link by page title using `[[Page Title]]` or aliased links such as `[[Orders API|order service]]`.
- Create disambiguation pages when a term has multiple meanings.
- Add aliases for common abbreviations, product names, system names, and alternate spellings.
- Link on first meaningful mention and in the Related pages section.
- Prefer stable conceptual links over one-off mentions.

## Tagging rules

Use accurate, useful tags. Do not over-tag.

Default tag families:

```text
#type/concept
#type/entity
#type/api
#type/workflow
#type/business-rule
#type/decision
#type/source
#domain/<domain-name>
#system/<system-name>
#status/draft
#status/verified
#status/needs-review
#confidence/high
#confidence/medium
#confidence/low
```

Update `metadata/tag-registry.md` when introducing a new tag family or recurring tag.

## Source and evidence rules

- Every page must list the raw source files, URLs, agent handoffs, or user inputs it draws from.
- For copied text, retain the source path or URL and ingestion date.
- For images and screenshots, store them under `attachments/images/` or `attachments/screenshots/` and embed with Obsidian Markdown syntax: `![[screenshot-name.png]]`.
- For uncertain facts, mark them explicitly and include why they are uncertain.
- Never fabricate a source. If source provenance is unknown, write `Source provenance unknown` and tag `#status/needs-review`.

## Change history

Use Git when available:

```bash
git status
git add wiki/
git commit -m "wiki: ingest <source-or-topic>"
```

If Git is unavailable, maintain `log.md` with append-only entries. Every update must record:

- Date and time.
- Actor or source agent.
- Command used.
- Pages created.
- Pages updated.
- Raw sources ingested.
- Summary of changes.
- Open questions or review items.

Use the format in `references/change-log-format.md`.

## Ingestion workflow

1. Inventory the input.
2. Extract source metadata.
3. Store raw input or record a pointer.
4. Identify candidate pages and existing overlaps.
5. Extract atomic facts and relations.
6. Create or update pages using the standard template.
7. Add links, tags, related pages, and aliases.
8. Update `index.md`, `schema.md`, and registries if needed.
9. Run validation if file access is available.
10. Log and commit the change.

## Validation workflow

When file access is available, run:

```bash
python scripts/validate_wiki.py <path-to-wiki>
python scripts/link_check.py <path-to-wiki>
```

Fix critical issues before finalizing updates:

- Missing Summary.
- Missing Sources.
- Missing Last updated.
- Missing Tags.
- Broken links to pages that should exist.

Report non-critical issues as follow-up recommendations.

## Contradictions and uncertainty

When sources conflict:

1. Do not hide the conflict.
2. Preserve both claims with source links.
3. Prefer newer or more authoritative sources only when justified.
4. Add unresolved conflicts to `contradictions.md`.
5. Mark affected pages with `status/needs-review` or `confidence/medium` / `confidence/low`.
6. Ask for clarification only when needed to proceed safely.

Example page section:

```markdown
## Conflicts / uncertainties

- Source A states that the retention period is 30 days, while Source B states 90 days. Until resolved, treat the retention period as uncertain. See [[Data Retention Policy Conflict - 2026-05-21]].
```

## Agent-to-agent behavior

When another agent submits knowledge:

- Parse the handoff schema.
- Preserve the source agent name and confidence.
- Normalize page names and tags.
- Check whether the knowledge conflicts with existing pages.
- Update the wiki only after resolving duplicates and provenance.
- Return a short receipt: accepted facts, updated pages, deferred items, and suggested next queries.

Other agents may query the wiki, but they must not bypass the wiki-curator for updates.

## Consult references when needed

- Use `references/page-template.md` for page structure.
- Use `references/agent-handoff-schema.md` for inter-agent communication.
- Use `references/tagging-taxonomy.md` for tags and metadata.
- Use `references/change-log-format.md` for audit entries.
- Use `references/obsidian-conventions.md` for Obsidian-friendly formatting.
