
from database.db import connect

def get_next_invoice_number():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM invoices")
    count = cur.fetchone()[0] + 1
    conn.close()
    return f"INV-{count:04d}"
