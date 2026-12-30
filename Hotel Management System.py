#Define the menu of Hotel Management System

menu = {
    'Pizza': 25,
    'Burger': 15,
    'Pasta': 20,
    'Salad': 10,
    'Coffee': 50
}

#Greet
print("Welcome to the Hotel Management System!")
print("Pizza: $25 \nBurger: $15 \nPasta: $20 \nSalad: $10 \nCoffee: $50")


order_total = 0

item_1 = input("Enter the first item you want to order: ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} has been added to your order.")
else:
    print(f"Order item {item_1} is not available.")


another_order = input("Do you want to order another item? (yes/no): ")
if another_order.lower() == "yes":
    item_2 = input("Enter the second item you want to order: ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Your item {item_2} has been added to your order.")
    else:
        print(f"Sorry, {item_2} is not available.")

print(f"The total amount of item ot pay is  ${order_total}")
