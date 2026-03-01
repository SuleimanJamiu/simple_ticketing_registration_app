from flask import Flask, request, jsonify
from config.db import db
from routes.auth_routes import auth

app = Flask(__name__)

app.register_blueprint(auth)
    
    
    
if __name__ == "__main__":
    app.run(debug=True)