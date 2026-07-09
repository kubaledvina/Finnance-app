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


def insert_table( amount, date, transaction_type, category):
    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()

    query ="""INSERT INTO finance 
            ( amount, date, transaction_type, category) 
            VALUES (?, ?, ?, ?)
            """
    cur.execute(query, (amount, date, transaction_type, category))
    conn.commit()
    conn.close()


def get_all_transactions():
    conn = sqlite3.connect("finance.db")
    cur = conn.cursor()

    query = "SELECT amount, transaction_type FROM finance"
    cur.execute(query)

    rows = cur.fetchall()

    conn.close()
    return rows
