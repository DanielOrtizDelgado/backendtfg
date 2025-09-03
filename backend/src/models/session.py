import json
import bcrypt
from pymongo import MongoClient
from config import constants

client = MongoClient(constants.MONGO_HOST, constants.MONGO_PORT)
db = client['khomundb']
collection = db['sessions']

class Session:
    def __init__(self):
        self.result = None
        self.message = None
        self.response = None

    def get_data(self, user_id = None, team_id = None):
        query = {}
        try:
            if user_id is not None:
                query['player_id'] = user_id
            if team_id is not None:
                query['team_id'] = team_id
            
            session_data = list(collection.find(query, {'_id': 0}))

            if not session_data:
                return "Session not found"
            
            return session_data

        except Exception as e:
            raise Exception(f"Error obtaining the info from the user(s)")
        
    def post_data(self, data):
        
        try:
            """Por ahora no tenemos un post de sesiones"""
            a = 1
        except Exception as e:
            raise Exception(f"Error creating the new user: {str(e)}")