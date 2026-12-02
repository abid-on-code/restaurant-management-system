
menu = [
    {"id": "1", "name": "Rice", "price": 50},
    {"id": "2", "name": "Chicken", "price": 150},
    {"id": "3", "name": "Vegetables", "price": 60},
    {"id": "4", "name": "Water", "price": 20}
]
orders = []

def show_menu():
    print("\nFOOD MENU")
    for item in menu:
        print(item["id"], item["name"], item["price"])

def add_food():
    food_id = input("Enter new food ID: ")
    for item in menu:
        if item["id"] == food_id:
            print("Food ID already exists.")
            return
    name = input("Enter food name: ")
    price = float(input("Enter food price: "))
    menu.append({"id": food_id, "name": name, "price": price})
    print("Food added.")

def take_order():
    show_menu()
    food_id = input("Enter food ID: ")
    for item in menu:
        if item["id"] == food_id:
            quantity = int(input("Enter quantity: "))
            if quantity > 0:
                orders.append({
                    "name": item["name"],
                    "price": item["price"],
                    "quantity": quantity
                })
                print("Order added.")
            else:
                print("Quantity must be positive.")
            return
    print("Food not found.")

def show_order():
    if len(orders) == 0:
        print("No orders.")
    for item in orders:
        print(item["name"], "Quantity:", item["quantity"],
              "Price:", item["price"])

def calculate_bill():
    total = 0
    for item in orders:
        total += item["price"] * item["quantity"]
    print("Total bill:", total)

def sales_summary():
    total = 0
    for item in orders:
        total += item["price"] * item["quantity"]
    print("Total ordered items:", len(orders))
    print("Total sales:", total)

while True:
    print("\nRESTAURANT MANAGEMENT SYSTEM")
    print("1. Show food menu")
    print("2. Add food item")
    print("3. Take order")
    print("4. View current order")
    print("5. Calculate bill")
    print("6. Sales summary")
    print("7. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        show_menu()
    elif choice == "2":
        add_food()
    elif choice == "3":
        take_order()
    elif choice == "4":
        show_order()
    elif choice == "5":
        calculate_bill()
    elif choice == "6":
        sales_summary()
    elif choice == "7":
        break
    else:
        print("Invalid choice.")
