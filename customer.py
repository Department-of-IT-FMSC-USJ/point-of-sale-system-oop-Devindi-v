class Customer:
    def __init__(self, customer_id, name, gender, loyalty_points, promotions, contact_no):
        self.customer_id = customer_id
        self.name = name
        self.gender = gender
        self.loyalty_points = loyalty_points
        self.promotions = promotions
        self.contact_no = contact_no

    def display_customer(self):
        print("Customer ID:", self.customer_id)
        print("Name:", self.name)
        print("Gender:", self.gender)
        print("Loyalty Points:", self.loyalty_points)
        print("Promotions:", self.promotions)
        print("Contact No:", self.contact_no)
        print()
