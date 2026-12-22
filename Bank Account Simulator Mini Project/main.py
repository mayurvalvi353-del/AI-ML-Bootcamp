import random
from datetime import datetime

# ==========================================
# ACCOUNT DATA
# ==========================================

accounts = []
transactions = []
feedback_list = []

# ==========================================
# COMMON FUNCTIONS
# ==========================================

def find_account(account_number):
    for account in accounts:
        if account["account_number"] == account_number:
            return account
    return None

def verify_pin(account):
    pin = get_input("Enter Security PIN: ")
    if pin == account["pin"]:
        return True
    print("\nIncorrect PIN!")
    return False

def get_amount():
    while True:
        try:
            amount = float(get_input("Enter Amount: Rs. "))
            if (
                amount > 0
                and amount != float("inf")
                and amount != float("-inf")
                and amount == amount
            ):
                return round(amount, 2)
            print("Invalid Amount! Enter an amount greater than zero.")
        except ValueError:
            print("Invalid Input! Please enter a numeric amount.")

def get_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty! Please enter a value.")

def record_transaction(account_number, amount, transaction_type, details):
    date = datetime.now()
    date = date.strftime("%d-%m-%Y")
    time = datetime.now()
    time = time.strftime("%H:%M:%S")

    transaction = {
        "account_number": account_number,
        "date": date,
        "time" : time,
        "amount": amount,
        "type": transaction_type,
        "details": details
    }
    transactions.append(transaction)

# ==========================================
# INPUT VALIDATION FUNCTIONS
# ==========================================

def get_name():
    while True:
        name = get_input("Full Name: ")
        if all(char.isalpha() or char.isspace() for char in name):
            return name
        print("Invalid Name! Please enter letters only.")

def get_contact():
    while True:
        contact = get_input("Contact Number: ")
        if contact.isdigit() and len(contact) == 10:
            return contact
        print("Invalid Contact Number! Enter exactly 10 digits.")

def get_email():
    while True:
        email = get_input("Email: ")
        if "@" in email and "." in email.split("@")[-1]:
            return email
        print("Invalid Email! Please enter a valid email address.")

def get_address():
    return get_input("Address: ")

def get_age():
    while True:
        age = get_input("Age: ")
        if age.isdigit() and int(age) >= 18:
            return int(age)
        print("Invalid Age! Age must be 18 or above.")

def get_pin():
    while True:
        pin = get_input("Create 4-digit PIN: ")
        if pin.isdigit() and len(pin) == 4:
            return pin
        print("Invalid PIN! Enter exactly 4 digits.")

# ==========================================
# 1. ACCOUNT CREATION
# ==========================================

def create_account():
    print("\n========== ACCOUNT CREATION ==========")
    name = get_name()
    while True:
        contact = get_contact()
        duplicate = False
        for account in accounts:
            if account["contact"] == contact:
                duplicate = True
                break

        if not duplicate:
            break
        print("Contact Number already registered! Enter another number.")

    while True:
        email = get_email()
        duplicate = False
        for account in accounts:
            if account["email"].lower() == email.lower():
                duplicate = True
                break
        if not duplicate:
            break
        print("Email already registered! Enter another email.")

    address = get_address()
    age = get_age()
    pin = get_pin()

    # Generate unique account number

    while True:
        account_number = "BNK" + str(random.randint(100000, 999999))
        if find_account(account_number) is None:
            break

    new_account = {
        "account_number": account_number,
        "name": name,
        "contact": contact,
        "email": email,
        "address": address,
        "age": age,
        "pin": pin,
        "balance": 0
    }

    accounts.append(new_account)

    print("\nAccount Created Successfully!")
    print("----------------------------------------")
    print("Account Holder:", name)
    print("Account Number:", account_number)
    print("Initial Balance: Rs. 0")
    print("----------------------------------------")
    print("Please remember your Account Number.")

    # Generate unique account number

    while True:
        account_number = "BNK" + str(random.randint(100000, 999999))
        if find_account(account_number) is None:
            break

    new_account = {
        "account_number": account_number,
        "name": name,
        "contact": contact,
        "email": email,
        "address": address,
        "age": int(age),
        "pin": pin,
        "balance": 0
    }
    accounts.append(new_account)
    print("\nAccount Created Successfully!")
    print("----------------------------------------")
    print("Account Holder:", name)
    print("Account Number:", account_number)
    print("Initial Balance: Rs. 0")
    print("----------------------------------------")
    print("Please remember your Account Number.")

# ==========================================
# 2. LOGIN
# ==========================================

def login():
    print("\n========== LOGIN ==========")
    account_number = get_input("Account Number: ")
    pin = get_input("Security PIN: ")
    account = find_account(account_number)
    if account is None:
        print("\nAccount Not Found!")
        return None
    if account["pin"] != pin:
        print("\nIncorrect PIN!")
        return None
    print("\nLogin Successful!")
    print("Welcome Back,", account["name"])
    return account

