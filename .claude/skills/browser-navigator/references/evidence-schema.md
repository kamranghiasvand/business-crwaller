# Browser Navigator Evidence Schema

## Directory Layout

```text
evidence/
  screenshots/
  dom/
  forms/
  network/
  console/
state/
  discovered-pages.jsonl
  visited-pages.jsonl
  failed-pages.jsonl
  blocked-pages.md
  session-log.md
  resume.md
```

## File Naming

```text
<session_id>_<seq>_<slug>.<ext>
```

Example:

```text
evidence/screenshots/20260521T120000Z_0007_settings-billing.png
```

## visited-pages.jsonl

One JSON object per page/state:

```json
{
  "session_id": "20260521T120000Z",
  "task_id": "BN-001",
  "page_id": "page-0007",
  "url": "https://example.com/app/settings",
  "normalized_url": "https://example.com/app/settings",
  "title": "Settings",
  "depth": 2,
  "status": "visited",
  "auth_state": "authenticated",
  "scope_status": "in_scope",
  "interaction_path": ["start", "sidebar:Settings"],
  "evidence": {
    "screenshot": "evidence/screenshots/20260521T120000Z_0007_settings.png",
    "dom": "evidence/dom/20260521T120000Z_0007_settings.html",
    "forms": "evidence/forms/20260521T120000Z_0007_settings.json",
    "network": "evidence/network/20260521T120000Z_0007_settings.jsonl",
    "console": "evidence/console/20260521T120000Z_0007_settings.jsonl"
  },
  "visible_text_summary": "Settings page with profile, billing, and notifications tabs.",
  "forms_found": 2,
  "validation_messages": ["Email is required"],
  "permissions_observed": ["Admin tab visible"],
  "discovered_routes": ["/settings/profile", "/settings/billing"],
  "blocked_reason": null,
  "errors": [],
  "redactions_applied": ["password", "token", "cookie", "authorization"],
  "handoff_recommended": ["business-rule-extractor", "validation-agent"],
  "created_at": "2026-05-21T12:03:22Z"
}
```

## discovered-pages.jsonl

```json
{
  "session_id": "20260521T120000Z",
  "discovered_from": "page-0007",
  "url": "https://example.com/app/settings/billing",
  "normalized_url": "https://example.com/app/settings/billing",
  "label": "Billing",
  "element_type": "link | button | tab | menu | form | pagination | route",
  "depth": 3,
  "scope_status": "in_scope | out_of_scope | unknown",
  "priority": "high | medium | low",
  "reason": "visible sidebar link",
  "created_at": "2026-05-21T12:04:10Z"
}
```

## failed-pages.jsonl

```json
{
  "session_id": "20260521T120000Z",
  "task_id": "BN-001",
  "url": "https://example.com/app/reports",
  "page_id": "page-0012",
  "failure_type": "timeout | navigation-error | js-error | permission-denied | unsafe-action | unknown",
  "message": "Timeout waiting for main content",
  "retryable": true,
  "evidence": {
    "screenshot": "evidence/screenshots/20260521T120000Z_0012_reports-timeout.png"
  },
  "created_at": "2026-05-21T12:10:44Z"
}
```

## forms JSON

```json
{
  "page_id": "page-0007",
  "url": "https://example.com/app/settings",
  "forms": [
    {
      "form_id": "form-1",
      "name": "Profile Settings",
      "method": "POST",
      "action": "/api/profile",
      "submit_controls": ["Save"],
      "fields": [
        {
          "label": "Email",
          "name": "email",
          "type": "email",
          "required": true,
          "placeholder": "name@example.com",
          "current_value_redacted": true,
          "validation_text": "Email is required"
        }
      ],
      "safe_to_submit": false,
      "notes": "Save appears to update account profile. Do not submit without explicit permission."
    }
  ]
}
```

## Redaction Rules

Before saving evidence, remove or mask:

- credentials
- tokens
- cookies
- authorization headers
- session IDs
- CSRF/XSRF tokens
- OTP/MFA codes
- API keys
- personal secrets
- hidden input values unless clearly non-sensitive

Use placeholders such as `[REDACTED_PASSWORD]`, `[REDACTED_TOKEN]`, and `[REDACTED_COOKIE]`.
