# Change log format

Append entries to `log.md` in reverse chronological order unless the wiki already uses another convention.

```markdown
## YYYY-MM-DD HH:MM - <command or update title>

**Actor**: user | wiki-curator | <source-agent-name>

**Command**: `/ingest-input` | `/wiki-update-request` | `/wiki-query` | `/wiki-link-check` | `/wiki-reconcile`

**Sources ingested**:
- `raw/source-file.ext`

**Pages created**:
- [[Page Title]]

**Pages updated**:
- [[Existing Page]]

**Summary of changes**:
- Short bullet describing what changed and why.

**Open questions / review items**:
- Item requiring follow-up, or `None`.
```

When Git is available, also create an atomic commit with a message such as:

```text
wiki: ingest orders api crawl
wiki: update refund approval rules
wiki: reconcile customer entity pages
```
