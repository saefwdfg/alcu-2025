from datetime import datetime
from enum import Enum
from sqlalchemy import Enum as SqlEnum
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from .extensions import db


class RoleEnum(Enum):
	HR = "HR"
	Manager = "Manager"
	Recruiter = "Recruiter"


class JobStatusEnum(Enum):
	Open = "open"
	Closed = "closed"
	OnHold = "on_hold"


class ApplicationStatusEnum(Enum):
	Pending = "pending"
	Reviewed = "reviewed"
	Shortlisted = "shortlisted"
	Hired = "hired"
	Rejected = "rejected"


class InterviewStatusEnum(Enum):
	Scheduled = "scheduled"
	Completed = "completed"
	Cancelled = "cancelled"


class ResultStatusEnum(Enum):
	Hired = "Hired"
	Rejected = "Rejected"
	Pending = "Pending"


class Branch(db.Model):
	__tablename__ = "branches"

	id = db.Column(db.Integer, primary_key=True)
	name = db.Column(db.String(100), nullable=False)
	location = db.Column(db.String(255))
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	jobs = db.relationship("Job", back_populates="branch")
	admins = db.relationship("Admin", back_populates="branch")


class Position(db.Model):
	__tablename__ = "positions"

	id = db.Column(db.Integer, primary_key=True)
	title = db.Column(db.String(100), nullable=False)
	department = db.Column(db.String(100))
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	jobs = db.relationship("Job", back_populates="position")


class Admin(UserMixin, db.Model):
	__tablename__ = "admins"

	id = db.Column(db.Integer, primary_key=True)
	branch_id = db.Column(db.Integer, db.ForeignKey("branches.id"), nullable=True)
	full_name = db.Column(db.String(200), nullable=False)
	email = db.Column(db.String(100), unique=True, nullable=False)
	password = db.Column(db.String(255), nullable=False)
	role = db.Column(SqlEnum(RoleEnum), default=RoleEnum.HR, nullable=False)
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	branch = db.relationship("Branch", back_populates="admins")
	jobs = db.relationship("Job", back_populates="admin")

	def set_password(self, raw_password: str) -> None:
		self.password = generate_password_hash(raw_password)

	def check_password(self, raw_password: str) -> bool:
		return check_password_hash(self.password, raw_password)

	def get_id(self):
		return f"admin:{self.id}"


class Applicant(UserMixin, db.Model):
	__tablename__ = "applicants"

	id = db.Column(db.Integer, primary_key=True)
	full_name = db.Column(db.String(200), nullable=False)
	email = db.Column(db.String(100), unique=True, nullable=False)
	password = db.Column(db.String(255), nullable=False)
	address = db.Column(db.String(255))
	phone = db.Column(db.String(20))
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	applications = db.relationship("Application", back_populates="applicant")
	resumes = db.relationship("Resume", back_populates="applicant")

	def set_password(self, raw_password: str) -> None:
		self.password = generate_password_hash(raw_password)

	def check_password(self, raw_password: str) -> bool:
		return check_password_hash(self.password, raw_password)

	def get_id(self):
		return f"applicant:{self.id}"


class Job(db.Model):
	__tablename__ = "jobs"

	id = db.Column(db.Integer, primary_key=True)
	branch_id = db.Column(db.Integer, db.ForeignKey("branches.id"), nullable=False)
	admin_id = db.Column(db.Integer, db.ForeignKey("admins.id"), nullable=True)
	position_id = db.Column(db.Integer, db.ForeignKey("positions.id"), nullable=True)
	title = db.Column(db.String(150), nullable=False)
	description = db.Column(db.Text)
	requirements = db.Column(db.Text)
	status = db.Column(SqlEnum(JobStatusEnum), default=JobStatusEnum.Open, nullable=False)
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	branch = db.relationship("Branch", back_populates="jobs")
	admin = db.relationship("Admin", back_populates="jobs")
	position = db.relationship("Position", back_populates="jobs")
	applications = db.relationship("Application", back_populates="job")


class Resume(db.Model):
	__tablename__ = "resumes"

	id = db.Column(db.Integer, primary_key=True)
	applicant_id = db.Column(db.Integer, db.ForeignKey("applicants.id"), nullable=False)
	resume_file = db.Column(db.String(255), nullable=False)
	uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)

	applicant = db.relationship("Applicant", back_populates="resumes")


class Application(db.Model):
	__tablename__ = "applications"

	id = db.Column(db.Integer, primary_key=True)
	applicant_id = db.Column(db.Integer, db.ForeignKey("applicants.id"), nullable=False)
	job_id = db.Column(db.Integer, db.ForeignKey("jobs.id"), nullable=False)
	resume_id = db.Column(db.Integer, db.ForeignKey("resumes.id"), nullable=True)
	status = db.Column(SqlEnum(ApplicationStatusEnum), default=ApplicationStatusEnum.Pending, nullable=False)
	applied_at = db.Column(db.DateTime, default=datetime.utcnow)

	applicant = db.relationship("Applicant", back_populates="applications")
	job = db.relationship("Job", back_populates="applications")
	resume = db.relationship("Resume")
	interviews = db.relationship("Interview", back_populates="application")
	results = db.relationship("Result", back_populates="application")


