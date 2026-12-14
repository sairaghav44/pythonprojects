# Temperature converter
# Convert Celsius to Fahrenheit or Fahrenheit to Celsius.

unit = input("is this temperature in Celsious or Farenheight ? ( C/F):")
temp = float(input("enter the temprature : "))

# C to F formula: (C * 9/5) + 32.
if unit == "C":
    temp = (temp * 9/5) + 32
    print(f"the temprature in Farenheight is {temp}F:")

# F to C formula: (F - 32) * 5/9.
elif unit == "F":
    temp = (temp - 32) * 5/9
    print(f"the temprature in Celsious is {temp}C:")

else:
    # Handle an input other than the two supported unit letters.
    print(f"the entered unit '{unit}' is not a valid!")