from flask import Flask, render_template, request, url_for,redirect
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager




db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'

    db.init_app(app)
    login_manager.init_app(app)  # Add this line!

    from app.auth.routes import auth
    from app.blog.routes import blog

    # Register Blueprints
    app.register_blueprint(auth)
    app.register_blueprint(blog)  # if exists

    return app
    