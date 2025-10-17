Python GUI Banking System

A simple banking system built with Python and Tkinter that allows users to create accounts, log in, manage their balance, and perform transactions. Includes an admin panel for system oversight.

**Features**
1. User Functions
- Create new bank accounts with name and 4-digit PIN
- Secure login using hashed PINs
- View current balance
- Deposit, withdraw, and transfer funds
- View transaction history

2. Admin Panel
- Admin login with default credentials
- View all user accounts and balances
- Reset user PINs
- Remove inactive accounts (no transactions)

**Technologies Used**

a. Python 3
b. Tkinter (GUI)
c. JSON (for data storage)
d. SHA-256 (for PIN hashing)

**Setup Instructions**
1. Clone or download the project folder.
2. Make sure Python is installed (`python --version`).
3. Run the app:

   python main.py

**Admin Access**
- Username: `admin`
- PIN: `0000`
  
_NB:_ You can change these in `admin_panel.py`.

**Data Storage**
All user data is stored in `users.json`:
- Account number
- Full name
- Hashed PIN
- Balance
- Transaction history

**Future Enhancements**
- Search users by account number
- Export user data to CSV
- Add analytics dashboard
- Multi-language support

Author
Built by Imam Umar Muhammad 
