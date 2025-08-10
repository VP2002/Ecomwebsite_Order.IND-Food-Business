from flask import Blueprint, render_template, request, redirect, flash, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required
from app import db
from app.models import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    email = request.form['email']
    password = request.form['password']
    user = User.query.filter_by(email=email).first()
    
    if user and check_password_hash(user.password, password):
        login_user(user)
        return redirect(url_for('main.home'))
    flash('Invalid email or password.')
    return redirect('/')

@auth_bp.route('/register', methods=['POST'])
def register():
    email = request.form['email']
    password = request.form['password']
    confirm = request.form['confirm_password']

    if password != confirm:
        flash("Passwords do not match.")
        return redirect('/')
    
    if User.query.filter_by(email=email).first():
        flash("User already exists.")
        return redirect('/')

    hashed_pw = generate_password_hash(password)
    new_user = User(email=email, password=hashed_pw)
    db.session.add(new_user)
    db.session.commit()
    flash("Registration successful. Please log in.")
    return redirect('/')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/')
