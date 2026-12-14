# Calculator v1.0

# input() returns text, so the operator is kept as a string.
operator = input("enter  a operator (+,-,*,/): ")

# float() converts the entered text into numbers, including decimal values.
num1 = float(input("enter the 1st number : "))
num2 = float(input("enter the 2nd number : "))

# Each branch checks which operation the user selected.
if operator == "+":
    result = num1 + num2
    print(round(result, 2))
elif operator == "-":
    result = num1 - num2
    print(round(result, 2))
elif operator == "*":
    result = num1 * num2
    print(round(result, 2))
elif operator == "/":
    result = num1 / num2
    print(round(result, 2))
else:
    # This runs when the operator does not match any supported option.
    print(f"Entered '{operator}' is not a valid operator!")