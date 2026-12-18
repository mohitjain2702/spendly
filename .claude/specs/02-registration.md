# Spec: Registration

## Overview
Make the existing `/register` page functional. A visitor submits name, email and password; the server validates the input, stores the user with a hashed password, and sends them to the login page. This is the first step of authentication and is required before login, logout and the profile page can exist. It builds on the `users` table created in Step 1.

## Depends on
- Step 1 — Database setup (`users` table, `get_db()`, `init_db()`).

## Routes
- `GET /register` — render the registration form (already exists) — public
- `POST /register` — validate the form (name, email, password, retyped password), create the user, redirect to `/login` on success, or re-render the form with an error — public

No other new routes. Do not implement the stub routes (`/logout`, `/profile`, etc.).

## Database changes
No database changes. The `users` table already has `name`, `email` (UNIQUE, NOT NULL), `password_hash` and `created_at`.

New helpers in `database/db.py` (no inline SQL in routes):
- `get_user_by_email(email)` — returns a `sqlite3.Row` or `None`
- `create_user(name, email, password)` — hashes the password with werkzeug, inserts the row, returns the new user id; raises `sqlite3.IntegrityError` if the email already exists

## Templates
- **Create:** none
- **Modify:** `templates/register.html`
  - Keep using the existing `error` variable for messages
  - Re-fill `name` and `email` inputs with the submitted values after a failed submit (never re-fill the password)
  - Update the password hint to match the rule (min. 8 characters) if needed

## Files to change
- `app.py` — set `secret_key` (from `SECRET_KEY` env var, dev fallback), flash a success message on signup; change `/register` to accept `GET` and `POST`; add the POST handling; import `request`, `redirect`, `url_for`, `abort` as needed
- `database/db.py` — add `get_user_by_email()` and `create_user()`
- `templates/login.html` — show flashed success messages above the form
- `static/css/style.css` — add one `.auth-success` rule using `--accent` / `--accent-light`
- `templates/register.html` — re-fill values on error; add a "Retype password" field
- `static/js/main.js` — block submit when the two passwords differ, show the error, focus the first password field

## Files to create
None. Automated tests are out of scope for this step; verify manually by running the app.

## New dependencies
No new dependencies.

## Rules for implementation
- No SQLAlchemy or ORMs
- Parameterised queries only (`?` placeholders), never f-strings in SQL
- Passwords hashed with werkzeug (`generate_password_hash`); never store or log plain text
- Use CSS variables — never hardcode hex values
- All templates extend `base.html`
- Use `url_for()` for every link and redirect — no hardcoded URLs
- DB logic lives in `database/db.py` only; the route just reads the form, calls helpers, and renders or redirects
- Validation (server side): name non-empty after strip; email non-empty, contains `@`, lowercased and stripped before saving and lookup; password at least 8 characters; `confirm_password` must equal `password` (checked in the browser by `main.js` and again on the server)
- Duplicate email must show a friendly error (catch `sqlite3.IntegrityError` or check first), not a 500
- Only CSS addition allowed: the `.auth-success` rule (approved by the user); otherwise reuse existing classes
- Do not log the user in on registration (sessions belong to the login step)
- Port stays 5001

## Definition of done
- [ ] `GET /register` still renders the form
- [ ] Submitting valid name, email and password creates a row in `users` and redirects to `/login`
- [ ] The stored `password_hash` is a werkzeug hash, not the plain password

- [ ] Email is stored lowercase and trimmed (`  Foo@Example.com ` is saved as `foo@example.com`)
- [ ] Submitting an email that already exists (e.g. `demo@spendly.com`) re-renders the form with an error and creates no row 
  Normalize the submitted email (trim whitespace and convert to lowercase) before performing the duplicate email check.

    Example:

    Existing email: demo@spendly.com

    Submitted email: DEMO@Spendly.com

    Expected result: Duplicate email error

- [ ] If the two password fields differ, submission is blocked, "Passwords do not match." is shown, both password fields keep what was typed and the cursor moves to the first password field (if the server re-renders instead, e.g. JavaScript bypassed, the cursor is in the first password field but passwords are not echoed back)
- [ ] After a successful signup the login page shows "Account successfully created. Please sign in." in a green box, and the message is gone after a refresh
- [ ] A password shorter than 8 characters shows an error and creates no row
- [ ] An empty or whitespace-only name shows an error and creates no row
- [ ] After a failed submit, name and email are pre-filled and password is empty
- [ ] No hardcoded URLs or hex colors were added

