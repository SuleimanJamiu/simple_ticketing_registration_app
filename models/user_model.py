from config.db import db
import bcrypt

class UserModel:
    @staticmethod
    def create_user(name, email, age, phone, password):
        #check if email exist
        if db.users.find_one({"email":email}):
            return "User already exist"
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        
        user = {
            "name":name,
            "email":email,
            "age":age,
            "phone":phone,
            "password":hashed_password
        }
        
        db_data = db.users.insert_one(user)
        return str(db_data.inserted_id)
    
    @staticmethod
    def find_by_email(email):
        return db.users.find_one({"email":email})