from datetime import date

from flask import render_template, request, redirect, url_for, session, flash

from app.routes import main
from app.services.account_service import get_user_accounts
from app.services.transaction_service import (
    create_transaction,
    get_user_transactions
)

@main.route("/transactions")
def transactions():
    if "user_id" not in session:
        return redirect(url_for("main.login"))

    user_accounts = get_user_accounts(session["user_id"])
    user_transactions = get_user_transactions(session["user_id"])

    return render_template(
        "transactions.html",
        accounts=user_accounts,
        transactions=user_transactions,
        today=date.today().isoformat(),
        page_title="Transactions",
        active_page="transactions"
    )


@main.route("/transactions/create", methods=["POST"])
def create_transaction_route():
    if "user_id" not in session:
        return redirect(url_for("main.login"))

    account_id = request.form.get("account_id", type=int)
    transaction_type = request.form.get("transaction_type", "")
    amount = request.form.get("amount", "")
    category = request.form.get("category", "")
    transaction_date = request.form.get("transaction_date", "")
    description = request.form.get("description", "")
    status = request.form.get("status", "completed")

    try:
        transaction_date = date.fromisoformat(transaction_date)
    except ValueError:
        flash("Please enter a valid transaction date.", "error")
        return redirect(url_for("main.transactions"))

    transaction, error = create_transaction(
        user_id=session["user_id"],
        account_id=account_id,
        transaction_type=transaction_type,
        amount=amount,
        category=category,
        transaction_date=transaction_date,
        description=description,
        status=status
    )

    if error:
        flash(error, "error")
    else:
        flash("Transaction recorded successfully!", "success")

    return redirect(url_for("main.transactions"))
