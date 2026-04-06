
def calculate_totals(items, discount, tax):
    subtotal = sum(item['total'] for item in items)
    discount_amount = subtotal * (discount / 100)
    taxed = (subtotal - discount_amount) * (tax / 100)
    total = subtotal - discount_amount + taxed
    return subtotal, total
