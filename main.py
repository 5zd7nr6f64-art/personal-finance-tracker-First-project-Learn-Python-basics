from account import Account
from transaction import Transaction
from data_loader import save_transactions
from report_generator import print_report
account = Account()
from data_loader import(
    save_transactions,
    load_transactions
)

def get_amount():

    while True:

        try:

            amount = float(input("Enter amount:"))

            if amount <= 0:
                print(
                    "Amount must be greater that 0"
                )
                continue
            return amount
        except ValueError:

            print("Please enter a valid number")
while True:

    print("\n=== Personal Finance Tracker ===")

    print("1 - Add Income")
    print("2 - Add Expense")
    print("3 - Show Balance")
    print("4 - Show Transactions")
    print("5- Show Report")
    print("6- Save Data")
    print("7 - Load Data")
    print("8 - Exit")

    choice = input(
        "Choose an option: "
    )

    if choice == "1":

        amount = get_amount()

        category = input(
            "Enter category: "
        )

        date = input(
            "Enter date: "
        )

        transaction = Transaction(
            amount,
            category,
            "Income",
            date
        )

        account.add_transaction(
            transaction
        )

        print(
            "Income added successfully."
        )

    elif choice == "2":

        amount = float(
            input("Enter amount: ")
        )

        category = input(
            "Enter category: "
        )

        date = input(
            "Enter date: "
        )

        transaction = Transaction(
            amount,
            category,
            "Expense",
            date
        )

        account.add_transaction(
            transaction
        )

        print(
            "Expense added successfully."
        )

    elif choice == "3":

        print(
            f"Current balance: {account.get_balance():.2f} €"
        )

    elif choice == "4":

        for transaction in account.get_transactions():#перебрать все транзакции по одной в списке "получить все транзакции"


            print(
                transaction.date,
                transaction.category,
                transaction.transaction_type
            )
    
    elif choice == "5":
        print_report(account)

    elif choice == "6":
     save_transactions(
         account.get_transactions()
     )
     print("Data saved successfully.")

    elif choice == "7":

        account.transactions = (
            load_transactions()
        )

        print("Data loaded successfully")

    elif choice == "8":

        print("Goodbye")
        break

    else:

        print(
            "Invalid option."
        )