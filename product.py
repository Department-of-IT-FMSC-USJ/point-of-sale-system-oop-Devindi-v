class Product:
    def __init__(self, product_id, name, unit_price, quantity):
        self.product_id = product_id
        self.name = name
        self.unit_price = unit_price
        self.quantity = quantity

    def display_product(self):
        print("Product ID:", self.product_id)
        print("Name:", self.name)
        print("Unit Price:", self.unit_price)
        print("Quantity:", self.quantity)
        print()