from flask import request
from flask_restx import Namespace, Resource, fields
from config import constants
from models.session import Session

api = Namespace(constants.FUNCTIONALITIES[constants.KEY_SESSION][constants.KEY_TITLE], 
                description = constants.FUNCTIONALITIES[constants.KEY_SESSION][constants.KEY_DESCRIPTION])

@api.route(constants.FUNCTIONALITIES[constants.KEY_SESSION][constants.KEY_TITLE_ENDPOINT])
class NamespaceSessions(Resource):
    @api.param(constants.KEY_NAME_INPUT_USER_ID, description = constants.DESCRIPTION_INPUT_USER_ID, required = False)
    @api.param(constants.KEY_NAME_INPUT_TEAM_ID, description = constants.DESCRIPTION_INPUT_TEAM_ID, required = False)
    def get(self):
        try:
            #para obtener datos del equipo con entrenador user_id
            user_id = request.args.get(constants.KEY_NAME_INPUT_USER_ID)
            if user_id:
                user_id = int(user_id)

            team_id = request.args.get(constants.KEY_NAME_INPUT_TEAM_ID)
            if team_id:
                team_id = int(team_id)
            
            response = Session().get_data(user_id)
            if response == "Session not found":
                response_dict = {
                    constants.KEY_NAME_RESPONSE_MESSAGE: "Session not found"
                }
                return response_dict, 404
            else:
                response_dict = {
                    constants.KEY_NAME_RESPONSE: response,
                    constants.KEY_NAME_RESPONSE_MESSAGE: "Sessions found successfully"
                }

                return response_dict, 200
        
        except Exception as ex:
            return "Internal Server Error", 500
        
    def post(self):
        try:
            data = request.get_json()
            response = Session().post_data(data)

            response_dict = {
                constants.KEY_NAME_RESPONSE: response,
                constants.KEY_NAME_RESPONSE_MESSAGE: "Session created successfully"
            }

            return response_dict, 201
        
        except Exception as ex:
            return "Internal Server Error", 500