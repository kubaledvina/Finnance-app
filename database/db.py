import sqlite3



def create_table():
    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()

    cur.execute("""CREATE TABLE IF NOT EXISTS finance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            date DATETIME,
            transaction_type TEXT,
            description TEXT
            )
            """)
    conn.commit()
    conn.close()


def insert_table( amount, date, transaction_type, description):
    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()

    query ="""INSERT INTO finance 
            ( amount, date, transaction_type, description) 
            VALUES (?, ?, ?, ?)
            """
    cur.execute(query, (amount, date, transaction_type, description))
    conn.commit()
    conn.close()


def balance_acount():
    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()
    query = """SELECT amount, transaction_type FROM finance"""
    cur.execute(query)
    rows = cur.fetchall()

    balance = 0
    for amount, transaction_type in rows:
        if transaction_type == "income":
            balance += amount

        elif transaction_type == "expense":
            balance -= amount

    conn.close()
    return balance
