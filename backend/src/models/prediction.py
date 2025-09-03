from pymongo import MongoClient
from config import constants
from predictors.perceptron import Perceptron
from predictors.randomForest import RandomForest
from predictors.XGBRegressor import XGBRegressor

"""
client = MongoClient(constants.MONGO_HOST, constants.MONGO_PORT)
db = client['khomundb']
collection = db['sessions']
"""

class Prediction:
    def __init__(self):
        self.result = None
        self.message = None
        self.response = None
        
    def post_data(self, file, fileFormat, mode, model, user_id):
        
        try:
            if model == 1:
                prediction = Perceptron().predict(file, fileFormat, mode, user_id) 
            elif model == 2:
                prediction = RandomForest().predict(file, fileFormat, mode, user_id)
            else:
                prediction = XGBRegressor().predict(file, fileFormat, mode, user_id)

            return {
                constants.KEY_NAME_RESPONSE_MESSAGE: "predicted successfully",
                "prediction": prediction
            }
        except Exception as e:
            raise Exception(f"Error creating the new user: {str(e)}")