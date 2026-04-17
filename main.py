def show_balance(balance):
    print(f"Your balance amount is ${balance}")
def deposit():
    amount1 = float(input("Enter a deposit amount: "))
    if amount1 <= 0:
        print("Invalid amount")
        return 0
    else:
        return amount1
def withdraw(balance):
    amount2 = float(input("Enter a withdraw amount: "))
    if amount2 > balance:
        print("Insufficient money")
        return 0
    elif amount2 < 0:
        print("The withdraw amount must be greater than 0")
        return 0
    else:
        return amount2


def banking_program():
    balance = 123
    is_running = True

    while is_running:
        print("BANKING PROGRAM")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter a choice from 1-4: ")

        if choice == "1":
            show_balance(balance)
        elif choice == "2":
            balance += deposit()
        elif choice == "3":
            balance -= withdraw(balance)
        elif choice == "4":
            is_running = False
        else:
            print("Invalid number")

    print("THANK YOU! HAVE A NICE DAY")

if __name__ == "__main__":
   banking_program()

