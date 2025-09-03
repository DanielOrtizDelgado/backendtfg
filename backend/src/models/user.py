import json
import bcrypt
from pymongo import MongoClient
from config import constants

client = MongoClient(constants.MONGO_HOST, constants.MONGO_PORT)
db = client['khomundb']
collection = db['users']

class User:
    def __init__(self):
        self.result = None
        self.message = None
        self.response = None

    def get_data(self, user_id = None):

        query = {}
        try:
            if user_id is not None:
                query['user_id'] = user_id
            
            if not query:
                user_data = list(collection.find({}, {'_id': 0, 'password': 0}))
            else:
                user_data = collection.find_one(query, {'_id': 0, 'password': 0})

            if not user_data:
                return "User not found"
            
            return user_data

        except Exception as e:
            raise Exception(f"Error obtaining the info from the user(s)")
        
    def post_data(self, data):
        
        try:
            password = data.get('pass', {})
            user_type = data.get('DTorPlayer', {})

            last_user = collection.find_one(sort=[("user_id", -1)])
            if last_user:
                newUserId = last_user['user_id'] + 1
            else:
                newUserId = 1

            newUser = {
                "user_id": newUserId,
                "user_name": data.get('user_name', {}),
                "user_email": data.get('user_mail', {})
            }

            if user_type:
                newUser['user_type'] = 0
            else:
                newUser['user_type'] = 1
                newUser['user_position'] = data.get('user_position', {})

            if password:
                salt = bcrypt.gensalt(rounds=10)
                hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
                newUser["password"] = hashed_password
            
            collection.insert_one(newUser)
            return {
                constants.KEY_NAME_RESPONSE_MESSAGE: "User created successfully",
                "user_id": str(newUser["user_id"])
            }
        except Exception as e:
            raise Exception(f"Error creating the new user: {str(e)}")
        
    def login(self, data):

        user_email = data.get('user_mail', {})
        user_pass = data.get('user_pass', {})
        
        try:
            user = collection.find_one({'user_email': user_email}, {'_id': 0})

            stored_hashed_password = user.get("password")
            if not user or not bcrypt.checkpw(user_pass.encode("utf-8"), stored_hashed_password.encode("utf-8")):
                return "User not found"
            #no se devuelve la contraseña jefe
            return user
            
        except Exception as e:
            raise Exception(f"Error logging the user: {str(e)}")