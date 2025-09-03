from flask import Flask, redirect
from flask_cors import CORS
import config.constants as constants
from apis.api_microservices import blueprint as api

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

app.register_blueprint(api)

CORS(app)

@app.route("/")
def starting_url():
    return redirect(f"{constants.END_POINT_API}")