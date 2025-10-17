import tkinter as tk
from tkinter import messagebox
from account import create_account

def launch_account_creation():
    window = tk.Tk()
    window.title("Create New Account")
    window.geometry("400x300")

    tk.Label(window, text="Full Name").pack(pady=5)
    name_entry = tk.Entry(window)
    name_entry.pack()

    tk.Label(window, text="4-digit PIN").pack(pady=5)
    pin_entry = tk.Entry(window, show="*")
    pin_entry.pack()

    def handle_create():
        name = name_entry.get()
        pin = pin_entry.get()

        if not name or not pin.isdigit() or len(pin) != 4:
            messagebox.showerror("Error", "Enter a valid name and 4-digit PIN")
            return

        account_number = create_account(name, pin)
        messagebox.showinfo("Success", f"Account created!\nYour Account Number: {account_number}")
        window.destroy()

    tk.Button(window, text="Create Account", command=handle_create).pack(pady=20)

    window.mainloop()
