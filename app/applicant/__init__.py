from flask import Blueprint

applicant_bp = Blueprint("applicant", __name__, template_folder="../templates")

from . import routes  # noqa