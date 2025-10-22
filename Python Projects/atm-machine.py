"""
Matekwa Bank ATM System
Features:
- Persistent user data using JSON file
- Registration, Login, Logout
- Withdraw, Deposit, Check Balance, Change PIN
- Transaction History with receipts
- Self-running (Linux/macOS compatible)
"""

import json
import os
from datetime import datetime

DATA_FILE = "users.json"


# --- Data Persistence Functions ---

def load_users():
    # Load users from JSON or create default users.
    if not os.path.exists(DATA_FILE):
        users = {
            'trial': {
                'pin': 0000,
                'balance': {'KSh': 14000, 'USD': 0},
                'transactions': []
            },
            'nigel': {
                'pin': 2156,
                'balance': {'KSh': 50000000, 'USD': 5000000},
                'transactions': []
            },
            'stacy': {
                'pin': 2222,
                'balance': {'KSh': 300000, 'USD': 5000},
                'transactions': []
            }
        }
        save_users(users)
        return users

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_users(users):
    # Save all user data to JSON file.
    with open(DATA_FILE, "w") as file:
        json.dump(users, file, indent=4)


# --- Core ATM Functions ---

def register_user(users):
    # Allow new users to register an account.
    print("\n--- Account Registration ---")
    username = input("Choose a username: ").lower()

    if username in users:
        print("That username already exists. Try another.")
        return users

    try:
        pin = int(input("Create a 4-digit PIN: "))
    except ValueError:
        print("PIN must be numeric.")
        return users

    if len(str(pin)) != 4:
        print("PIN must be exactly 4 digits.")
        return users

    try:
        ksh_balance = float(input("Enter starting balance in KSh: "))
        usd_balance = float(input("Enter starting balance in USD: "))
    except ValueError:
        print("Invalid balance amount.")
        return users

    users[username] = {
        'pin': pin,
        'balance': {'KSh': ksh_balance, 'USD': usd_balance},
        'transactions': []
    }
    save_users(users)
    print(f"Account created successfully for {username.title()}.\n")
    return users


def login(users):
    # Authenticate a user.
    print("\n--- Matekwa Bank ATM Login ---")
    username = input("Enter your username: ").lower()

    if username not in users:
        print("Username not found.")
        return None

    try:
        pin = int(input("Enter your PIN: "))
    except ValueError:
        print("PIN must be numeric.")
        return None

    if users[username]['pin'] == pin:
        print(f"Login successful. Welcome, {username.title()}.\n")
        return username
    else:
        print("Incorrect PIN.")
        return None


def print_receipt(username, transaction_type, currency, amount, new_balance):
    # Print a simple receipt.
    print("\n--- RECEIPT ---")
    print(f"User: {username.title()}")
    print(f"Transaction Type: {transaction_type}")
    print(f"Currency: {currency}")
    print(f"Amount: {amount}")
    print(f"New Balance: {new_balance} {currency}")
    print(f"Date/Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("----------------------\n")


def record_transaction(users, username, transaction_type, currency, amount):
    # Record transaction details for history.
    entry = {
        "type": transaction_type,
        "currency": currency,
        "amount": amount,
        "date": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    users[username]['transactions'].append(entry)
    save_users(users)


def check_balance(users, username):
    # Display user balance.
    balance = users[username]['balance']
    print("\n--- Account Balance ---")
    for currency, amount in balance.items():
        print(f"{currency}: {amount}")
    print()


def withdraw_money(users, username):
    # Withdraw funds.
    balance = users[username]['balance']
    print("\nSelect currency to withdraw:")
    for i, currency in enumerate(balance.keys(), start=1):
        print(f"{i}. {currency}")
    
    try:
        choice = int(input("Enter choice: "))
        currency = list(balance.keys())[choice - 1]
    except (ValueError, IndexError):
        print("Invalid selection.")
        return

    try:
        amount = float(input(f"Enter withdrawal amount in {currency}: "))
    except ValueError:
        print("Invalid amount.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    if amount > balance[currency]:
        print(f"Insufficient funds. Available: {balance[currency]} {currency}")
    else:
        balance[currency] -= amount
        record_transaction(users, username, "Withdrawal", currency, -amount)
        save_users(users)
        print(f"Withdrawal successful. New balance: {balance[currency]} {currency}")
        if input("Print receipt? (yes/no): ").lower() in ['yes', 'y']:
            print_receipt(username, "Withdrawal", currency, amount, balance[currency])


def deposit_money(users, username):
    # Deposit funds.
    balance = users[username]['balance']
    print("\nSelect currency to deposit:")
    for i, currency in enumerate(balance.keys(), start=1):
        print(f"{i}. {currency}")

    try:
        choice = int(input("Enter choice: "))
        currency = list(balance.keys())[choice - 1]
    except (ValueError, IndexError):
        print("Invalid selection.")
        return

    try:
        amount = float(input(f"Enter deposit amount in {currency}: "))
    except ValueError:
        print("Invalid amount.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    balance[currency] += amount
    record_transaction(users, username, "Deposit", currency, amount)
    save_users(users)
    print(f"Deposit successful. New balance: {balance[currency]} {currency}")
    if input("Print receipt? (yes/no): ").lower() in ['yes', 'y']:
        print_receipt(username, "Deposit", currency, amount, balance[currency])


def change_pin(users, username):
    # Change user PIN.
    try:
        old_pin = int(input("Enter your current PIN: "))
    except ValueError:
        print("Invalid PIN.")
        return

    if old_pin != users[username]['pin']:
        print("Incorrect current PIN.")
        return

    try:
        new_pin = int(input("Enter new 4-digit PIN: "))
        confirm = int(input("Confirm new PIN: "))
    except ValueError:
        print("PIN must be numeric.")
        return

    if new_pin != confirm:
        print("PINs do not match.")
        return

    if len(str(new_pin)) != 4:
        print("PIN must be 4 digits.")
        return

    users[username]['pin'] = new_pin
    save_users(users)
    print("PIN changed successfully.\n")


def transaction_history(users, username):
    # Display user's transaction history.
    transactions = users[username]['transactions']
    if not transactions:
        print("\nNo transaction history found.\n")
        return

    print("\n--- Transaction History ---")
    for t in transactions:
        print(f"{t['date']} | {t['type']} | {t['currency']} {t['amount']}")
    print("----------------------------\n")


# --- Main ATM Flow ---

def main():
    users = load_users()

    while True:
        print("\n--- Matekwa Bank ATM ---")
        print("1. Login")
        print("2. Register New Account")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")

        if choice == '1':
            user = login(users)
            if user:
                while True:
                    print("\n--- Main Menu ---")
                    print("1. Check Balance")
                    print("2. Withdraw Money")
                    print("3. Deposit Money")
                    print("4. Change PIN")
                    print("5. View Transaction History")
                    print("6. Logout")
                    option = input("Enter choice (1-6): ")

                    if option == '1':
                        check_balance(users, user)
                    elif option == '2':
                        withdraw_money(users, user)
                    elif option == '3':
                        deposit_money(users, user)
                    elif option == '4':
                        change_pin(users, user)
                    elif option == '5':
                        transaction_history(users, user)
                    elif option == '6':
                        print(f"Logging out {user.title()}...")
                        break
                    else:
                        print("Invalid choice. Try again.")

        elif choice == '2':
            users = register_user(users)

        elif choice == '3':
            print("Thank you for using Matekwa Bank ATM. Goodbye.")
            break

        else:
            print("Invalid selection. Try again.")


# --- Self-running script ---
if __name__ == "__main__":
    main()
