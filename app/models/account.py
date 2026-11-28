from app.extensions import db


class Account(db.Model):
    __tablename__ = "accounts"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    name = db.Column(db.String(100), nullable=False)

    account_type = db.Column(db.String(30), nullable=False)

    currency = db.Column(
        db.String(3),
        default="NGN",
        nullable=False
    )

    description = db.Column(db.String(255), nullable=True)

    is_active = db.Column(
        db.Boolean,
        default=True,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=db.func.now(),
        nullable=False
    )