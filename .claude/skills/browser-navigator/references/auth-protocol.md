# Browser Navigator Auth Protocol

## Principles

- The user must be authorized to access the target.
- Authentication support is allowed; bypassing security controls is not.
- Credentials and session artifacts are secrets and must never be persisted in project files.
- MFA, CAPTCHA, SSO approval, device trust, bot detection, and conditional access must be completed manually by the user.

## Modes

### manual

Use when the user wants to log in themselves.

Steps:
1. Launch headed browser.
2. Navigate to target URL.
3. Tell the user to complete login in the browser.
4. Wait for user confirmation.
5. Validate authenticated page is inside scope.
6. Resume crawl.

### credentials

Use only when the user voluntarily provides credentials for an account they are authorized to use.

Rules:
- Accept credentials only interactively or from a runtime secret mechanism.
- Never write credentials to `state/`, `evidence/`, `wiki/`, terminal logs, task briefs, or screenshots.
- Fill login once. If it fails, ask the user for help instead of repeated retries.
- Always redact password fields and common secret field names.

Recommended redaction keys:

```text
password, passcode, otp, token, csrf, xsrf, cookie, session, authorization, bearer, api_key, secret, credential, access_token, refresh_token, id_token
```

### sso

Use for enterprise identity providers.

Rules:
- Use headed browser.
- Let user complete MFA, CAPTCHA, approvals, device checks, or policy prompts.
- Do not automate IdP security checks.
- Record only sanitized blocker metadata.

### existing_session

Use when an authorized storage state or browser profile already exists.

Rules:
- Confirm it is user-approved.
- Do not copy cookies/tokens into evidence.
- If expired, switch to manual login behavior.

## Blocker Entry Format

Append to `state/blocked-pages.md`:

```markdown
## <timestamp> — <page_id or url>

- Task: <task_id>
- URL: <url>
- Block type: captcha | mfa | sso-approval | permission-denied | bot-check | security-warning | unknown
- Action taken: paused | skipped
- Evidence: <screenshot path if safe>
- Required help: <specific request>
- Status: open | resolved | skipped
```
