
import tkinter as tk
from tkinter import ttk
from database.db import connect

class ViewInvoices(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.tree = ttk.Treeview(self, columns=("Inv","Customer","Total"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(fill="both", expand=True)

        self.load_data()

    def load_data(self):
        conn = connect()
        cur = conn.cursor()
        cur.execute("SELECT invoice_number, customer_name, total FROM invoices")
        for row in cur.fetchall():
            self.tree.insert("", "end", values=row)
        conn.close()
