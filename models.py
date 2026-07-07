from extensions import db
from flask_login import UserMixin
from datetime import datetime, UTC


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(100), nullable = False)
    email = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(255), nullable = False)
    role = db.Column(db.String(80), default = "user")
    __table_args__ = (db.UniqueConstraint("email", name="uq_user_email"),)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text())
    completed = db.Column(db.Boolean, default=False)
    creaed_at = db.Column(db.DateTime, default = lambda : datetime.now(UTC))