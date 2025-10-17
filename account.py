import json
import uuid
import hashlib
from datetime import datetime
import os

DATA_FILE = "users.json"

def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()

def create_account(full_name, pin):
    account_number = str(uuid.uuid4().int)[:10]
    user_data = {
        "full_name": full_name,
        "account_number": account_number,
        "pin_hash": hash_pin(pin),
        "balance": 0,
        "transactions": [],
        "created_at": datetime.now().isoformat()
    }

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            users = json.load(f)
    else:
        users = {}

    users[account_number] = user_data

    with open(DATA_FILE, "w") as f:
        json.dump(users, f, indent=4)

    return account_number
