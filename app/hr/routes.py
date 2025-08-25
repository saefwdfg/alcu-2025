from flask import render_template
from . import hr_bp


@hr_bp.get("/")
def dashboard():
	return render_template("hr/dashboard.html")