from app.extensions import db


class User(db.Model):
    __tablename__ = "users"

    
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)
    is_active = db.Column(db.Boolean, default=True, nullable=False)


    accounts = db.relationship(
        "Account",
        backref="owner",
        lazy=True,
        cascade="all, delete-orphan"
    )