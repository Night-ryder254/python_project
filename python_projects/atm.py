"""
ATM Machine
Author: Nigel Matekwa
"""

# Store user data
users = {
    'trial': {'pin': 0000, 'balance': {'KSh': 14000, 'USD': 0}},
    'nigel': {'pin': 2156, 'balance': {'KSh': 5000000, 'USD': 500000}},
    'stacy': {'pin': 2222, 'balance': {'KSh': 30400, 'USD': 500}}
}


def login():
    """Authenticate a user before accessing ATM features."""
    print("\nWelcome to Matekwa Bank ATM")
    username = input("Enter your username: ").lower()

    if username not in users:
        print("Username not found. Please try again.")
        return None

    try:
        pin = int(input("Enter your PIN: "))
    except ValueError:
        print("Invalid PIN format. Use digits only.")
        return None

    if users[username]['pin'] == pin:
        print(f"Login successful! Welcome, {username.title()}.\n")
        return username
    else:
        print("Incorrect PIN.")
        return None


def check_balance(username):
    """Display the current balance of the user."""
    balance = users[username]['balance']
    print("\nYour current balance is:")
    for currency, amount in balance.items():
        print(f"   {currency}: {amount}")
    print()


def withdraw_money(username):
    """Allow the user to withdraw funds."""
    balance = users[username]['balance']
    print("\nSelect currency to withdraw from:")
    for i, currency in enumerate(balance.keys(), start=1):
        print(f"{i}. {currency}")
    
    try:
        choice = int(input("Enter choice number: "))
        currency = list(balance.keys())[choice - 1]
    except (ValueError, IndexError):
        print("Invalid choice. Try again.")
        return
    
    try:
        amount = float(input(f"Enter amount to withdraw in {currency}: "))
    except ValueError:
        print("Invalid amount. Try again.")
        return

    if amount <= 0:
        print("Enter an amount greater than zero.")
        return

    if amount > balance[currency]:
        print(f"Insufficient funds. Your balance is {balance[currency]} {currency}.")
    else:
        balance[currency] -= amount
        print(f"Withdrawal successful. New balance: {balance[currency]} {currency}")

        receipt_choice = input("Would you like a receipt? (yes/no): ").lower()
        if receipt_choice in ['yes', 'y']:
            print("\n--- RECEIPT ---")
            print(f"User: {username.title()}")
            print(f"Transaction Type: Withdrawal")
            print(f"Currency: {currency}")
            print(f"Amount: {amount}")
            print(f"Remaining Balance: {balance[currency]} {currency}")
            print("Thank you for banking with Matekwa Bank.")
            print("----------------------\n")
        else:
            print("Transaction complete without receipt.\n")


def deposit_money(username):
    """Allow the user to deposit money into their account."""
    balance = users[username]['balance']
    print("\nSelect currency to deposit to:")
    for i, currency in enumerate(balance.keys(), start=1):
        print(f"{i}. {currency}")

    try:
        choice = int(input("Enter choice number: "))
        currency = list(balance.keys())[choice - 1]
    except (ValueError, IndexError):
        print("Invalid choice. Try again.")
        return

    try:
        amount = float(input(f"Enter amount to deposit in {currency}: "))
    except ValueError:
        print("Invalid amount. Try again.")
        return

    if amount <= 0:
        print("Enter an amount greater than zero.")
        return

    balance[currency] += amount
    print(f"Deposit successful. New balance: {balance[currency]} {currency}")

    receipt_choice = input("Would you like a receipt? (yes/no): ").lower()
    if receipt_choice in ['yes', 'y']:
        print("\n--- RECEIPT ---")
        print(f"User: {username.title()}")
        print(f"Transaction Type: Deposit")
        print(f"Currency: {currency}")
        print(f"Amount: {amount}")
        print(f"New Balance: {balance[currency]} {currency}")
        print("Thank you for banking with Matekwa Bank.")
        print("----------------------\n")
    else:
        print("Transaction complete without receipt.\n")


def change_pin(username):
    """Allow user to change their PIN."""
    try:
        old_pin = int(input("Enter your current PIN: "))
    except ValueError:
        print("Invalid PIN format.")
        return

    if old_pin != users[username]['pin']:
        print("Incorrect current PIN.")
        return

    try:
        new_pin = int(input("Enter your new 4-digit PIN: "))
        confirm_pin = int(input("Confirm new PIN: "))
    except ValueError:
        print("PIN must be numeric.")
        return

    if new_pin != confirm_pin:
        print("PINs do not match.")
    elif len(str(new_pin)) != 4:
        print("PIN must be exactly 4 digits.")
    else:
        users[username]['pin'] = new_pin
        print("PIN changed successfully. Please remember your new PIN.\n")


def main():
    """Main function that controls the ATM workflow."""
    user = None
    while user is None:
        user = login()

    while True:
        print("Select an operation:")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Deposit Money")
        print("4. Change PIN")
        print("5. Quit")
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            check_balance(user)
        elif choice == '2':
            withdraw_money(user)
        elif choice == '3':
            deposit_money(user)
        elif choice == '4':
            change_pin(user)
        elif choice == '5':
            print(f"Goodbye, {user.title()}. Please take your card.")
            break
        else:
            print("Invalid selection, try again.")

        again = input("Would you like to perform another transaction? (yes/no): ").lower()
        if again not in ['yes', 'y']:
            print(f"Thank you for using Matekwa Bank ATM, {user.title()}. Have a great day!")
            break


# Make the program self-running
if __name__ == "__main__":
    main()
