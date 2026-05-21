# Chrome DevTools Crawl Protocol

## Setup

No separate installation required. The chrome-devtools MCP server is configured in `.mcp.json` and starts automatically when Claude Code launches.

Run from your Claude session:

```text
/start-crawl target_url="https://example.com/app" auth_mode="manual" crawl_scope="authorized-only" max_depth=3 browser_mode="headed" evidence_level="standard"
```

## MCP Tool Reference

All browser interactions are performed via chrome-devtools MCP tool calls. Key tools:

| Tool | Purpose |
|------|---------|
| `navigate` | Navigate to a URL |
| `screenshot` | Capture a full-page screenshot (returns base64 PNG) |
| `click` | Click an element by CSS selector or coordinates |
| `type` | Type text into an input field |
| `evaluate` | Execute JavaScript and return the result |
| `getHtml` | Get the current page's HTML source |
| `getTitle` | Get the current page title |
| `getConsole` | Retrieve buffered console log entries |
| `getNetworkRequests` | Retrieve buffered network request metadata |

## Browser Defaults

Prefer headed mode for authenticated apps unless the user explicitly chooses headless and authentication does not require human intervention.

Recommended settings (configure via MCP server options if needed):

- viewport: 1440x1000
- ignore HTTPS errors: false unless orchestrator explicitly authorizes an internal/test environment
- downloads: disabled unless requested

## Crawl Queue

Each queue item should contain:

```json
{
  "url": "https://example.com/app/settings",
  "depth": 2,
  "source_page_id": "page-0004",
  "interaction_path": ["start", "sidebar:Settings"],
  "priority": "medium",
  "state_hint": "tab:Billing"
}
```

## Scope Checks

Before visiting a URL or clicking a route-changing control:

1. Normalize URL.
2. Reject logout URLs unless user explicitly asks to test logout.
3. Reject external domains unless crawl scope allows them.
4. Reject destructive/action URLs:
   - delete
   - remove
   - revoke
   - cancel
   - submit
   - approve
   - reject
   - publish
   - pay
   - purchase
   - transfer
5. Respect `exclude_patterns`.
6. Respect `max_depth` and `max_pages`.

## Discovery Targets

Use `evaluate` to collect visible and enabled:

- `a[href]`
- buttons that cause navigation or open UI states
- menu items
- sidebar entries
- tabs
- breadcrumbs
- pagination controls
- search result links
- modal launchers
- accordions that reveal business rules or validations
- forms and fields

Example JS snippet to extract links:
```javascript
Array.from(document.querySelectorAll('a[href]')).map(a => ({
  href: a.href,
  text: a.innerText.trim().slice(0, 120)
}))
```

## Safe Interaction Order

1. Direct page load via `navigate`.
2. Links with safe routes via `navigate` or `click`.
3. Menus and tabs via `click`.
4. Expand/collapse controls via `click`.
5. Pagination and filters when read-only via `click`.
6. Form field inspection without modification via `evaluate`.
7. Test-value fill only if `fill-test-values` is allowed via `type`.
8. Submit only if `submit-safe-forms` is allowed and `safe_form_submit=true`.

## Capture Steps Per Page

1. Wait for stable page shell (use `evaluate` with `document.readyState`).
2. Get URL and title via `getTitle` and `evaluate(() => location.href)`.
3. Screenshot full page via `screenshot` — save base64 PNG to `evidence/screenshots/`.
4. Get redacted HTML via `getHtml` — strip sensitive field values before saving to `evidence/dom/`.
5. Extract visible text summary via `evaluate`.
6. Extract controls and links via `evaluate`.
7. Extract form schema and validation text via `evaluate`.
8. Capture console warnings/errors via `getConsole` — save to `evidence/console/`.
9. Capture network metadata only via `getNetworkRequests` — remove auth headers and payloads, save to `evidence/network/`.
10. Append JSONL state records to `state/visited-pages.jsonl`.

## Redacting Sensitive Data

Before saving DOM or form evidence, remove values from:

- `input[type=password]`
- `input[name*=token]`, `input[name*=secret]`, `input[name*=key]`
- Authorization and Cookie request headers in network logs

Use `evaluate` to blank sensitive values before calling `getHtml`.

## Failure Handling

For a failed page:

1. Save screenshot if safe.
2. Record URL, action, error, retryability.
3. Add to retry queue only once unless orchestrator requests more retries.
4. Continue to next queued item.

Do not terminate the full crawl for one bad page.
