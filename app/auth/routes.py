from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from . import auth
from app.models import  db, User
from werkzeug.security import generate_password_hash


# @auth.route('/')
# def home():
#     return 'Home Route Working!'

# @auth.route('/test')
# def test():
#     return 'Test Route Working!'

@auth.route('/')
def root():
    return redirect(url_for('auth.register'))

@auth.route('/register', methods = ['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        hashed_password = generate_password_hash(password)
        user = User(username=username, email=email, password_hash=hashed_password)

        # user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        return redirect(url_for('auth.login'))
    return render_template("register.html")

@auth.route('/login', methods = ['GET','POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username = request.form['username']).first()
        if user and user.check_password(request.form['password']):
            login_user(user)
            flash('Logged in',"success")
            return redirect(url_for('blog.home'))
        else:
            flash('Invalid User',"danger")
    return render_template('login.html')

@auth.route('/logout')
def logout():
    logout_user()
    flash("Logged out", "info")
    return redirect(url_for('auth.login'))

@auth.route('/resetpassword', methods=['GET', 'POST'])
def reset_password():
    if request.method == 'POST':
        email = request.form.get('email')
        Reset_password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if not email or not Reset_password or not confirm_password:
            flash('Please fill in all fields', 'danger')
            return redirect(url_for('auth.reset_password'))

        if Reset_password != confirm_password:
            flash('Passwords do not match', 'danger')
            return redirect(url_for('auth.reset_password'))

        # # You must determine which user is resetting the password
        # # Example: Getting the current logged-in user
        # if current_user.is_authenticated:
        #     user = current_user
        #     user.set_password(Reset_password)
        #     db.session.commit()
        #     flash('Password updated successfully', 'success')
        #     return redirect(url_for('auth.login'))
        # else:
        #     flash('You must be logged in to reset your password', 'danger')
        #     return redirect(url_for('auth.login'))

        user = User.query.filter_by(email=email).first()

        if user:
            user.set_password(Reset_password)  # This will hash the password
            db.session.commit()
            flash('Password updated successfully', 'success')
            return redirect(url_for('auth.login'))
        else:
            flash('User not found', 'danger')
            return redirect(url_for('auth.reset_password'))

    return render_template("resetpassword.html")