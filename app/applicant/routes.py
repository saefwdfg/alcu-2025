from flask import render_template
from . import applicant_bp


@applicant_bp.get("/")
def dashboard():
	return render_template("applicant/dashboard.html")