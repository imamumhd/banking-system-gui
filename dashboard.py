import tkinter as tk
from tkinter import messagebox
from transactions import deposit, withdraw, transfer
from history import get_transaction_history
import json

def reload_user(account_number):
    with open("users.json", "r") as f:
        users = json.load(f)
    return users.get(account_number)

def launch_dashboard(user):
    window = tk.Tk()
    window.title(f"{user['full_name']}'s Dashboard")
    window.geometry("500x400")

    balance_var = tk.StringVar()
    balance_var.set(f"₦{user['balance']}")

    tk.Label(window, text="Current Balance:", font=("Arial", 14)).pack(pady=10)
    tk.Label(window, textvariable=balance_var, font=("Arial", 16, "bold")).pack()

    def handle_deposit():
        amount = simple_input("Deposit Amount")
        if amount:
            deposit(user['account_number'], amount)
            updated = reload_user(user['account_number'])
            user.update(updated)
            balance_var.set(f"₦{user['balance']}")
            messagebox.showinfo("Success", f"₦{amount} deposited")

    def handle_withdraw():
        amount = simple_input("Withdraw Amount")
        if amount:
            success = withdraw(user['account_number'], amount)
            if success:
                updated = reload_user(user['account_number'])
                user.update(updated)
                balance_var.set(f"₦{user['balance']}")
                messagebox.showinfo("Success", f"₦{amount} withdrawn")
            else:
                messagebox.showerror("Error", "Insufficient funds")

    def handle_transfer():
        target = simple_input("Recipient Account Number")
        amount = simple_input("Transfer Amount")
        if target and amount:
            success = transfer(user['account_number'], target, amount)
            if success:
                updated = reload_user(user['account_number'])
                user.update(updated)
                balance_var.set(f"₦{user['balance']}")
                messagebox.showinfo("Success", f"₦{amount} sent to {target}")
            else:
                messagebox.showerror("Error", "Transfer failed")

    def handle_history():
        history = get_transaction_history(user['account_number'])
        messagebox.showinfo("Transaction History", "\n".join(history) if history else "No transactions yet.")

    def simple_input(prompt):
        top = tk.Toplevel(window)
        top.title(prompt)
        tk.Label(top, text=prompt).pack(pady=5)
        entry = tk.Entry(top)
        entry.pack(pady=5)
        result = []

        def submit():
            val = entry.get()
            if val.isdigit():
                result.append(int(val))
                top.destroy()
            else:
                messagebox.showerror("Error", "Enter a valid number")

        tk.Button(top, text="Submit", command=submit).pack(pady=5)
        window.wait_window(top)
        return result[0] if result else None

    tk.Button(window, text="Deposit", command=handle_deposit).pack(pady=10)
    tk.Button(window, text="Withdraw", command=handle_withdraw).pack(pady=10)
    tk.Button(window, text="Transfer", command=handle_transfer).pack(pady=10)
    tk.Button(window, text="Transaction History", command=handle_history).pack(pady=10)

    window.mainloop()
