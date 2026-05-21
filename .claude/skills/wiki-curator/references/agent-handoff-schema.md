# Agent handoff schema

Use this schema when another agent passes knowledge to the wiki-curator.

```yaml
request_type: ingest | update | query | reconcile
source_agent: string
submitted_at: YYYY-MM-DDTHH:MM:SSZ
confidence: high | medium | low
scope: short description of the domain, crawl, project, or task
source_files:
  - path: raw/source-file-or-url
    type: url | markdown | text | image | screenshot | docx | pptx | xlsx | pdf | code | other
    description: short provenance note
suggested_pages:
  - title: Orders API
    folder: pages/apis
    reason: API contract and endpoints were extracted
facts:
  - statement: The Orders API supports idempotency keys.
    confidence: high
    sources:
      - raw/api-spec.yaml
    suggested_page: Orders API
relations:
  - source: Orders API
    relation: uses
    target: Idempotency Key
business_rules:
  - rule: Refunds require approval before settlement.
    confidence: medium
    sources:
      - raw/refund-workflow.md
open_questions:
  - Who owns the refund approval workflow?
requested_action: create pages, update pages, answer query, merge duplicates, or validate links
```

## Response receipt

After processing, return:

```yaml
status: completed | partially-completed | deferred | rejected
pages_created:
  - Page Title
pages_updated:
  - Page Title
facts_accepted: number
facts_deferred: number
facts_rejected: number
log_entry: path or summary
review_items:
  - item needing human or agent review
```
