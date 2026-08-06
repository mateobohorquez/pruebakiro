from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from models.catalog import Category, Product, CartItem  # noqa: E402,F401
