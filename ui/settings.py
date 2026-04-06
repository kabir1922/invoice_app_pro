
import tkinter as tk
from tkinter import ttk
import json

class Settings(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.company = tk.StringVar()
        self.address = tk.StringVar()
        self.phone = tk.StringVar()

        ttk.Entry(self, textvariable=self.company).pack()
        ttk.Entry(self, textvariable=self.address).pack()
        ttk.Entry(self, textvariable=self.phone).pack()

        ttk.Button(self, text="Save", command=self.save).pack()
        self.load()

    def load(self):
        with open("config/settings.json") as f:
            data = json.load(f)
            self.company.set(data["company_name"])
            self.address.set(data["address"])
            self.phone.set(data["phone"])

    def save(self):
        data = {
            "company_name": self.company.get(),
            "address": self.address.get(),
            "phone": self.phone.get()
        }
        with open("config/settings.json","w") as f:
            json.dump(data, f)
