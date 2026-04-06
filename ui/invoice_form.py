
import tkinter as tk
from tkinter import ttk, messagebox
from models.invoice_model import get_next_invoice_number
from database.db import connect
from utils.helpers import calculate_totals
from utils.pdf_generator import generate_pdf
import json
from datetime import date

class InvoiceForm(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.items = []
        self.invoice_number = get_next_invoice_number()

        ttk.Label(self, text=f"Invoice: {self.invoice_number}").pack()

        self.customer = tk.StringVar()
        ttk.Entry(self, textvariable=self.customer).pack()

        self.tree = ttk.Treeview(self, columns=("Name","Qty","Price","Total"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(fill="both", expand=True)

        ttk.Button(self, text="Add Item", command=self.add_item).pack()
        self.total_label = ttk.Label(self, text="Total: 0")
        self.total_label.pack()

        ttk.Button(self, text="Save", command=self.save_invoice).pack()
        ttk.Button(self, text="PDF", command=self.export_pdf).pack()

    def add_item(self):
        win = tk.Toplevel()
        name = tk.StringVar()
        qty = tk.IntVar()
        price = tk.DoubleVar()

        ttk.Entry(win, textvariable=name).pack()
        ttk.Entry(win, textvariable=qty).pack()
        ttk.Entry(win, textvariable=price).pack()

        def save():
            total = qty.get()*price.get()
            item = {"product_name":name.get(),"quantity":qty.get(),"price":price.get(),"total":total}
            self.items.append(item)
            self.tree.insert("", "end", values=(name.get(),qty.get(),price.get(),total))
            self.update_total()
            win.destroy()

        ttk.Button(win, text="Save", command=save).pack()

    def update_total(self):
        subtotal, total = calculate_totals(self.items,0,0)
        self.total_label.config(text=f"Total: {total}")

    def save_invoice(self):
        conn = connect()
        cur = conn.cursor()

        subtotal, total = calculate_totals(self.items,0,0)

        cur.execute("INSERT INTO invoices VALUES (NULL,?,?,?,?,?,?,?,?,?)",
        (self.invoice_number,self.customer.get(),"","",str(date.today()),subtotal,0,0,total))

        invoice_id = cur.lastrowid

        for item in self.items:
            cur.execute("INSERT INTO invoice_items VALUES (NULL,?,?,?,?,?)",
            (invoice_id,item["product_name"],item["quantity"],item["price"],item["total"]))

        conn.commit()
        conn.close()

        messagebox.showinfo("Saved","Invoice Saved")

    def export_pdf(self):
        with open("config/settings.json") as f:
            settings = json.load(f)

        subtotal, total = calculate_totals(self.items,0,0)

        invoice = {
            "invoice_number": self.invoice_number,
            "customer_name": self.customer.get(),
            "phone": "",
            "address": "",
            "date": str(date.today()),
            "subtotal": subtotal,
            "discount": 0,
            "tax": 0,
            "total": total
        }

        path = generate_pdf(invoice, self.items, settings)
        messagebox.showinfo("PDF", path)
