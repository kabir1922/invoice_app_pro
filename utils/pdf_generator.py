
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def generate_pdf(invoice, items, settings):
    file_name = f"{invoice['invoice_number']}.pdf"
    c = canvas.Canvas(file_name, pagesize=letter)

    c.setFont("Helvetica", 10)

    c.drawString(50, 750, settings["company_name"])
    c.drawString(50, 735, settings["address"])
    c.drawString(50, 720, settings["phone"])

    c.drawString(400, 750, f"Invoice: {invoice['invoice_number']}")
    c.drawString(400, 735, f"Date: {invoice['date']}")

    c.drawString(50, 690, f"Customer: {invoice['customer_name']}")
    c.drawString(50, 675, f"Phone: {invoice['phone']}")
    c.drawString(50, 660, f"Address: {invoice['address']}")

    y = 620
    c.drawString(50, y, "Product")
    c.drawString(250, y, "Qty")
    c.drawString(300, y, "Price")
    c.drawString(380, y, "Total")
    y -= 20

    for item in items:
        c.drawString(50, y, item["product_name"])
        c.drawString(250, y, str(item["quantity"]))
        c.drawString(300, y, str(item["price"]))
        c.drawString(380, y, str(item["total"]))
        y -= 20

    y -= 20
    c.drawString(300, y, f"Subtotal: {invoice['subtotal']}")
    y -= 20
    c.drawString(300, y, f"Discount: {invoice['discount']}%")
    y -= 20
    c.drawString(300, y, f"Tax: {invoice['tax']}%")
    y -= 20
    c.drawString(300, y, f"Total: {invoice['total']}")

    c.save()
    return os.path.abspath(file_name)
