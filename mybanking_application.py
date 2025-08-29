print("++ Welcome to ABC Bank ++")

# Dictionary to store accounts -> {name: {"pin": pin, "balance": amount}}
accounts = {}

while True:
    print("\nPlease select the below services:")
    print("1) New Account")
    print("2) Deposit")
    print("3) Withdrawl")
    print("4) Balance Inquiry")
    print("5) Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("❌ Invalid input! Please enter a number (1-5).")
        continue

    # 1. New Account
    if choice == 1:
        name = input("Enter A/C holder name: ").strip()
        if not name.isalpha():
            print("❌ Name must contain alphabets only!")
            continue

        pin = input("Enter 4-digit PIN number: ").strip()
        if len(pin) != 4 or not pin.isdigit():
            print("❌ Invalid PIN! Must be exactly 4 digits.")
            continue

        try:
            amount = int(input("Enter Deposit Amount: "))
            if amount <= 0:
                print("❌ Deposit amount must be greater than 0.")
                continue
        except ValueError:
            print("❌ Invalid input! Enter numbers only.")
            continue

        accounts[name] = {"pin": pin, "balance": amount}
        print("✅ Successfully Account created...!!!")

    # 2. Deposit
    elif choice == 2:
        name = input("Enter A/C holder name: ").strip()
        pin = input("Enter PIN number: ").strip()

        if name in accounts and accounts[name]["pin"] == pin:
            print(f"Current Balance: {accounts[name]['balance']}")
            try:
                deposit = int(input("Enter Deposit Amount: "))
                if deposit > 0:
                    accounts[name]["balance"] += deposit
                    print("✅ Deposit Success..!!!")
                    print(f"Updated Balance: {accounts[name]['balance']}")
                else:
                    print("❌ Deposit amount must be greater than 0.")
            except ValueError:
                print("❌ Invalid input! Enter numbers only.")
        else:
            print("❌ Invalid Account Details")

    # 3. Withdrawl
    elif choice == 3:
        name = input("Enter A/C holder name: ").strip()
        pin = input("Enter PIN number: ").strip()

        if name in accounts and accounts[name]["pin"] == pin:
            print(f"Current Balance: {accounts[name]['balance']}")
            try:
                withdraw = int(input("Enter Withdrawl Amount: "))
                if 0 < withdraw <= accounts[name]["balance"]:
                    accounts[name]["balance"] -= withdraw
                    print("✅ Withdrawl Success..!!!")
                    print(f"Updated Balance: {accounts[name]['balance']}")
                else:
                    print("❌ Insufficient Balance")
            except ValueError:
                print("❌ Invalid input! Enter numbers only.")
        else:
            print("❌ Invalid Account Details")

    # 4. Balance Inquiry
    elif choice == 4:
        name = input("Enter A/C holder name: ").strip()
        pin = input("Enter PIN number: ").strip()

        if name in accounts and accounts[name]["pin"] == pin:
            print(f"✅ Account Valid -- Current Balance: {accounts[name]['balance']}")
        else:
            print("❌ Incorrect Account Details")

    # 5. Exit
    elif choice == 5:
        print("👋 Exit Application. Thank you for banking with us!")
        break

    else:
        print("❌ Please enter a number between 1 and 5.")
