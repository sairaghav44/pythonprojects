# Shopping cart program

# Keep item names and prices in separate lists at matching indexes.
foods = []
prices = []
total = 0

while True:
    food = input("enter a food to buy (or type q to quit ):")
    if food.lower() == 'q':
        break
    else:
        # Ask for the price, then append both values to their respective lists.
        price = float(input(f"enter the price of {food} :"))
        foods.append(food)
        prices.append(price)

print("-----your cart-----")

# Print each item that was entered into the cart.
for food in foods:
    print(food, end=" ")

# Add all prices to calculate the amount due.
for price in prices:
    total += price

print()
print(f"your total is :{total:.2f}/-")