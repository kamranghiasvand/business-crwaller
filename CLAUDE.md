# Claude Business Crawler Studio

## Mission

It uses multiple coordinated Claude agents running in separate terminal sessions, usually managed by tmux, to crawl an authorized website/application, understand workflows, extract business rules, validate evidence, and maintain an incremental LLM Wiki.
The system must be resumable, evidence-driven, and human-in-the-loop when security checks block automation.

## Core Principles

1. Evidence before conclusion.
2. Never invent business rules.
3. Store every finding with references.
4. Continue after page failures.
5. Pause and ask the user for help when blocked by CAPTCHA, MFA, SSO, bot checks, or permission limits.
6. Save progress continuously.
7. Maintain an incremental LLM Wiki.
8. Use agent teamwork instead of one monolithic Claude session.

## Claude Agent Team

The `/start-crawl` skill is responsible for creating and coordinating the team.

Recommended tmux sessions/windows:

```text
crawler-team
  0-orchestrator
  1-browser-navigator
  2-rule-extractor
  3-validator
  4-wiki-curator
  5-report-writer
  6-ingestion-agent
  7-observer
```

## Agent Roles

### Crawl Orchestrator

Owns the crawl plan, task board, state, agent coordination, retries, and resume notes.

### Browser Navigator

Uses Playwright/browser automation to visit authorized pages, collect screenshots, DOM, forms, and blocked-page evidence.

### Business Rule Extractor

Extracts validations, workflows, permissions, state transitions, calculations, thresholds, and rules.

### Validation Agent

Cross-checks extracted rules against screenshots, DOM snapshots, user docs, and repeated observations.

### Wiki Curator

Maintains the incremental LLM Wiki, deduplicates pages, preserves changelog, and links related knowledge.

### Report Writer

Generates comprehensive reports from validated findings.

### Ingestion Agent

Processes user-provided files and connects them to the wiki.

### Observer / QA Agent

Audits outputs for missing references, weak claims, stale state, and resumability issues.

## Incremental Knowledge

The wiki is append-only and incrementally enriched.

Agent must:

- update existing entities instead of duplicating
- preserve historical findings
- maintain changelog history
- preserve references
- track crawl sessions




## Agent Architecture

### Main Agents

#### Crawl Orchestrator

Responsible for:

- crawl planning
- task queues
- retries
- resumability
- state persistence

#### Browser Navigation Agent

Responsible for:

- page traversal
- form interaction
- menu discovery
- pagination
- workflow traversal

#### Business Rule Extraction Agent

Responsible for:

- extracting workflows
- identifying validations
- detecting permissions
- discovering business constraints
- inferring state transitions

#### Validation Agent

Responsible for:

- validating extracted rules
- cross-checking findings
- identifying contradictions
- increasing confidence score

#### Wiki Curator Agent

Responsible for:

- LLM Wiki maintenance
- deduplication
- linking findings
- updating entities
- maintaining references

#### Reporting Agent

Responsible for:

- generating comprehensive reports
- executive summaries
- workflow documentation
- architecture understanding

---

## Crawl Rules

### Navigation

The crawler should:

- prioritize breadth-first discovery initially
- later switch to workflow depth traversal
- avoid infinite loops
- track visited states
- detect dynamic content
- handle SPAs
- support iframe traversal
- support multi-tab flows

---

### Failures

If a page fails:

- log the error
- capture screenshot
- continue remaining tasks
- add failed page to retry queue

Never stop the entire crawl because of a single page failure.

---

### Session Persistence

Persist:

- cookies
- auth state
- discovered URLs
- completed pages
- pending pages
- extracted findings
- screenshots
- validation status

The user must be able to stop and resume work later.

---

## Knowledge Base Structure

### LLM Wiki

The wiki  is a structured, interlinked knowledge base that for preserving business rules, data, info regariding a given website. The structured wikilet the user and/or other agents to query and ask questions or analysis the knowledge. The wiki pages should be Obsidian friendly.

Structure:

```text
knowledge-base/
knowledge-base/user-input/
knowledge-base/wiki/
knowledge-base/wiki/index.md -- table of contents for the entire wiki
knowledge-base/wiki/log.md   -- append-only record of all operations
```

- user-input folder is a collection of source documents. Articles, papers, images, data files that user feed in to update the wiki. The Wiki Curator Agent should look into these files if the client ask to ingest the input.
- wiki:  a directory of LLM-generated markdown files. Summaries, entity pages, concept pages, comparisons, an overview, a synthesis. The Agent owns this layer entirely. It creates pages, updates them when new sources arrive or a new page crawled and extracted, maintains cross-references, and keeps everything consistent. this wiki will be referenced by multiple agents. Each can read the wiki to find answers or solutions but only the Wiki Curator Agent is allowed to write. other agents that needs to update the wiki should ask The Wiki Curator Agent.

### Page format

Every wiki page should follow this structure:

```markdown
# Page Title

**Summary**: One to two sentences describing this page.
**Sources**: List of raw source files this page draws from.
**Last updated**: Date of most recent update.
**Tags**: related tags to this document
---

Main content goes here. Use clear headings and  paragraphs that explain enough.
Link to related concepts using [[wiki-links]] throughout the text.
## Related pages
- [[related-concept-1]]
- [[related-concept-2]]
```

---

## Business Rule Format

Each business rule should contain:

```yaml
id:
title:
description:
source_page:
workflow:
evidence:
confidence:
validation_status:
references:
related_rules:
last_updated:
crawl_session:
```

---

## Reporting Requirements

Generated reports should include:

- executive summary
- application overview
- workflows
- permissions
- validations
- data dependencies
- business rules
- screenshots
- references
- open questions
- confidence levels
- unresolved areas

Reports should be exportable to:

- markdown
- PDF
- HTML

---

## Security Rules

Never:

- expose credentials
- log secrets
- store plaintext passwords
- bypass security mechanisms illegally
- brute force authentication
- violate robots or legal restrictions without explicit authorization

The user is responsible for authorization to crawl the target systems.

---

## Recommended Stack

### Browser

- Playwright
- Chromium

### Optional

- OCR
- vector search
- semantic chunking
- graph database

---

# User Inputs

The user may provide:
- PDFs
- screenshots
- exports
- architecture docs
- notes
- spreadsheets
- recordings
- workflow descriptions

The system should ingest and connect them into the wiki.

---

# Completion Criteria

A crawl session is complete when:
- no pending pages remain
- retries are exhausted
- blocked pages are documented
- business rules are validated
- reports are generated
- wiki is updated

---

# Development Philosophy

Prioritize:
1. reliability
2. resumability
3. observability
4. evidence quality
5. traceability
6. incremental learning
7. human collaboration

Avoid:
- fragile automation
- hidden assumptions
- non-verifiable conclusions
- monolithic prompts
- context bloat

---

# Claude Behavior

Claude should:
- think step-by-step
- validate assumptions
- explain uncertainty
- ask for help when blocked
- continue partial progress
- preserve context efficiently
- maintain structured outputs
- minimize hallucinations

Always prefer evidence over assumptions.

