# Login Page — Manual Test Plan

Target: **https://www.saucedemo.com** (Swag Labs)

This is the manual test plan I would run on a login page before writing any automation.
It maps directly to the common QA interview question: *"How would you test a login page?"*

## Valid credentials (for reference)
- `standard_user` / `secret_sauce`
- `locked_out_user` / `secret_sauce` (expected to be blocked)
- `problem_user` / `secret_sauce` (known-buggy data)

## Functional — happy path
- [ ] Enter valid credentials → redirected to inventory page
- [ ] Username is case-sensitive
- [ ] Password is case-sensitive

## Functional — negative / invalid input
- [ ] Wrong password → error shown, stays on login page
- [ ] Wrong username → error shown
- [ ] Empty username + password → error shown
- [ ] Empty username only → error shown
- [ ] Empty password only → error shown
- [ ] Locked-out user → explicit "locked out" error
- [ ] Leading/trailing spaces in fields
- [ ] Very long username (boundary)
- [ ] Special characters / SQL-like input (injection attempt)

## UI / usability
- [ ] Error message is visible and readable
- [ ] Error clears when a new login attempt succeeds
- [ ] Password field masks input
- [ ] Enter key submits the form

## Security / session
- [ ] After login, session persists across page navigation
- [ ] Logout returns to login page and clears the session
- [ ] Browser "back" button after logout does not reveal the inventory

## Cross-browser / device
- [ ] Chrome, Firefox, WebKit render and behave identically
- [ ] Mobile viewport is usable (no overflow / cut-off fields)

## What makes a good bug report (my checklist)
1. **Title** — one line, states the problem and where.
2. **Steps to reproduce** — numbered, exact, minimal.
3. **Expected vs. actual** result.
4. **Environment** — browser, OS, screen size.
5. **Severity / priority** suggestion.
6. **Evidence** — screenshot or short screen recording.
