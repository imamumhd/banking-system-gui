import tkinter as tk
from tkinter import messagebox
import json
import hashlib

DATA_FILE = "users.json"

ADMIN_CREDENTIALS = {
    "username": "admin",
    "pin_hash": hashlib.sha256("0000".encode()).hexdigest()
}

def launch_admin_panel():
    window = tk.Tk()
    window.title("Admin Panel")
    window.geometry("600x400")

    tk.Label(window, text="All User Accounts", font=("Arial", 14)).pack(pady=10)

    listbox = tk.Listbox(window, width=80)
    listbox.pack(pady=10)

    try:
        with open(DATA_FILE, "r") as f:
            users = json.load(f)
    except FileNotFoundError:
        users = {}

    for acc, user in users.items():
        line = f"{user['full_name']} | Acc#: {acc} | Balance: ₦{user['balance']}"
        listbox.insert(tk.END, line)

    def reset_pin():
        acc = simple_input("Account Number to Reset PIN")
        new_pin = simple_input("New 4-digit PIN")
        if acc in users and new_pin and len(str(new_pin)) == 4:
            users[acc]["pin_hash"] = hashlib.sha256(str(new_pin).encode()).hexdigest()
            with open(DATA_FILE, "w") as f:
                json.dump(users, f, indent=4)
            messagebox.showinfo("Success", f"PIN reset for {acc}")
        else:
            messagebox.showerror("Error", "Invalid account or PIN")

    def remove_inactive():
        removed = 0
        for acc in list(users.keys()):
            if not users[acc]["transactions"]:
                del users[acc]
                removed += 1
        with open(DATA_FILE, "w") as f:
            json.dump(users, f, indent=4)
        messagebox.showinfo("Done", f"Removed {removed} inactive accounts")
        window.destroy()
        launch_admin_panel()

    def simple_input(prompt):
        top = tk.Toplevel(window)
        top.title(prompt)
        tk.Label(top, text=prompt).pack(pady=5)
        entry = tk.Entry(top)
        entry.pack(pady=5)
        result = []

        def submit():
            val = entry.get()
            result.append(val)
            top.destroy()

        tk.Button(top, text="Submit", command=submit).pack(pady=5)
        window.wait_window(top)
        return result[0] if result else None

    tk.Button(window, text="Reset User PIN", command=reset_pin).pack(pady=5)
    tk.Button(window, text="Remove Inactive Accounts", command=remove_inactive).pack(pady=5)

    window.mainloop()