# ==========================================
# 3. DEPOSIT MONEY
# ==========================================

def deposit_money(account):
    print("\n========== DEPOSIT MONEY ==========")
    amount = get_amount()
    if amount is None:
        return
    if not verify_pin(account):
        return

    account["balance"] += amount
    record_transaction(
        account["account_number"],
        amount,
        "Deposit",
        "-"
    )

    print("\nDeposit Successful!")
    print("Deposited Amount: Rs.", amount)
    print("New Balance: Rs.", round(account["balance"], 2))

# ==========================================
# 4. WITHDRAW MONEY
# ==========================================

def withdraw_money(account):
    print("\n========== WITHDRAW MONEY ==========")
    amount = get_amount()
    if amount is None:
        return
    if not verify_pin(account):
        return
    if amount > account["balance"]:

        print("\nInsufficient Balance!")
        print("Available Balance: Rs.", account["balance"])
        return

    account["balance"] -= amount
    record_transaction(
        account["account_number"],
        amount,
        "Withdrawal",
        "-"
    )
    print("\nWithdrawal Successful!")
    print("Withdrawn Amount: Rs.", amount)
    print("Remaining Balance: Rs.", round(account["balance"], 2))

# ==========================================
# 5. TRANSFER MONEY
# ==========================================

def transfer_money(account):
    print("\n========== TRANSFER MONEY ==========")
    recipient_number = input(
        "Enter Recipient Account Number: "
    ).strip()

    if recipient_number == account["account_number"]:
        print("\nCannot transfer money to your own account!")
        return

    recipient = find_account(recipient_number)

    if recipient is None:
        print("\nRecipient Account Not Found!")
        return

    amount = get_amount()

    if amount is None:
        return

    if not verify_pin(account):
        return

    if amount > account["balance"]:
        print("\nInsufficient Balance!")
        return

    account["balance"] -= amount
    recipient["balance"] += amount

    # Record sender transaction
    record_transaction(
        account["account_number"],
        amount,
        "Transfer",
        "To " + recipient["name"] + " (" + recipient_number + ")"
    )

    # Record recipient transaction
    record_transaction(
        recipient_number,
        amount,
        "Transfer",
        "From " + account["name"] + " (" + account["account_number"] + ")"
    )

    print("\nTransfer Successful!")
    print("Recipient Name:", recipient["name"])
    print("Transfer Amount: Rs.", amount)
    print("Your New Balance: Rs.", round(account["balance"], 2))

# ==========================================
# 6. CHECK ACCOUNT BALANCE
# ==========================================

def check_balance(account):
    print("\n========== ACCOUNT BALANCE ==========")
    if not verify_pin(account):
        return

    print("\nAccount Holder:", account["name"])
    print("Account Number:", account["account_number"])
    print("Available Balance: Rs.", round(account["balance"], 2))

# ==========================================
# 7. ACCOUNT STATEMENT
# ==========================================

def account_statement(account):

    print("\n" + "-" * 100)
    print("-" * 100)

    print("\nOperation chosen: Account Statement\n")

    verify_pin(account)

    print(
        f"{'Date':<14}"
        f"{'Time':<14}"
        f"{'Amount':<12}"
        f"{'Transaction type':<23}"
        f"{'Details'}"
    )

    print("-" * 100)

    found = False

    for transaction in transactions:
        if transaction["account_number"] == account["account_number"]:
            found = True
            print(
                f"{transaction['date']:<14}"
                f"{transaction['time']:<14}"
                f"{transaction['amount']:<12.2f}"
                f"{transaction['type']:<23}"
                f"{transaction['details']}"
            )
    if not found:
        print("No Transactions Found!")
    print("\n" + "-" * 100)
    print("-" * 100)

# ==========================================
# 8. UPDATE USER DETAILS
# ==========================================

def update_details(account):
    print("\n========== UPDATE USER DETAILS ==========")
    if not verify_pin(account):
        return
    print("\nLeave blank to keep existing details.")
    # Update Name
    while True:
        name = input("New Name: ").strip()
        if not name or all(char.isalpha() or char.isspace() for char in name):
            break
        print("Invalid Name! Please enter a valid name.")
    # Update Contact
    while True:
        contact = input("New Contact: ").strip()
        if not contact:
            break
        if not contact.isdigit() or len(contact) != 10:
            print("Invalid Contact! Enter exactly 10 digits.")
            continue
        duplicate = False
        for other in accounts:
            if other is not account and other["contact"] == contact:
                duplicate = True
                break
        if duplicate:
            print("Contact Number already registered!")
            continue
        break
    # Update Email
    while True:
        email = input("New Email: ").strip()
        if not email:
            break
        if "@" not in email or "." not in email.split("@")[-1]:
            print("Invalid Email! Please enter a valid email.")
            continue
        duplicate = False
        for other in accounts:
            if other is not account and other["email"].lower() == email.lower():
                duplicate = True
                break
        if duplicate:
            print("Email already registered!")
            continue
        break
    # Update Address
    address = input("New Address: ").strip()
    if name:
        account["name"] = name
    if contact:
        account["contact"] = contact
    if email:
        account["email"] = email
    if address:
        account["address"] = address
    print("\nDetails Updated Successfully!")

