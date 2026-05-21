# Browser Navigator Skill

## Purpose
Navigate the authorized target application using a browser-based approach and produce crawl evidence.

## Arguments
- `target_url`: starting URL
- `auth_mode`: `manual`, `credentials`, `sso`, `existing_session`
- `browser_mode`: `headed`, `headless`
- `crawl_scope`: authorized boundary
- `max_depth`: maximum discovery depth
- `max_pages`: maximum page count
- `include_forms`: inspect forms
- `safe_form_submit`: submit forms only if explicitly allowed
- `evidence_level`: `minimal`, `standard`, `full`

## Instructions
1. Launch Playwright browser.
2. Navigate to `target_url`.
3. Handle authentication according to `auth_mode`.
4. Detect menus, links, buttons, tabs, modals, pagination, and sidebars.
5. Save discovered URLs/states.
6. Visit pages within `crawl_scope`.
7. Save screenshot and DOM snapshot.
8. Record forms and validation messages.
9. Detect blocked/security pages.
10. Avoid destructive actions.
11. Continue after failures.

## Evidence Naming
```text
evidence/screenshots/<timestamp>_<slug>.png
evidence/dom/<timestamp>_<slug>.html
evidence/forms/<timestamp>_<slug>.json
```
