import json
from pymongo import MongoClient
from config import constants
import bcrypt

client = MongoClient(constants.MONGO_HOST, constants.MONGO_PORT)
db = client['khomundb']
collection = db['teams']

class Team:
    def __init__(self):
        self.result = None
        self.message = None
        self.response = None

    def get_data(self, user_id = None):
        query = {}
        try:
            if user_id is not None:
                query['dt_id'] = user_id
            
            if not query:
                team_data = list(collection.find({}, {'_id': 0, 'password': 0}))
            else:
                team_data = collection.find_one(query, {'_id': 0, 'password': 0})

            if not team_data:
                return "Team not found"
            
            return team_data

        except Exception as e:
            raise Exception(f"Error obtaining the info from the team(s)")
        
    def post_data(self, data):

        try:
            last_team = collection.find_one(sort=[("team_id", -1)])
            if last_team:
                newTeamId = last_team['team_id'] + 1
            else:
                newTeamId = 1

            password = data.get('pass', {})
            if password:
                salt = bcrypt.gensalt(rounds=10)
                hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

            newTeam = {
                "team_id": newTeamId,
                "team_name": data.get('team_name', {}),
                "dt_id": int(data.get('dt_id', {})),
                "football_type": data.get('football_type', {}),
                "password": hashed_password,
                "players": []
            }

            collection.insert_one(newTeam)
            return {
                constants.KEY_NAME_RESPONSE_MESSAGE: "Team created successfully",
                "team_id": str(newTeam["team_id"])
            }

        except Exception as e:
            raise Exception(f"Error creating the new team: {str(e)}")
        
    def put_data(self, data):
        try:
            team_name = data.get('team_name', {})
            team_pass = data.get('pass', {})
            user_id = int(data.get('user_id', {}))

            team = collection.find_one({'team_name': team_name}, {'_id': 0})

            stored_hashed_password = team.get("password")
            if not team or not bcrypt.checkpw(team_pass.encode("utf-8"), stored_hashed_password.encode("utf-8")):
                return "Team not found"
            else:
                result = collection.update_one({"team_name": team_name}, {"$push": {"players": user_id}})
                if not result.matched_count:
                    return "Adding the new player failed"
                else:
                    return "The new player was added successfully"

        except Exception as e:
            raise Exception(f"Error adding the new player to the team: {str(e)}")