# ==========================================
# 9. CHANGE PIN
# ==========================================

def change_pin(account):
    print("\n========== CHANGE PIN ==========")
    if not verify_pin(account):
        return
    new_pin = input("Enter New 4-digit PIN: ").strip()
    if not new_pin.isdigit() or len(new_pin) != 4:
        print("\nInvalid PIN!")
        return

    confirm_pin = input("Confirm New PIN: ").strip()
    if new_pin != confirm_pin:
        print("\nPIN Does Not Match!")
        return
    account["pin"] = new_pin
    print("\nPIN Changed Successfully!")

# ==========================================
# 10. DELETE ACCOUNT
# ==========================================

def delete_account(account):

    print("\n========== DELETE ACCOUNT ==========")
    print("Account Holder:", account["name"])
    print("Account Number:", account["account_number"])

    if not verify_pin(account):
        print("\nAccount Deletion Cancelled!")
        return False

    if account["balance"] > 0:
        print("\nCannot delete account with remaining balance!")
        print("Please withdraw or transfer your balance first.")
        return False

    confirmation = input(
        "\nAre you sure? Type YES to delete: "
    ).strip().upper()

    if confirmation != "YES":
        print("\nAccount Deletion Cancelled!")
        return False

    accounts.remove(account)
    print("\nAccount Deleted Successfully!")
    print("Previous transaction records are retained during this session.")
    return True

# ==========================================
# 11. HELP AND FEEDBACK
# ==========================================

def help_feedback():
    print("\n========== HELP & FEEDBACK ==========")
    print("1. Account Creation Help")
    print("2. Login Help")
    print("3. Deposit Help")
    print("4. Withdrawal Help")
    print("5. Transfer Help")
    print("6. Contact Support")
    print("7. Submit Feedback")
    print("8. Back")
    choice = get_input("\nPlease choose an option: ")
    if choice == "1":
        print("\nSelect Account Creation and enter your details.")
    elif choice == "2":
        print("\nEnter your Account Number and Security PIN.")
    elif choice == "3":
        print("\nLogin and select Deposit Money.")
    elif choice == "4":
        print("\nLogin and select Withdraw Money.")
    elif choice == "5":
        print("\nLogin and select Transfer Money.")

    elif choice == "6":
        print("\nThis is an educational simulator.")
        print("No real bank support is connected.")
    elif choice == "7":
        feedback = get_input("\nEnter your Feedback: ")
        feedback_list.append(feedback)
        print("\nThank you for your Feedback!")
    elif choice == "8":
        return
    else:
        print("\nInvalid Choice!")

# ==========================================
# 12. ACCOUNT DASHBOARD
# ==========================================

def account_dashboard(account):

    while True:
        print("\n" + "=" * 50)
        print("              ACCOUNT DASHBOARD")
        print("=" * 50)
        print("Welcome Back,", account["name"])
        print("Account Number:", account["account_number"])
        print("-" * 50)
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Transfer Money")
        print("4. Check Account Balance")
        print("5. Account Statement")
        print("6. Update User Details")
        print("7. Change PIN")
        print("8. Delete Account")
        print("9. Logout")
        print("-" * 50)
        choice = get_input("\nPlease choose an option: ")
        if choice == "1":
            deposit_money(account)
        elif choice == "2":
            withdraw_money(account)
        elif choice == "3":
            transfer_money(account)
        elif choice == "4":
            check_balance(account)
        elif choice == "5":
            account_statement(account)
        elif choice == "6":
            update_details(account)
        elif choice == "7":
            change_pin(account)
        elif choice == "8":
            deleted = delete_account(account)
            if deleted:
                break
        elif choice == "9":
            print("\nLogging Out...")
            break
        else:
            print("\nInvalid Choice! Please select between 1 and 9.")

# ==========================================
# 13. MAIN MENU
# ==========================================

def main():
    print("\n" + "=" * 50)
    print("       WELCOME TO BANK SIMULATOR PROJECT!!")
    print("=" * 50)

    while True:
        print("\n1. Account Creation")
        print("2. Login")
        print("3. Help & Feedback")
        print("4. Exit")
        print("-" * 50)
        choice = input("\nPlease choose an option: ").strip()
        if choice == "1":
            create_account()
        elif choice == "2":
            account = login()
            if account is not None:
                account_dashboard(account)
        elif choice == "3":
            help_feedback()
        elif choice == "4":
            print("\nThank you for using Bank Simulator!")
            print("Have a nice day!")
            break
        else:
            print("\nInvalid Choice! Please try again.")

# ==========================================
# PROGRAM STARTING POINT
# ==========================================

main()