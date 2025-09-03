import os

PROJECT_NAME = 'khomun-api'
VERSION = 'v0.1'
BASE_PATH_EXECUTE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_PATH = os.path.dirname(BASE_PATH_EXECUTE)

API_PORT = os.environ.get('API_PORT', 5020)
API_DEBUG = False

END_POINT_API = f'/{PROJECT_NAME}/'

NAME_API = 'apiKhomun'
TITLE_API = 'DataKhomun.API'
DESCRIPTION_API = 'This is a basic API endpoint to access data from Khomun project'

KEY_TITLE = 'title'
KEY_TITLE_ENDPOINT = 'end_point'
KEY_DESCRIPTION = 'description'

#--------------------USER-----------------------------

KEY_USER = 'user'
KEY_LOGGIN_USER = 'logging_user'

TITLE_USER = 'user'
ENDPOINT_USER = '/user'
DESCRIPTION_USER = 'Api to manage users data'

TITLE_LOGGIN_USER = 'loggin_user'
ENDPOINT_LOGGIN_USER = '/logginUser'
DESCRIPTION_LOGGIN_USER = 'Api to log an user'

KEY_NAME_INPUT_USER_ID = 'user_id'
DESCRIPTION_INPUT_USER_ID = 'Input designed to recive an id as identifier of the user'

#--------------------TEAM-----------------------------

KEY_TEAM = 'team'

TITLE_TEAM = 'team'
ENDPOINT_TEAM = '/team'
DESCRIPTION_TEAM = 'Api to manage teams data'

KEY_NAME_INPUT_TEAM_ID = 'team_id'
DESCRIPTION_INPUT_TEAM_ID = 'Input designed to recive an id as identifier of the team'

#--------------------SESSION-----------------------------

KEY_SESSION = 'sessions'

TITLE_SESSION = 'sessions'
ENDPOINT_SESSION = '/sessions'
DESCRIPTION_SESSION = 'Api to manage sessions data'

#--------------------PREDICTIONS-----------------------------

KEY_PREDICTION = 'predictions'

TITLE_PREDICTION = 'predictions'
ENDPOINT_PREDICTION = '/predictions'
DESCRIPTION_PREDICTION = 'Api to manage predictions'


KEY_NAME_RESPONSE_MESSAGE = 'message'
KEY_NAME_RESPONSE_RESULT = 'result'
KEY_NAME_RESPONSE = 'response'


MONGO_HOST = 'localhost'
MONGO_PORT = 27017


FUNCTIONALITIES = {
    KEY_USER: {KEY_TITLE: TITLE_USER, KEY_TITLE_ENDPOINT: ENDPOINT_USER, KEY_DESCRIPTION: DESCRIPTION_USER},
    KEY_LOGGIN_USER: {KEY_TITLE: TITLE_LOGGIN_USER, KEY_TITLE_ENDPOINT: ENDPOINT_LOGGIN_USER, KEY_DESCRIPTION: DESCRIPTION_LOGGIN_USER},
    KEY_TEAM: {KEY_TITLE: TITLE_TEAM, KEY_TITLE_ENDPOINT: ENDPOINT_TEAM, KEY_DESCRIPTION: DESCRIPTION_TEAM}, 
    KEY_SESSION: {KEY_TITLE: TITLE_SESSION, KEY_TITLE_ENDPOINT: ENDPOINT_SESSION, KEY_DESCRIPTION: DESCRIPTION_SESSION},
    KEY_PREDICTION: {KEY_TITLE: TITLE_PREDICTION, KEY_TITLE_ENDPOINT: ENDPOINT_PREDICTION, KEY_DESCRIPTION: DESCRIPTION_PREDICTION},
}
