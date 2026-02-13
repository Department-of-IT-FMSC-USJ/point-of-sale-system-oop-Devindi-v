from product import Product
from customer import Customer
from invoice import Invoice
from payment import PaymentHistory

def main():
    product = Product(101, "Pen", 50.0, 10)
    product.display_product()

    customer = Customer(1, "Nimal", "Male", 100, "New Year Offer", "0771234567")
    customer.display_customer()

    invoice = Invoice(5001, "2026-02-13", 2, 50.0)
    invoice.display_invoice()

    payment = PaymentHistory(1, 5001, 100.0)
    payment.display_payment()


if __name__ == "__main__":
    main()