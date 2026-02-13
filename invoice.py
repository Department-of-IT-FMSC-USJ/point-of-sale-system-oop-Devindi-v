class Invoice:
    def __init__(self, invoice_no, date, quantity, unit_price):
        self.invoice_no = invoice_no
        self.date = date
        self.quantity = quantity
        self.unit_price = unit_price
        self.total_price = self.quantity * self.unit_price

    def display_invoice(self):
        print("Invoice No:", self.invoice_no)
        print("Date:", self.date)
        print("Quantity:", self.quantity)
        print("Total Price:", self.total_price)
        print()