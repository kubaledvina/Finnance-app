from datetime import date
from backend.database.db import insert_table, get_all_transactions
from backend.models.income import IncomeCreate
from backend.models.expense import ExpenseCreate


def add_income(income: IncomeCreate):

    insert_table(
        income.amount,
        date.today(),
        "income",
        None
        )

def add_expense(expense: ExpenseCreate):

    insert_table(
        expense.amount,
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


def get_transactions():
    return get_all_transactions()

