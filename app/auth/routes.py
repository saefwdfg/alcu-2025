from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user
from ..extensions import db, login_manager
from ..models import Applicant, Admin
from . import auth_bp


@login_manager.user_loader
def load_user(composite_id: str):
	if not composite_id:
		return None
	kind, _, raw_id = composite_id.partition(":")
	if kind == "admin":
		return Admin.query.get(int(raw_id))
	if kind == "applicant":
		return Applicant.query.get(int(raw_id))
	return None


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
	if request.method == "POST":
		email = request.form.get("email", "").strip().lower()
		password = request.form.get("password", "")
		user_type = request.form.get("user_type", "applicant")
		user = None
		if user_type == "admin":
			user = Admin.query.filter_by(email=email).first()
		else:
			user = Applicant.query.filter_by(email=email).first()
		if user and user.check_password(password):
			login_user(user)
			flash("Welcome back!", "success")
			return redirect(url_for("hr.dashboard" if user_type == "admin" else "applicant.dashboard"))
		flash("Invalid credentials", "error")
	return render_template("auth/login.html")


@auth_bp.route("/logout")
def logout():
	logout_user()
	flash("Signed out", "success")
	return redirect(url_for("auth.login"))


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
	if request.method == "POST":
		full_name = request.form.get("full_name")
		email = request.form.get("email", "").strip().lower()
		password = request.form.get("password")
		if Applicant.query.filter_by(email=email).first():
			flash("Email already registered", "error")
			return render_template("auth/register.html")
		applicant = Applicant(full_name=full_name, email=email)
		applicant.set_password(password)
		db.session.add(applicant)
		db.session.commit()
		flash("Account created. Please sign in.", "success")
		return redirect(url_for("auth.login"))
	return render_template("auth/register.html")