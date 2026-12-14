# A dictionary connects each menu item to its price.
menu = {"pizza": 200,
        "burger": 150,
        "pasta": 180,
        "salad": 100,
        "soda": 50,
        "dessert": 120}

# The cart stores selected item names; total is calculated at checkout.
cart = []
total = 0

print("-------------MENU-------------")
# items() gives access to both the key (food) and value (price).
for key, value in menu.items():
    print(f"{key:10}: Rs {value}/- ")
print("------------------------------")

while True:
    food = input("select a item(type q to quit):").lower()
    if food == "q":
        break
    # get() returns None when the requested food is not a menu key.
    elif menu.get(food) is not None:
        cart.append(food)

print("-----------your cart----------")
# Look up each selected item's price and add it to the bill.
for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print()
print(f"Your total is : ERs {total}/-")