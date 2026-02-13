class PaymentHistory:
    def __init__(self, customer_id, invoice_no, amount_paid):
        self.customer_id = customer_id
        self.invoice_no = invoice_no
        self.amount_paid = amount_paid

    def display_payment(self):
        print("Customer ID:", self.customer_id)
        print("Invoice No:", self.invoice_no)
        print("Amount Paid:", self.amount_paid)
        print()
