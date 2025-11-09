user_database = {
    "0559470567": {"pin": "1256", "balance": 150.80},
    "0565767967": {"pin": "5675", "balance": 20.00},
    "0244771011": {"pin": "1818", "balance": 3000.00}
}

current_user_phone = None
def validate_phone(phone_number):
    return len(phone_number) == 10 and phone_number.isdigit()


def calculate_fee(amount, transaction_type):
    amount = float(amount)
    if transaction_type == "P2P_TRANSFER":
        fee_rate = 0.0075
        fee_cap = 15.00
        fee = min(amount * fee_rate, fee_cap)
    elif transaction_type == "WITHDRAWAL":
        fee_rate = 0.01
        fee_cap = 20.00
        fee = min(amount * fee_rate, fee_cap)
    else:
        fee = 0.0
    return fee

def create_account(phone):
    while True:
        new_pin = input("Enter your 4-digit PIN: ").strip()
        if len(new_pin) != 4 or not new_pin.isdigit():
            print("PIN must be 4 digits.")
            continue
        confirm_pin = input("Confirm PIN: ").strip()
        if new_pin == confirm_pin:
            # Ask for initial deposit
            initial_deposit = input("Enter amount to deposit as your starting balance: ").strip()
            if not initial_deposit.replace('.', '', 1).isdigit():
                print("Invalid amount. Setting initial balance to 0.00")
                balance = 0.00
            else:
                balance = float(initial_deposit)
                if balance < 0:
                    print("Deposit cannot be negative. Setting to 0.00")
                    balance = 0.00

            user_database[phone] = {"pin": new_pin, "balance": balance}
            print(f"balance of GHS {balance:.2f}!")
            return True
        else:
            print("PINs do not match.")
            return False


def authenticate_user():
    """Login or create a new user account."""
    global current_user_phone
    while True:
        phone = input("Enter your phone number: ").strip()
        if not validate_phone(phone):
            print("Invalid phone number. Must be 10 digits.")
            continue

        if phone in user_database:
            pin = input("Enter your 4-digit PIN: ").strip()
            if user_database[phone]["pin"] == pin:
                current_user_phone = phone
                print(f"\nWelcome back, {phone}!")
                main_menu()
                break
            else:
                print("Incorrect PIN. Try again.")
        else:
            choice = input(f"Number {phone} not found. Create new account? (Y/N): ").strip().upper()
            if choice == "Y":
                if create_account(phone):
                    current_user_phone = phone
                    main_menu()
                    break
            elif choice == "N":
                print("Returning to main prompt.")
            else:
                print("Invalid input. Please type Y or N.")



# Feature 1: Transfer Money
def transfer_money():
    global current_user_phone
    print("\n--- TRANSFER MONEY ---")
    recipient = input("Enter recipient phone number: ").strip()

    if not validate_phone(recipient):
        print("Invalid phone number. Must be 10 digits.")
        return

    amount = input("Enter amount: ").strip()
    if not amount.replace('.', '', 1).isdigit():
        print("Invalid amount. Please enter a number.")
        return
    amount = float(amount)

    reference = input("Enter reference: ").strip()
    fee = calculate_fee(amount, "P2P_TRANSFER")
    total = amount + fee

    print(f"\nTransfer GHS {amount:.2f} to {recipient} for '{reference}'.")
    print(f"Fee: GHS {fee:.2f} | Total: GHS {total:.2f}")
    pin = input("Enter PIN to confirm: ").strip()

    if pin != user_database[current_user_phone]["pin"]:
        print("Incorrect PIN.")
        return

    if total > user_database[current_user_phone]["balance"]:
        print("Insufficient funds.")
        return

    user_database[current_user_phone]["balance"] -= total

    print("Transfer successful! Recipient will receive funds shortly.")


# ---------------------------
# Feature 2: Buy Airtime (Self)
def buy_airtime():
    print("\n--- BUY AIRTIME (SELF) ---")
    amount = input("Enter amount of airtime to buy: ").strip()
    if not amount.replace('.', '', 1).isdigit():
        print("Invalid amount.")
        return
    amount = float(amount)
    pin = input("Enter PIN to confirm: ").strip()

    if pin != user_database[current_user_phone]["pin"]:
        print(" Incorrect PIN.")
        return

    if amount > user_database[current_user_phone]["balance"]:
        print(" Insufficient funds.")
        return

    user_database[current_user_phone]["balance"] -= amount
    print(f"You bought GHS {amount:.2f} airtime for yourself.")


def withdraw_deposit():
    print("\n--- WITHDRAW & DEPOSIT ---")
    print("1. Withdraw Money")
    print("2. Deposit Money")
    choice = input("Enter choice: ").strip()

    if choice == "1":
        amount = input("Enter amount to withdraw: ").strip()
        if not amount.replace('.', '', 1).isdigit():
            print("Invalid amount.")
            return
        amount = float(amount)
        fee = calculate_fee(amount,"WITHDRAWAL")
        total = amount + fee
        pin = input("Enter PIN to confirm: ").strip()

        if pin != user_database[current_user_phone]["pin"]:
            print("Incorrect PIN.")
            return

        if total > user_database[current_user_phone]["balance"]:
            print("Insufficient funds.")
            return

        user_database[current_user_phone]["balance"] -= total
        print(f"Withdrawal of GHS {amount:.2f} successful! Fee: GHS {fee:.2f}")

    elif choice == "2":
        amount = input("Enter amount to deposit: ").strip()
        if not amount.replace('.','',1).isdigit():
            print("Invalid amount.")
            return
        amount = float(amount)
        user_database[current_user_phone]["balance"] += amount
        print(f"Deposit successful! New balance: GHS {user_database[current_user_phone]['balance']:.2f}")

    else:
        print("Invalid choice.")


# Feature 4: Check Balance

def check_balance():
    print("\n--- CHECK BALANCE ---")
    pin = input("Enter your 4-digit PIN: ").strip()
    if pin == user_database[current_user_phone]["pin"]:
        balance = user_database[current_user_phone]["balance"]
        print(f"Your available balance is: GHS {balance:.2f}")
    else:
        print("Incorrect PIN.")


# Feature 5: Change PIN

def change_pin():
    print("\n--- CHANGE PIN ---")
    old_pin = input("Enter old PIN: ").strip()
    if old_pin != user_database[current_user_phone]["pin"]:
        print("Incorrect old PIN.")
        return

    new_pin = input("Enter new 4-digit PIN: ").strip()
    confirm = input("Confirm new PIN: ").strip()

    if new_pin == confirm and len(new_pin) == 4 and new_pin.isdigit():
        user_database[current_user_phone]["pin"] = new_pin
        print(" PIN changed successfully!")
    else:
        print("PIN change failed.")

# Main Menu
def main_menu():
    while True:
        print("\n---- Welcome to NOLAP Pay! ----")
        print("1. Transfer Money")
        print("2. Buy Airtime (Self)")
        print("3. Withdraw & Deposit")
        print("4. Check Balance")
        print("5. Change PIN")
        print("0. Exit")

        option = input("Enter option: ").strip()
        if option == "1":
            transfer_money()
        elif option == "2":
            buy_airtime()
        elif option == "3":
            withdraw_deposit()
        elif option == "4":
            check_balance()
        elif option == "5":
            change_pin()
        elif option == "0":
            print("Thank you for using NOLAP Pay!")
            break
        else:
            print("Invalid option.")



authenticate_user()