class Interview(db.Model):
	__tablename__ = "interviews"

	id = db.Column(db.Integer, primary_key=True)
	application_id = db.Column(db.Integer, db.ForeignKey("applications.id"), nullable=False)
	scheduled_date = db.Column(db.DateTime, nullable=False)
	location = db.Column(db.String(255))
	notes = db.Column(db.Text)
	status = db.Column(SqlEnum(InterviewStatusEnum), default=InterviewStatusEnum.Scheduled, nullable=False)
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	application = db.relationship("Application", back_populates="interviews")
	evaluations = db.relationship("Evaluation", back_populates="interview")


class Evaluation(db.Model):
	__tablename__ = "evaluations"

	id = db.Column(db.Integer, primary_key=True)
	interview_id = db.Column(db.Integer, db.ForeignKey("interviews.id"), nullable=False)
	evaluator_id = db.Column(db.Integer, db.ForeignKey("admins.id"), nullable=True)
	comments = db.Column(db.Text)
	score = db.Column(db.Numeric(5, 2))
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	interview = db.relationship("Interview", back_populates="evaluations")
	evaluator = db.relationship("Admin")


class Result(db.Model):
	__tablename__ = "results"

	id = db.Column(db.Integer, primary_key=True)
	application_id = db.Column(db.Integer, db.ForeignKey("applications.id"), nullable=False)
	status = db.Column(SqlEnum(ResultStatusEnum), default=ResultStatusEnum.Pending, nullable=False)
	remarks = db.Column(db.Text)
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	application = db.relationship("Application", back_populates="results")


class Notification(db.Model):
	__tablename__ = "notifications"

	id = db.Column(db.Integer, primary_key=True)
	recipient_applicant_id = db.Column(db.Integer, db.ForeignKey("applicants.id"), nullable=True)
	recipient_admin_id = db.Column(db.Integer, db.ForeignKey("admins.id"), nullable=True)
	message = db.Column(db.Text, nullable=False)
	is_read = db.Column(db.Boolean, default=False)
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	recipient_applicant = db.relationship("Applicant")
	recipient_admin = db.relationship("Admin")


class ActivityLog(db.Model):
	__tablename__ = "activity_logs"

	id = db.Column(db.Integer, primary_key=True)
	admin_id = db.Column(db.Integer, db.ForeignKey("admins.id"), nullable=True)
	applicant_id = db.Column(db.Integer, db.ForeignKey("applicants.id"), nullable=True)
	action = db.Column(db.String(255), nullable=False)
	reference_table = db.Column(db.String(100))
	reference_id = db.Column(db.Integer)
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	admin = db.relationship("Admin")
	applicant = db.relationship("Applicant")


class ProfileChange(db.Model):
	__tablename__ = "profile_changes"

	id = db.Column(db.Integer, primary_key=True)
	admin_id = db.Column(db.Integer, db.ForeignKey("admins.id"), nullable=True)
	applicant_id = db.Column(db.Integer, db.ForeignKey("applicants.id"), nullable=True)
	field_changed = db.Column(db.String(100), nullable=False)
	old_value = db.Column(db.Text)
	new_value = db.Column(db.Text)
	changed_at = db.Column(db.DateTime, default=datetime.utcnow)

	admin = db.relationship("Admin")
	applicant = db.relationship("Applicant")


class JobView(db.Model):
	__tablename__ = "job_views"

	id = db.Column(db.Integer, primary_key=True)
	view_id = db.Column(db.Integer)
	applicant_id = db.Column(db.Integer, db.ForeignKey("applicants.id"), nullable=True)
	job_id = db.Column(db.Integer, db.ForeignKey("jobs.id"), nullable=False)
	viewed_at = db.Column(db.DateTime, default=datetime.utcnow)

	applicant = db.relationship("Applicant")
	job = db.relationship("Job")


class AuthSession(db.Model):
	__tablename__ = "auth_sessions"

	id = db.Column(db.Integer, primary_key=True)
	admin_id = db.Column(db.Integer, db.ForeignKey("admins.id"), nullable=True)
	applicant_id = db.Column(db.Integer, db.ForeignKey("applicants.id"), nullable=True)
	token = db.Column(db.String(255), unique=True, nullable=False)
	ip_address = db.Column(db.String(100))
	user_agent = db.Column(db.String(255))
	is_active = db.Column(db.Boolean, default=True)
	created_at = db.Column(db.DateTime, default=datetime.utcnow)
	expires_at = db.Column(db.DateTime, nullable=True)

	admin = db.relationship("Admin")
	applicant = db.relationship("Applicant")


class PasswordReset(db.Model):
	__tablename__ = "password_resets"

	id = db.Column(db.Integer, primary_key=True)
	admin_id = db.Column(db.Integer, db.ForeignKey("admins.id"), nullable=True)
	applicant_id = db.Column(db.Integer, db.ForeignKey("applicants.id"), nullable=True)
	token = db.Column(db.String(255), unique=True, nullable=False)
	expires_at = db.Column(db.DateTime, nullable=False)
	created_at = db.Column(db.DateTime, default=datetime.utcnow)

	admin = db.relationship("Admin")
	applicant = db.relationship("Applicant")