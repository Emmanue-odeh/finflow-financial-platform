from decimal import Decimal, InvalidOperation

from app.extensions import db
from app.models import Account, Transaction


ALLOWED_TRANSACTION_TYPES = {
    "income",
    "expense"
}

ALLOWED_TRANSACTION_STATUSES = {
    "completed",
    "pending"
}


def create_transaction(
    user_id,
    account_id,
    transaction_type,
    amount,
    category,
    transaction_date,
    description=None,
    status="completed"
):
    transaction_type = (transaction_type or "").strip().lower()
    category = (category or "").strip()
    status = (status or "").strip().lower()
    description = (description or "").strip() or None

    if transaction_type not in ALLOWED_TRANSACTION_TYPES:
        return None, "Invalid transaction type."

    if status not in ALLOWED_TRANSACTION_STATUSES:
        return None, "Invalid transaction status."

    if not category:
        return None, "Transaction category is required."

    if len(category) > 50:
        return None, "Category cannot exceed 50 characters."

    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, TypeError, ValueError):
        return None, "Enter a valid transaction amount."

    if not amount.is_finite() or amount <= 0:
        return None, "Transaction amount must be greater than zero."

    if amount.as_tuple().exponent < -2:
        return None, "Amount cannot have more than two decimal places."

    account = Account.query.filter_by(
        id=account_id,
        user_id=user_id
    ).first()

    if not account:
        return None, "Account not found."

    if not account.is_active:
        return None, "This account is inactive."

    new_transaction = Transaction(
        account_id=account.id,
        transaction_type=transaction_type,
        amount=amount,
        category=category,
        description=description,
        transaction_date=transaction_date,
        status=status
    )

    db.session.add(new_transaction)
    db.session.commit()

    return new_transaction, None


def get_user_transactions(user_id):
    return (
        Transaction.query
        .join(Account)
        .filter(Account.user_id == user_id)
        .order_by(
            Transaction.transaction_date.desc(),
            Transaction.created_at.desc()
        )
        .all()
    )