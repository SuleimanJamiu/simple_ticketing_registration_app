from flask import Blueprint, request, jsonify
from models.user_model import UserModel

auth = Blueprint("auth", __name__)

@auth.route("/api/register", methods=["post"])
def register():
    data = request.json
    
    name = data.get("name")
    email = data.get("email")
    age = data.get("age")
    phone = data.get("age")
    password = data.get("password")
    
    if not name or not email or not password or not age or not phone:
        return jsonify({"error": "All fields required!"}), 400
    if age < 18:
        return jsonify({"msg":"Ticket purchase denied!"})
    
    user_id = UserModel.create_user(name, email, age, phone, password)
    
    return jsonify({"message":"Registration Successful!"}), 201