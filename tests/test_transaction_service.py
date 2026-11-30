from datetime import date
from decimal import Decimal

from app import create_app
from app.extensions import db
from app.models import User, Account
from app.services.transaction_service import create_transaction


def setup_test_database():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite://"
    })

    with app.app_context():
        db.create_all()

    return app


def create_test_account():
    user = User(
        full_name="Emmy Test",
        email="emmy.transaction@example.com",
        password_hash="test_password_hash"
    )

    db.session.add(user)
    db.session.commit()

    account = Account(
        user_id=user.id,
        name="Personal Savings",
        account_type="savings",
        currency="NGN"
    )

    db.session.add(account)
    db.session.commit()

    return user, account


def test_create_income_transaction():
    app = setup_test_database()

    with app.app_context():
        user, account = create_test_account()

        transaction, error = create_transaction(
            user_id=user.id,
            account_id=account.id,
            transaction_type="income",
            amount="50000.00",
            category="Salary",
            transaction_date=date.today()
        )

        assert transaction is not None
        assert error is None
        assert transaction.transaction_type == "income"
        assert transaction.amount == Decimal("50000.00")


def test_create_expense_transaction():
    app = setup_test_database()

    with app.app_context():
        user, account = create_test_account()

        transaction, error = create_transaction(
            user_id=user.id,
            account_id=account.id,
            transaction_type="expense",
            amount="15000.00",
            category="Food",
            transaction_date=date.today()
        )

        assert transaction is not None
        assert error is None
        assert transaction.transaction_type == "expense"


def test_reject_zero_amount():
    app = setup_test_database()

    with app.app_context():
        user, account = create_test_account()

        transaction, error = create_transaction(
            user_id=user.id,
            account_id=account.id,
            transaction_type="income",
            amount="0",
            category="Salary",
            transaction_date=date.today()
        )

        assert transaction is None
        assert error == "Transaction amount must be greater than zero."


def test_reject_negative_amount():
    app = setup_test_database()

    with app.app_context():
        user, account = create_test_account()

        transaction, error = create_transaction(
            user_id=user.id,
            account_id=account.id,
            transaction_type="expense",
            amount="-500",
            category="Food",
            transaction_date=date.today()
        )

        assert transaction is None
        assert error == "Transaction amount must be greater than zero."


def test_reject_invalid_transaction_type():
    app = setup_test_database()

    with app.app_context():
        user, account = create_test_account()

        transaction, error = create_transaction(
            user_id=user.id,
            account_id=account.id,
            transaction_type="transfer",
            amount="5000",
            category="Other",
            transaction_date=date.today()
        )

        assert transaction is None
        assert error == "Invalid transaction type."


def test_prevent_access_to_another_users_account():
    app = setup_test_database()

    with app.app_context():
        user, account = create_test_account()

        transaction, error = create_transaction(
            user_id=user.id + 1,
            account_id=account.id,
            transaction_type="income",
            amount="5000",
            category="Salary",
            transaction_date=date.today()
        )

        assert transaction is None
        assert error == "Account not found."
