from flask import Blueprint

auth = Blueprint('auth', __name__)

from . import routes  # important: this registers the routes to the blueprint