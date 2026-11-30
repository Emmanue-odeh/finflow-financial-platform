from flask import Blueprint

main = Blueprint("main", __name__)

from app.routes import dashboard
from app.routes import auth
from app.routes import accounts
from app.routes import transactions