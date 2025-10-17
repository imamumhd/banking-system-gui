import json
from datetime import datetime

DATA_FILE = "users.json"

def load_users():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_users(users):
    with open(DATA_FILE, "w") as f:
        json.dump(users, f, indent=4)

def record_transaction(user, type, amount, target=None):
    entry = {
        "type": type,
        "amount": amount,
        "timestamp": datetime.now().isoformat()
    }
    if target:
        entry["target"] = target
    user["transactions"].append(entry)

def deposit(account_number, amount):
    users = load_users()
    user = users.get(account_number)
    if user:
        user["balance"] += amount
        record_transaction(user, "deposit", amount)
        save_users(users)

def withdraw(account_number, amount):
    users = load_users()
    user = users.get(account_number)
    if user and user["balance"] >= amount:
        user["balance"] -= amount
        record_transaction(user, "withdraw", amount)
        save_users(users)
        return True
    return False

def transfer(from_acc, to_acc, amount):
    users = load_users()
    sender = users.get(from_acc)
    receiver = users.get(to_acc)

    if sender and receiver and sender["balance"] >= amount:
        sender["balance"] -= amount
        receiver["balance"] += amount
        record_transaction(sender, "transfer", amount, target=to_acc)
        record_transaction(receiver, "received", amount, target=from_acc)
        save_users(users)
        return True
    return False
