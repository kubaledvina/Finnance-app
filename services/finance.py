from datetime import date
from database.db import insert_table, get_all_transactions


def add_income(amount):

    insert_table(
        amount,
        date.today(),
        "income",
        None
        )

def add_expense(amount):

    insert_table(
        amount,
        date.today(),
         "expense",
         None
        )


def balance_acount():

    balance = 0
    rows = get_all_transactions()

    for amount, transaction_type in rows:
        if transaction_type == "income":
            balance += amount

        elif transaction_type == "expense":
            balance -= amount


    return balance

