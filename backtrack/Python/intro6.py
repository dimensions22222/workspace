# ----------03/10/24-----------

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def update_quantity(self, new_quantity):
        self.quantity = new_quantity

    def update_price(self, new_price):
        self.price = new_price

    def get_details(self):
        return f"Product Name: {self.name}, Price: {self.price}, Quantity: {self.quantity}"

class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product_name):
        # Filter the list to remove the product with the matching name
        self.products = [product for product in self.products if product.name != product_name]

    def display_inventory(self):
        if len(self.products) == 0:
            print("Inventory or product list is empty")

        else:
            for product in self.products:
                print(product.get_details())

    # function to take users input and manage inventory
def manage_inventory():

    inventory = Inventory()

    while True:
        print("\n--- Inventory Management System ---")
        print("1. Add Product")
        print("2. Remove Product")
        print("3. Display Inventory")
        print("4. Update Product Quantity")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter Product name")
            quantity = int(input(f"Enter quantity for product {name}: "))
            price = float(input(f"Enter price for product {name}: "))

            product = product(name, quantity, price)
            inventory.add_product()
            print(f"{name} has been added to the inventory.")

        elif choice == '2':
            name = input("Enter the name of the product to remove: ")
            inventory.remove_product(name)
            print(f"{name} has been removed from the inventory.")

        elif choice == '3':
            inventory.display_inventory()

        elif choice == '4':
            name = input("Enter the name of the product to update: ")
            for product in inventory.products:
                if product.name == name:
                    new_quantity = int(input(f"Enter new quantity for {name}: "))
                    product.update_quantity(new_quantity)
                    print(f"The quantity of {name} has been updated")
                    break
            else:
                print(F"Product {name} was not found in the inventory. ")

manage_inventory()
