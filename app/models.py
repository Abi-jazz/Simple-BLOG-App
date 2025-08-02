from flask import Flask, render_template, request, url_for,redirect
from flask_sqlalchemy import SQLAlchemy
from app import db
from app import login_manager
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

# app = Flask(__name__)

# db = SQLAlchemy()
# app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///blog.db"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(200), unique =True, nullable = False)
    password_hash = db.Column(db.String(200),  nullable = False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    posts = db.relationship('Post', back_populates='author')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
class Post(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(200), unique = False)
    content = db.Column(db.Text, unique = False )
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable = False)
    author = db.relationship('User', back_populates='posts')
