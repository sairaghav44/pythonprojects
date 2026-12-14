# Weight converter

weight = float(input("Enter your weight:"))
unit = input("kilograms or pounds? (K or L):")

# Convert kilograms to pounds when the user enters K.
if unit == "K":
    weight = weight * 2.205
    unit = "lbs"
    print(f"your weight is {round(weight, 1)} {unit}")
# Convert pounds to kilograms when the user enters L.
elif unit == "L":
    weight = weight / 2.205
    unit = "Kgs"
    print(f"your weight is {round(weight, 1)} {unit}")
else:
    # Any other unit letter is outside the choices supported by this program.
    print(f"{unit} is not a valid input.")