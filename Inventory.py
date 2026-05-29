class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        print(f"Product Name: {self.name}")
        print(f"Price: ${self.price:.2f}")
        print(f"Quantity Available: {self.quantity}")
        print("------------------------")

    def update_quantity(self, amount):
        if self.quantity + amount < 0:
            print(f"Not enough stock of {self.name}.")
        else:
            self.quantity += amount
            print(f"{self.name} quantity updated to {self.quantity}")

    def total_value(self):
        return self.price * self.quantity


# Inventory list
inventory = []


# Function to calculate total inventory value
def calculate_total_value():
    total = sum(product.total_value() for product in inventory)
    print(f"\nTotal Inventory Value: ${total:.2f}")
    return total


# Function to add a new product
def add_product():
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))
    
    product = Product(name, price, quantity)
    inventory.append(product)
    print(f"{name} added to inventory.")
    
    calculate_total_value()  #show updated total


# Function to display inventory
def display_inventory():
    print("\nInventory:")
    for product in inventory:
        product.display_info()
    
    calculate_total_value()  #show total after listing


# Function to update product quantity
def update_product():
    name = input("Enter product name to update: ")
    
    for product in inventory:
        if product.name.lower() == name.lower():
            amount = int(input("Enter quantity change (+ restock, - sell): "))
            product.update_quantity(amount)
            
            calculate_total_value()  #show updated total
            return
    
    print("Product not found.")


# Menu 
def menu():
    while True:
        print("\n1. Add Product")
        print("2. Display Inventory")
        print("3. Update Product Quantity")
        print("4. Show Total Inventory Value")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            display_inventory()
        elif choice == "3":
            update_product()
        elif choice == "4":
            calculate_total_value()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice, try again.")



menu()