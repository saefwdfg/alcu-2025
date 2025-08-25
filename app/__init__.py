import os
from flask import Flask, render_template
from .config import Config
from .extensions import db, migrate, login_manager, mail


def create_app() -> Flask:
	app = Flask(__name__, static_folder="static", template_folder="templates")
	app.config.from_object(Config())

	# Initialize extensions
	db.init_app(app)
	migrate.init_app(app, db)
	login_manager.init_app(app)
	mail.init_app(app)

	# Register blueprints
	from .auth.routes import auth_bp
	from .hr.routes import hr_bp
	from .applicant.routes import applicant_bp

	app.register_blueprint(auth_bp, url_prefix="/auth")
	app.register_blueprint(hr_bp, url_prefix="/hr")
	app.register_blueprint(applicant_bp, url_prefix="/applicant")

	@app.route("/")
	def index():
		return render_template("index.html")

	return app