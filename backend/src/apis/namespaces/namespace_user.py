from flask import request
from flask_restx import Namespace, Resource, fields
from config import constants
from models.user import User

api = Namespace(constants.FUNCTIONALITIES[constants.KEY_USER][constants.KEY_TITLE], 
                description = constants.FUNCTIONALITIES[constants.KEY_USER][constants.KEY_DESCRIPTION])

@api.route(constants.FUNCTIONALITIES[constants.KEY_USER][constants.KEY_TITLE_ENDPOINT])
class NamespaceUser(Resource):
    @api.param(constants.KEY_NAME_INPUT_USER_ID, description = constants.DESCRIPTION_INPUT_USER_ID, required = False)
    @api.response(200, "Success")
    @api.response(400, "Bad Request") #Desconozco la utilidad de esto
    @api.response(404, "Not found")
    @api.response(500, "Internal Server Error")
    def get(self):
        try:

            #si solo queremos obtener datos de un solo jugador
            user_id = request.args.get(constants.KEY_NAME_INPUT_USER_ID)
            if user_id:
                user_id = int(user_id)
            
            response = User().get_data(user_id)
            if response == "User not found":
                response_dict = {
                    constants.KEY_NAME_RESPONSE_MESSAGE: "User not found"
                }
                return response_dict, 404
            else:
                response_dict = {
                    constants.KEY_NAME_RESPONSE: response,
                    constants.KEY_NAME_RESPONSE_MESSAGE: "User not found"
                }

                return response_dict, 200
        
        except Exception as ex:
            return "Internal Server Error", 500
        
    def post(self):
        try:

            data = request.get_json()
            response = User().post_data(data)

            response_dict = {
                constants.KEY_NAME_RESPONSE: response,
                constants.KEY_NAME_RESPONSE_MESSAGE: "User created successfully"
            }

            return response_dict, 201
        
        except Exception as ex:
            return "Internal Server Error", 500
        
@api.route(constants.FUNCTIONALITIES[constants.KEY_LOGGIN_USER][constants.KEY_TITLE_ENDPOINT])
class LogginUser(Resource):
    def post(self):
        try:

            data = request.get_json()

            response = User().login(data)

            if response == "User not found":
                response_dict = {
                    constants.KEY_NAME_RESPONSE_MESSAGE: "User not found"
                }
                return response_dict, 404
            else:
                response_dict = {
                    constants.KEY_NAME_RESPONSE: response,
                    constants.KEY_NAME_RESPONSE_MESSAGE: "User logged successfully"
                }

                return response_dict, 200
        
        except Exception as ex:
            return "Internal Server Error", 500

