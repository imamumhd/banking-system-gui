import tkinter as tk
from tkinter import messagebox
import hashlib

from account_creation import launch_account_creation
from login import launch_login
from admin_panel import launch_admin_panel, ADMIN_CREDENTIALS

def main_menu():
    window = tk.Tk()
    window.title("Banking System")
    window.geometry("300x250")

    tk.Button(window, text="Create Account", command=lambda: [window.destroy(), launch_account_creation()]).pack(pady=10)
    tk.Button(window, text="Login", command=lambda: [window.destroy(), launch_login()]).pack(pady=10)
    tk.Button(window, text="Admin Login", command=lambda: [window.destroy(), admin_login()]).pack(pady=10)

    window.mainloop()

def admin_login():
    login = tk.Tk()
    login.title("Admin Login")
    login.geometry("300x200")

    tk.Label(login, text="Admin Username").pack(pady=5)
    user_entry = tk.Entry(login)
    user_entry.pack()

    tk.Label(login, text="Admin PIN").pack(pady=5)
    pin_entry = tk.Entry(login, show="*")
    pin_entry.pack()

    def verify():
        username = user_entry.get()
        pin = pin_entry.get()
        if username == ADMIN_CREDENTIALS["username"] and \
           hashlib.sha256(pin.encode()).hexdigest() == ADMIN_CREDENTIALS["pin_hash"]:
            login.destroy()
            launch_admin_panel()
        else:
            messagebox.showerror("Access Denied", "Invalid admin credentials")

    tk.Button(login, text="Login", command=verify).pack(pady=10)
    login.mainloop()

if __name__ == "__main__":
    main_menu()
