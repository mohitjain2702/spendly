# Spec: Login and Logout

## Overview
Make the existing `/login` page functional and replace the `/logout` stub. A registered user submits their email and password; the server checks the password against the stored hash and remembers the user in Flask's signed session cookie. Logging out clears that session. The navbar changes to reflect whether someone is signed in. This follows registration (Step 2), which creates accounts but does not sign anyone in, and it provides the logged-in user id that the profile page (Step 4) and the expense routes (Steps 7–9) need.

## Depends on
- Step 1 — Database setup (`users` table, `get_db()`, seeded demo user)
- Step 2 — Registration (`get_user_by_email()`, `app.secret_key`, flash messages on the login page)

## Routes
- `GET /login` — render the login form (already exists); if already signed in, redirect to `/` — public
- `POST /login` — check the credentials; on success store the user in the session and redirect to `/`; on failure re-render the form with an error — public
- `GET /logout` — clear the session, flash a message and redirect to `/login` (replaces the stub) — public; harmless if nobody is signed in

After login the user goes to the landing page because `/profile` is still a stub. Step 4 can change that redirect. Do not implement any other stub route.

## Database changes
No database changes. `users` already has `email` and `password_hash`, and `get_user_by_email(email)` already exists in `database/db.py`. No new helpers are needed.

## Templates
- **Create:** none
- **Modify:**
  - `templates/login.html` — re-fill the email after a failed submit (never the password). The `error` box and flashed success messages already work.
  - `templates/base.html` — navbar depends on `session.user_id`:
    - Signed out: "Sign in" and "Get started" (as now)
    - Signed in: the user's name as plain text, and a "Sign out" link to `url_for('logout')` using the existing `nav-cta` class (other nav links are hidden on screens under 600px, so this keeps sign out reachable on phones)

## Files to change
- `app.py` — import `session` and `check_password_hash`; make `/login` accept `GET` and `POST`; implement `/logout` and move it out of the placeholder section
- `templates/login.html` — re-fill the email
- `templates/base.html` — signed-in and signed-out navbar

## Files to create
None. Automated tests are out of scope for this step, as in Step 2; verify by running the app.

## New dependencies
No new dependencies. Sessions are built into Flask and `check_password_hash` is part of werkzeug.

## Rules for implementation
- No SQLAlchemy or ORMs
- Parameterised queries only (`?` placeholders), never f-strings in SQL
- Passwords hashed with werkzeug; verify with `check_password_hash`, never compare, store or log plain text
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- Use `url_for()` for every link and redirect — no hardcoded URLs
- DB logic lives in `database/db.py` only; the route calls `get_user_by_email()`
- Strip and lowercase the submitted email before lookup, matching how registration saves it; do not strip the password
- Unknown email and wrong password must show the same message, "Invalid email or password.", so the form does not reveal which emails are registered
- Do not apply the 8-character minimum at login: the demo password `demo123` has 7 characters
- A failed login returns status 400, like a failed registration
- On success call `session.clear()` first, then store only `user_id` and `user_name`; never put the password or its hash in the session, because the cookie is signed but not encrypted
- On logout call `session.clear()` before `flash()`, otherwise the message is cleared too
- No CSS additions; reuse existing classes
- Do not add login protection to the stub routes; each one gets it in its own step
- Port stays 5001

## Definition of done
- [ ] `GET /login` renders the form when signed out
- [ ] Signing in as `demo@spendly.com` / `demo123` redirects to `/`, and the navbar shows "Demo User" and "Sign out"
- [ ] Signing in with `  DEMO@Spendly.com ` and the correct password also works
- [ ] A newly registered account can sign in
- [ ] A wrong password shows "Invalid email or password." and does not sign the user in
- [ ] An unknown email shows exactly the same message
- [ ] Submitting empty fields with browser validation bypassed shows the same error, not a 500
- [ ] After a failed login the email is pre-filled and the password is empty
- [ ] The user stays signed in after refreshing and after visiting other pages such as `/terms`
- [ ] Visiting `/login` while signed in redirects to `/`
- [ ] "Sign out" leads to the login page with "You have been signed out.", the navbar shows "Sign in" and "Get started" again, and the message is gone after a refresh
- [ ] Visiting `/logout` while signed out redirects to `/login` without an error
- [ ] "Sign out" is visible at phone width (under 600px)
- [ ] No hardcoded URLs, hex colors or new CSS rules were added
