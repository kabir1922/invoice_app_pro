
import tkinter as tk
from tkinter import ttk
from database.db import init_db
from ui.invoice_form import InvoiceForm
from ui.view_invoices import ViewInvoices
from ui.settings import Settings

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Invoice Generator PRO")
        self.geometry("900x600")

        init_db()

        sidebar = ttk.Frame(self)
        sidebar.pack(side="left", fill="y")

        self.container = ttk.Frame(self)
        self.container.pack(side="right", fill="both", expand=True)

        ttk.Button(sidebar, text="New Invoice", command=self.show_invoice).pack(fill="x")
        ttk.Button(sidebar, text="View Invoices", command=self.show_view).pack(fill="x")
        ttk.Button(sidebar, text="Settings", command=self.show_settings).pack(fill="x")

        self.current = None
        self.show_invoice()

    def clear(self):
        if self.current:
            self.current.destroy()

    def show_invoice(self):
        self.clear()
        self.current = InvoiceForm(self.container)
        self.current.pack(fill="both", expand=True)

    def show_view(self):
        self.clear()
        self.current = ViewInvoices(self.container)
        self.current.pack(fill="both", expand=True)

    def show_settings(self):
        self.clear()
        self.current = Settings(self.container)
        self.current.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = App()
    app.mainloop()
