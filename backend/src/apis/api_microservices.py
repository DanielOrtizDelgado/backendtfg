from flask import Blueprint
from flask_restx import Api
import config.constants as constants

from apis.namespaces.namespace_user import api as user
from apis.namespaces.namespace_team import api as team
from apis.namespaces.namespace_session import api as session
from apis.namespaces.namespace_predictions import api as predictions

blueprint = Blueprint (name = constants.NAME_API, import_name = __name__, url_prefix=constants.END_POINT_API)
api = Api(blueprint, title=constants.TITLE_API, version = constants.VERSION, description = constants.DESCRIPTION_API)

api.add_namespace(user)
api.add_namespace(team)
api.add_namespace(session)
api.add_namespace(predictions)
