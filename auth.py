import bcrypt
import json
import os

USERS_FOLDER = "users"

if not os.path.exists(USERS_FOLDER):
    os.makedirs(USERS_FOLDER)


def register_user(username, password):
    user_file = os.path.join(USERS_FOLDER, f"{username}.json")

    if os.path.exists(user_file):
        return False, "User already exists"

    hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    data = {
        "username": username,
        "password": hashed_password.decode()
    }

    with open(user_file, "w") as file:
        json.dump(data, file)

    return True, "Registration successful"


def login_user(username, password):
    user_file = os.path.join(USERS_FOLDER, f"{username}.json")

    if not os.path.exists(user_file):
        return False

    with open(user_file, "r") as file:
        data = json.load(file)

    stored_hash = data["password"].encode()

    return bcrypt.checkpw(password.encode(), stored_hash)
