# Spec: Profile Page

## Overview
Replace the `/profile` stub, which currently returns a raw string, with a fully designed profile page that renders static, hardcoded data. The page has four parts: a user info card, summary stats, a transaction history table and a category breakdown. The goal is to settle the complete UI layout before any real queries exist, so the design can be reviewed on its own and the templates are ready when Step 5 connects them to the database. All amounts are in rupees (₹).

## Depends on
- Step 1 — Database setup (the `CATEGORIES` list in `database/db.py` is the source for category names)
- Step 2 — Registration (users exist)
- Step 3 — Login and Logout (`session.user_id` and `session.user_name` identify the signed-in user)

## Routes
- `GET /profile` — render `profile.html` with hardcoded data; if nobody is signed in, redirect to `/login` — logged-in

No other new routes. Do not implement any other stub route (`/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete`).

## Database changes
No database changes. The page must not query the database in this step. `database/db.py` is not touched; the demo name and email are hardcoded in the route.

## Templates
- **Create:** `templates/profile.html` — extends `base.html` and has four sections:
  1. **User info card** — avatar with the user's initial, name, email, and a "Member since" date
  2. **Summary stats** — row of cards: Total spent, Number of transactions, Top category (hardcoded values)
  3. **Transaction history table** — columns Date, Description, Category, Amount; about 8 hardcoded rows, newest first, amounts shown as `₹1,800.00`
  4. **Category breakdown** — one row per category with the name, the ₹ amount, the percentage of total, and a horizontal bar whose width matches the percentage
- **Modify:**
  - `templates/base.html` — make the signed-in user's name in the navbar a link to `url_for('profile')`

## Files to change
- `app.py` — replace the `profile()` stub with a route that redirects to `login` when `user_id` is not in the session and otherwise renders `profile.html` with hardcoded context (user, stats, transactions, categories); move it out of the "Placeholder routes" section
- `templates/base.html` — navbar name links to the profile page

## Files to create
- `templates/profile.html`
- `static/css/profile.css` — styles for the profile page only, linked from `profile.html` through the `{% block head %}` block of `base.html`

## New dependencies
No new dependencies.

## Rules for implementation
- No SQLAlchemy or ORMs
- Parameterised queries only — none are needed in this step, since there are no queries
- Passwords hashed with werkzeug — not touched here; never put a password or hash in the template context
- Use CSS variables — never hardcode hex values; use the variables already in `style.css` (`--accent`, `--paper-card`, `--border`, `--radius-md`, `--font-display` and so on)
- All templates extend `base.html`
- Use `url_for()` for every link, including the stylesheet; no hardcoded URLs
- Hardcoded data is passed from the route to the template as plain Python lists and dicts; the template loops over it with Jinja2. Nothing is typed into the HTML, so Step 5 only swaps the data source
- Percentages and bar widths must come from the passed-in amounts, not be typed separately. Compute them in the route and pass them in; the numbers must add up to 100%
- Category names in the hardcoded data must come from the existing categories (Food, Transport, Bills, Health, Entertainment, Shopping, Other)
- Currency is always ₹, never `$`
- Vanilla JS only; this page should not need any
- Responsive: the stats row and the info card stack vertically on screens under 600px, and the table scrolls horizontally rather than breaking the layout
- Do not add login protection to any other stub route
- Reuse existing global classes where they fit; put new rules only in `profile.css`
- Port stays 5001

## Definition of done
- [ ] Visiting `/profile` while signed out redirects to `/login`
- [ ] After signing in as `demo@spendly.com` / `demo123`, `/profile` renders a designed page, not a plain string
- [ ] The navbar name links to `/profile` and the link works from other pages
- [ ] The user info card shows an avatar initial, the name, the email and a member-since date
- [ ] The summary stats show total spent, transaction count and top category
- [ ] The transaction table shows at least 8 rows with date, description, category and amount, newest first
- [ ] All amounts display as `₹` with thousands separators and two decimals; no `$` appears anywhere
- [ ] The category breakdown lists each category with its amount, a percentage and a bar, and the percentages add up to 100
- [ ] The category totals and the stats agree with the transaction table
- [ ] At phone width (under 600px) the sections stack and the table scrolls sideways without the page scrolling sideways
- [ ] The page uses the same fonts and colours as the rest of the app
- [ ] The page's HTML contains no hex colours, no hardcoded URLs and no inline JS
- [ ] The other stub routes (`/expenses/add`, `/expenses/<id>/edit`, `/expenses/<id>/delete`) still return their placeholder text
- [ ] `database/db.py` is unchanged
