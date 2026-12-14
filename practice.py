# Ask the user for three values. float() also allows decimal numbers.
num1 = float(input("Enter a number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter a third number: "))

# min() returns the smallest item from the list of supplied numbers.
min_num = min([num1, num2, num3])
print(f"{min_num} is the smallest number")