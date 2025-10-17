import json
import hashlib

def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()

def validate_login(account_number, pin):
    try:
        with open("users.json", "r") as f:
            users = json.load(f)
    except FileNotFoundError:
        return None

    user = users.get(account_number)
    if user and user["pin_hash"] == hash_pin(pin):
        return user
    return None
