# Playwright Crawl Protocol

## Setup Commands

From project root:

```bash
npm install
pip install -r requirements.txt
playwright install
python crawler/main.py
```

Start team workspace:

```bash
bash scripts/start_tmux_team.sh
```

Run from orchestrator session:

```text
/start-crawl target_url="https://example.com/app" auth_mode="manual" crawl_scope="authorized-only" max_depth=3 browser_mode="headed" evidence_level="standard"
```

## Browser Defaults

Prefer headed mode for authenticated apps unless the user explicitly chooses headless and authentication does not require human intervention.

Recommended Playwright settings:

- viewport: 1440x1000
- locale: inherited/default unless specified
- reduced motion: reduce when supported
- ignore HTTPS errors: false unless orchestrator explicitly authorizes an internal/test environment
- record video: off by default; enable only if requested and safe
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

Collect visible and enabled:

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

## Safe Interaction Order

1. Direct page load.
2. Links with safe routes.
3. Menus and tabs.
4. Expand/collapse controls.
5. Pagination and filters when read-only.
6. Form field inspection without modification.
7. Test-value fill only if `fill-test-values` is allowed.
8. Submit only if `submit-safe-forms` is allowed and `safe_form_submit=true`.

## Capture Steps Per Page

1. Wait for stable page shell.
2. Capture URL and title.
3. Screenshot full page if practical.
4. Save redacted DOM.
5. Extract visible text summary.
6. Extract controls and links.
7. Extract form schema and validation text.
8. Capture console warnings/errors.
9. Capture network metadata only, not sensitive payloads.
10. Append JSONL state records.

## Failure Handling

For a failed page:

1. Save screenshot if safe.
2. Record URL, action, error, retryability.
3. Add to retry queue only once unless orchestrator requests more retries.
4. Continue to next queued item.

Do not terminate the full crawl for one bad page.
