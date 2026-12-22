import os
import sqlite3
from datetime import date

from flask import (
    Flask, flash, redirect, render_template, request, session, url_for
)
from werkzeug.security import check_password_hash

from database.db import (
    create_user, get_db, get_user_by_email, init_db, seed_db
)

app = Flask(__name__)
# The session cookie (signed-in user, flash messages) is signed with this key.
# Set SECRET_KEY in the environment for anything beyond local development.
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")

with app.app_context():
    init_db()
    seed_db()


# ------------------------------------------------------------------ #
# Helpers                                                             #
# ------------------------------------------------------------------ #

def whole_percentages(amounts):
    """Return whole-number percentages of the total that add up to 100.

    Rounds down, then gives the leftover points to the largest remainders.
    """
    total = sum(amounts)
    exact = [amount * 100 / total for amount in amounts]
    percentages = [int(value) for value in exact]
    by_remainder = sorted(
        range(len(exact)),
        key=lambda i: exact[i] - percentages[i],
        reverse=True,
    )
    for i in by_remainder[:100 - sum(percentages)]:
        percentages[i] += 1
    return percentages


def summarise_categories(transactions):
    """Return each category's total and percentage, largest first."""
    totals = {}
    for tx in transactions:
        totals[tx["category"]] = totals.get(tx["category"], 0) + tx["amount"]
    ranked = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    percentages = whole_percentages([amount for _, amount in ranked])
    return [
        {"name": name, "amount": amount, "percent": percent}
        for (name, amount), percent in zip(ranked, percentages)
    ]


def format_date(iso_date):
    """Format 'YYYY-MM-DD' as '24 Nov 2026'."""
    return date.fromisoformat(iso_date).strftime("%d %b %Y")


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if "user_id" in session:
        return redirect(url_for("landing"))

    if request.method == "GET":
        return render_template("register.html")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    confirm_password = request.form.get("confirm_password", "")

    focus = None
    if not name:
        error = "Please enter your name."
    elif "@" not in email:
        error = "Please enter a valid email address."
    elif password != confirm_password:
        error = "Passwords do not match."
        focus = "password"
    elif len(password) < 8:
        error = "Password must be at least 8 characters."
    else:
        try:
            create_user(name, email, password)
            flash("Account successfully created. Please sign in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            error = "That email is already registered."

    return render_template(
        "register.html", error=error, name=name, email=email, focus=focus
    ), 400


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        if "user_id" in session:
            return redirect(url_for("landing"))
        return render_template("login.html")

    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    user = get_user_by_email(email)
    # Same message for both cases, so it doesn't reveal which emails exist.
    if user is None or not check_password_hash(user["password_hash"], password):
        return render_template(
            "login.html", error="Invalid email or password.", email=email
        ), 400

    session.clear()
    session["user_id"] = user["id"]
    session["user_name"] = user["name"]
    return redirect(url_for("profile"))


@app.route("/logout")
def logout():
    # Clear first: flash() stores its message in the session too.
    session.clear()
    flash("You have been signed out.", "success")
    return redirect(url_for("login"))


@app.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect(url_for("login"))

    # Hardcoded for now; Step 5 replaces user and transactions with queries.
    user = {
        "name": "Demo User",
        "email": "demo@spendly.com",
        "member_since": "2026-11-01",
    }
    transactions = [
        {"date": "2026-11-24", "description": "Lunch with friends",
         "category": "Food", "amount": 380.00},
        {"date": "2026-11-19", "description": "Gift wrapping and cards",
         "category": "Other", "amount": 300.00},
        {"date": "2026-11-15", "description": "New shoes",
         "category": "Shopping", "amount": 2500.00},
        {"date": "2026-11-12", "description": "Movie and dinner",
         "category": "Entertainment", "amount": 750.00},
        {"date": "2026-11-08", "description": "Pharmacy",
         "category": "Health", "amount": 600.00},
        {"date": "2026-11-05", "description": "Electricity bill",
         "category": "Bills", "amount": 1800.00},
        {"date": "2026-11-03", "description": "Metro card recharge",
         "category": "Transport", "amount": 120.00},
        {"date": "2026-11-01", "description": "Groceries",
         "category": "Food", "amount": 450.00},
    ]
    categories = summarise_categories(transactions)
    stats = {
        "total": sum(tx["amount"] for tx in transactions),
        "count": len(transactions),
        "top_category": categories[0]["name"],
    }
    return render_template(
        "profile.html",
        user=user,
        stats=stats,
        transactions=transactions,
        categories=categories,
        format_date=format_date,
    )


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #

@app.route("/expenses/add")
def add_expense():
    return "Add expense — coming in Step 7"


@app.route("/expenses/<int:id>/edit")
def edit_expense(id):
    return "Edit expense — coming in Step 8"


@app.route("/expenses/<int:id>/delete")
def delete_expense(id):
    return "Delete expense — coming in Step 9"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
