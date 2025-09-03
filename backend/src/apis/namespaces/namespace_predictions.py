from flask import request
from flask_restx import Namespace, Resource, fields
from config import constants
from models.prediction import Prediction

api = Namespace(constants.FUNCTIONALITIES[constants.KEY_PREDICTION][constants.KEY_TITLE], 
                description = constants.FUNCTIONALITIES[constants.KEY_PREDICTION][constants.KEY_DESCRIPTION])

@api.route(constants.FUNCTIONALITIES[constants.KEY_PREDICTION][constants.KEY_TITLE_ENDPOINT])
class NamespacePredictions(Resource):
    def post(self):
        try:

            file = request.files['file']
            if file.filename.endswith('.csv'):
                fileFormat = '.csv'
            elif file.filename.endswith('.xlsx'):
                fileFormat = '.xlsx'
            else:
                return {'error': 'Formato no válido'}, 400
            
            mode = request.form.get('mode') == 'true' #true = player false = true
            model = request.form.get('model')  #tipo de predictor 1 perc 2 randfor 3 xbo
            if model:
                model = int(model)

            user_id = request.form.get('user_id')
            if user_id:
                user_id = int(user_id)

            response = Prediction().post_data(file, fileFormat, mode, model, user_id)

            response_dict = {
                constants.KEY_NAME_RESPONSE: response,
                constants.KEY_NAME_RESPONSE_MESSAGE: "predicted successfully"
            }

            return response_dict, 200
        
        except Exception as ex:
            return "Internal Server Error", 500