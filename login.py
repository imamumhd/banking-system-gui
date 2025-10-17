import tkinter as tk
from tkinter import messagebox
from auth import validate_login
from dashboard import launch_dashboard  # ✅ Import dashboard here

def launch_login():
    window = tk.Tk()
    window.title("Login")
    window.geometry("400x250")

    tk.Label(window, text="Account Number").pack(pady=5)
    acc_entry = tk.Entry(window)
    acc_entry.pack()

    tk.Label(window, text="4-digit PIN").pack(pady=5)
    pin_entry = tk.Entry(window, show="*")
    pin_entry.pack()

    def handle_login():
        acc = acc_entry.get()
        pin = pin_entry.get()

        if not acc or not pin:
            messagebox.showerror("Error", "Please enter both fields")
            return

        user = validate_login(acc, pin)
        if user:
            messagebox.showinfo("Success", f"Welcome {user['full_name']}!")
            window.destroy()
            launch_dashboard(user)  # ✅ Move this inside the function
        else:
            messagebox.showerror("Login Failed", "Invalid account number or PIN")

    tk.Button(window, text="Login", command=handle_login).pack(pady=20)

    window.mainloop()
