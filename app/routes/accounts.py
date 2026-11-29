from flask import render_template, request, redirect, url_for, session, flash

from app.routes import main
from app.services.account_service import (
    create_account,
    get_user_accounts
)


@main.route("/accounts")
def accounts():
    if "user_id" not in session:
        return redirect(url_for("main.login"))

    user_accounts = get_user_accounts(session["user_id"])

    return render_template(
        "accounts.html",
        accounts=user_accounts,
        page_title="Accounts",
        active_page="accounts"
    )


@main.route("/accounts/create", methods=["POST"])
def create_account_route():
    if "user_id" not in session:
        return redirect(url_for("main.login"))

    name = request.form.get("name", "")
    account_type = request.form.get("account_type", "")
    currency = request.form.get("currency", "NGN")
    description = request.form.get("description", "")

    account, error = create_account(
        user_id=session["user_id"],
        name=name,
        account_type=account_type,
        description=description,
        currency=currency
    )

    if error:
        flash(error, "error")
    else:
        flash("Account created successfully!", "success")

    return redirect(url_for("main.accounts"))
