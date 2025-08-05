from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __bind_key__ = 'user'  # Specify the bind key for the user database
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150),  nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    
class Todo(db.Model):
    __bind_key__ = 'todo'  # Specify the bind key for the todo database
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=True)
    date= db.Column(db.DateTime(), default=datetime.utcnow)
    completed = db.Column(db.Boolean, default=False)

