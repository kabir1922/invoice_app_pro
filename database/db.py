
import sqlite3

DB_NAME = "invoice.db"

def connect():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS invoices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_number TEXT,
        customer_name TEXT,
        phone TEXT,
        address TEXT,
        date TEXT,
        subtotal REAL,
        discount REAL,
        tax REAL,
        total REAL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS invoice_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_id INTEGER,
        product_name TEXT,
        quantity INTEGER,
        price REAL,
        total REAL
    )
    """)

    conn.commit()
    conn.close()
