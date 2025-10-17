import json

def get_transaction_history(account_number):
    try:
        with open("users.json", "r") as f:
            users = json.load(f)
    except FileNotFoundError:
        return []

    user = users.get(account_number)
    if not user or not user.get("transactions"):
        return []

    history = []
    for tx in user["transactions"]:
        line = f"{tx['timestamp']} - {tx['type'].capitalize()} ₦{tx['amount']}"
        if "target" in tx:
            line += f" (to/from {tx['target']})"
        history.append(line)

    return history
