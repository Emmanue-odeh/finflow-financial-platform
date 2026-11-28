from app.extensions import db
from app.models import Account


ALLOWED_ACCOUNT_TYPES = {
    "savings",
    "current",
    "cash",
    "business"
}


def create_account(user_id, name, account_type, description=None):
    name = name.strip()
    account_type = account_type.strip().lower()

    if not name:
        return None, "Account name is required."

    if account_type not in ALLOWED_ACCOUNT_TYPES:
        return None, "Invalid account type."

    new_account = Account(
        user_id=user_id,
        name=name,
        account_type=account_type,
        description=description
    )

    db.session.add(new_account)
    db.session.commit()

    return new_account, None


def get_user_accounts(user_id):
    return Account.query.filter_by(user_id=user_id).all()


def get_user_account(account_id, user_id):
    return Account.query.filter_by(
        id=account_id,
        user_id=user_id
    ).first()