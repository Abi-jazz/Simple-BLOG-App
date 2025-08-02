# from flask import Flask, render_template, redirect, url_for, flash, request
# from flask_sqlalchemy import SQLAlchemy

# app = Flask(__name__)
# app.secret_key = "asdff"

# app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///blog.db"

# db = SQLAlchemy(app)

# class Blog(db.Model):
#     id = db.Column(db.Integer, primary_key = True)
#     username = db.Column(db.String(200), unique = False)
#     firstname = db.Column(db.String(200), nullable=False)
#     lastname = db.Column(db.String(200), nullable=False)
#     password = db.Column(db.String(200), nullable=False)
#     email = db.Column(db.String(200), nullable=False)

#     def __repr__(self):
#         return f'Username{self.username}'
    
# @app.route('/register', methods = ["GET","POST"])
# def signup():
#     if request.method == 'POST':
#         username = request.form.get('username')
#         firstname = request.form.get('firstname')
#         lastname = request.form.get('lastname')
#         password = request.form.get('password')
#         email = request.form.get('email')

#         if username != ''and  firstname !=''and lastname != '' and password != '' and email is not None:
#             p = Blog(username = username, firstname = firstname, lastname = lastname, password = password, email = email)
#             db.session.add(p)
#             db.session.commit()

#             return redirect(url_for('login'))
        
#         return render_template("signup.html")
    
# @app.route('/login')
# def login():
#     return "Login page coming soon!"
    

# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()
#         print("blog.db should now be created.")

#         app.run(debug=True)

from app import create_app, db
from app.models import User

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)