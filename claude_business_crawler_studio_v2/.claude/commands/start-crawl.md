# /start-crawl

Use this command to start the Claude Agent Team crawl.

## Example

```text
/start-crawl target_url="https://example.com/app" auth_mode="manual" crawl_scope="same-domain" max_depth=3 evidence_level="standard" browser_mode="headed"
```

## Behavior

This command invokes:

```text
.claude/skills/start-crawl/SKILL.md
```

It must initialize tmux agents, create state files, start browser navigation, coordinate extraction, update the LLM Wiki, and maintain resume state.
