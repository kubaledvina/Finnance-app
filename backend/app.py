from fastapi import FastAPI
from backend.services.finance import add_income, add_expense, balance_acount, get_transactions
from backend.models.income import IncomeCreate
from backend.models.expense import ExpenseCreate

app = FastAPI()

@app.get("/balance")
def balance() -> int:
    return balance_acount()

@app.post("/income")
def income(income: IncomeCreate):
    return add_income(income)

@app.post("/expense")
def expense(expense: ExpenseCreate):
    return add_expense(expense)

@app.get("/transactions")
def transactions():
    return get_transactions()
