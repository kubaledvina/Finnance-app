from datetime import date
from database.db import insert_table, create_table,  balance_acount



def menu():
    print("Welcome to the balance calculator!")
    print("1. Add income")
    print("2. Add expense")
    print("3. Balance")
    print("4. Exit")

    create_table()
    
    try:
        return int(input("Enter your choice: "))
    except ValueError:
        return 0



def add_income():
    amount = float(input("Enter your income: ").strip())

    return {
        "amount": amount,
        "date": date.today(),
        "transaction_type": "income",
        "description": None
    }


def add_expense():
    amount = float(input("Enter your expense: ").strip())

    return {
        "amount": amount,
        "date": date.today(),
        "transaction_type": "expense",
        "description": None
    }



while True:
    choice = menu()

    if choice == 1:
        income = add_income()
        insert_table(
            income["amount"],
            income["date"],
            income["transaction_type"],
            income["description"]
        )

    elif choice == 2:
        expense = add_expense()
        insert_table(
            expense["amount"],
            expense["date"],
            expense["transaction_type"],
            expense["description"]
        )

    elif choice == 3:
        print(f"Your balance acount: {balance_acount()}")

    elif choice == 4:
        break

    else:
        print("Invalid choice")

