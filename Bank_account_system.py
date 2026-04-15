accounts = {}

# Create Account
def create_account():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        print("Account already exists!")
        return

    name = input("Enter Name: ")
    balance = float(input("Enter Initial Balance: "))

    accounts[acc_no] = {
        "name": name,
        "balance": balance,
        "history": [f"Account created with balance {balance}"]
    }
    print("Account created successfully!")


# Deposit Money
def deposit():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        amount = float(input("Enter amount to deposit: "))
        accounts[acc_no]["balance"] += amount
        accounts[acc_no]["history"].append(f"Deposited {amount}")
        print("Deposit successful!")
    else:
        print("Account not found!")


# Withdraw Money
def withdraw():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        amount = float(input("Enter amount to withdraw: "))
        if amount > accounts[acc_no]["balance"]:
            print("Insufficient balance!")
        else:
            accounts[acc_no]["balance"] -= amount
            accounts[acc_no]["history"].append(f"Withdrawn {amount}")
            print("Withdrawal successful!")
    else:
        print("Account not found!")


# Check Balance
def check_balance():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        print(f"Balance: {accounts[acc_no]['balance']}")
    else:
        print("Account not found!")


# View All Accounts
def view_accounts():
    if not accounts:
        print("No accounts available.")
        return

    for acc_no, details in accounts.items():
        print(f"Acc No: {acc_no}, Name: {details['name']}, Balance: {details['balance']}")


# Search Account
def search_account():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        print(accounts[acc_no])
    else:
        print("Account not found!")


# View Transaction History (Bonus)
def transaction_history():
    acc_no = input("Enter Account Number: ")
    if acc_no in accounts:
        for t in accounts[acc_no]["history"]:
            print(t)
    else:
        print("Account not found!")


# Menu
def menu():
    while True:
        print("\n--- Bank Management System ---")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. View All Accounts")
        print("6. Search Account")
        print("7. Transaction History")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            create_account()
        elif choice == '2':
            deposit()
        elif choice == '3':
            withdraw()
        elif choice == '4':
            check_balance()
        elif choice == '5':
            view_accounts()
        elif choice == '6':
            search_account()
        elif choice == '7':
            transaction_history()
        elif choice == '8':
            print("Thank you!")
            break
        else:
            print("Invalid choice!")


# Run program
menu()