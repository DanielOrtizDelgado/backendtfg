from flask import request
from flask_restx import Namespace, Resource, fields
from config import constants
from models.team import Team

api = Namespace(constants.FUNCTIONALITIES[constants.KEY_TEAM][constants.KEY_TITLE], 
                description = constants.FUNCTIONALITIES[constants.KEY_TEAM][constants.KEY_DESCRIPTION])

@api.route(constants.FUNCTIONALITIES[constants.KEY_TEAM][constants.KEY_TITLE_ENDPOINT])
class NamespaceTeam(Resource):
    @api.param(constants.KEY_NAME_INPUT_USER_ID, description = constants.DESCRIPTION_INPUT_USER_ID, required = False)
    def get(self):
        try:
            #para obtener datos del equipo con entrenador user_id
            user_id = request.args.get(constants.KEY_NAME_INPUT_USER_ID)
            if user_id:
                user_id = int(user_id)
            
            response = Team().get_data(user_id)
            if response == "Team not found":
                response_dict = {
                    constants.KEY_NAME_RESPONSE_MESSAGE: "Team not found"
                }
                return response_dict, 404
            else:
                response_dict = {
                    constants.KEY_NAME_RESPONSE: response,
                    constants.KEY_NAME_RESPONSE_MESSAGE: "Team was found successfully"
                }

                return response_dict, 200
        
        except Exception as ex:
            return "Internal Server Error", 500
        
    def post(self):
        try:
            data = request.get_json()
            response = Team().post_data(data)

            response_dict = {
                constants.KEY_NAME_RESPONSE: response,
                constants.KEY_NAME_RESPONSE_MESSAGE: "Team created successfully"
            }

            return response_dict, 201
        
        except Exception as ex:
            return "Internal Server Error", 500
        
    def put(self):
        try:
            data = request.get_json()
            response = Team().put_data(data)
            if response == "Team not found":
                response_dict = {
                    constants.KEY_NAME_RESPONSE_MESSAGE: "Team not found"
                }
                status = 404
            elif response == "Adding the new player failed":
                response_dict = {
                    constants.KEY_NAME_RESPONSE_MESSAGE: "Adding the new player failed"
                }
                status = 400
            else:
                response_dict = {
                    constants.KEY_NAME_RESPONSE_MESSAGE: "New player joined the team successfully"
                }
                status = 200

            return response_dict, status
        
        except Exception as ex:
            return "Internal Server Error", 500
