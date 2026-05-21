# /browser-navigate

Use this command to assign or resume Browser Navigator work from the Claude Agent Team.

## Example

```text
/browser-navigate task_id="BN-001" target_url="https://example.com/app" auth_mode="manual" crawl_scope="same-domain" max_depth=3 evidence_level="standard" browser_mode="headed"
```

## Behavior

Invoke `.claude/skills/browser-navigator/SKILL.md` and follow the Browser Navigator agent definition in `.claude/agents/browser-navigator.md`.

The command must:

1. Read the browser navigator brief if present.
2. Confirm crawl scope and allowed actions.
3. Start or resume Playwright/browser navigation.
4. Capture evidence for authorized pages only.
5. Update visited, discovered, failed, blocked, session, and resume files.
6. Hand off page observations to the rule extractor and validator.
