import os
from dotenv import load_dotenv


load_dotenv()


class Config:
	SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-me")

	# MySQL connection: mysql+pymysql://USER:PASSWORD@HOST/DB
	DB_USER = os.getenv("DB_USER", "root")
	DB_PASSWORD = os.getenv("DB_PASSWORD", "")
	DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
	DB_NAME = os.getenv("DB_NAME", "recruitment_system")

	SQLALCHEMY_DATABASE_URI = (
		f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"
	)
	SQLALCHEMY_TRACK_MODIFICATIONS = False

	# File uploads
	UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", os.path.join(os.getcwd(), "app", "static", "uploads", "resumes"))
	MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB
	ALLOWED_RESUME_EXTENSIONS = {"pdf", "doc", "docx"}

	# Flask-Mail
	MAIL_SERVER = os.getenv("MAIL_SERVER", "smtp.gmail.com")
	MAIL_PORT = int(os.getenv("MAIL_PORT", 587))
	MAIL_USE_TLS = os.getenv("MAIL_USE_TLS", "true").lower() == "true"
	MAIL_USERNAME = os.getenv("MAIL_USERNAME")
	MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")
	MAIL_DEFAULT_SENDER = os.getenv("MAIL_DEFAULT_SENDER", MAIL_USERNAME)

	# UI toggles
	APP_NAME = os.getenv("APP_NAME", "J&T Express Recruitment - Misamis Occidental")