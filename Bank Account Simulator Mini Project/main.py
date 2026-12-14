from random import random

def welcome_screen():
    print()
    print("Welcome to Bank Simulator Project!!")
    print()
    print("1. Account creation\n2. Login\n3. Help & Feedback\n4. Exit")
    print()

def account_dashboard():
    print()
    print("Account Dashboard :")
    print()
    print("1. Deposite Money\n2. Withdraw money\n3. Transfer money\n4. Check Account Balance\n5. Account Statement\n6. Update User details\n7. Change PIN\n8. Service requests\n9. Logout")
    print("---------------------------------------------------------")
    int(input("Please choose an option based on what you need to do: "))

accounts = {}

def account_creation():
    customer = {}
    customer["Full Name"] = input("Full Name : ")
    customer["Age"] = input("Age : ")
    customer["Contact No."] = int(input("Contact No. : "))
    customer["Email"] = input("Email : ")
    customer["Address"] = input("Address : ")
    customer["Security PIN"] = int(input("Enter your Security PIN : "))
    customer["Account Type"] = input("Choose Account Type (Savings/Current) : ")

    acc_no = int(random()*9000000) + 1000000
    while acc_no in accounts :
        acc_no = int(random()*9000000) + 1000000
    customer["Account No."] = acc_no
    accounts[acc_no] = customer
    print("----------------------------------------------------------------------------------------------------------")
    print("Your account is created now, Please note down your account number and remember you Security Pin.\nHere is your Account Details :")
    print()
    for key, value in customer.items():
        print(f"{key} : {value}")
    print()
    print("---------------------------------------------------------\n---------------------------------------------------------")
    print()

def login():
    acc_no = int(input("Enter Your Account Number : "))
    pin = int(input("Enter Your Security PIN : "))
    print("Logging in...")
    print("---------------------------------------------------------\n---------------------------------------------------------")
    if acc_no in accounts and pin == accounts[acc_no]["Security PIN"]:
        print("Account Login Successfull!")
        account_dashboard()
    else :
        print("Incorrect credentials. Please enter correct information.")

while True :
    welcome_screen()
    choice = int(input("Please choose an option based on what you need to do: "))
    print("---------------------------------------------------------\n---------------------------------------------------------")
    if choice == 1 :
        print("Operation Chosen : Account Creation")
        account_creation()
    elif choice == 2 :
        print("Operation Chosen : Login")
        login()
    elif choice == 3 :
        print("Operation Chosen : Help & Feedback")
    elif choice == 4 :
        print("Operation Chosen : Exit")
        break
    else : 
        print("Please enter the options Available below.")
