# Compound interest calculator

# Start with zero so each validation loop asks for a valid positive value.
principle = 0
rate = 0
time = 0

# Keep asking until the principal is greater than zero.
while principle <= 0:
    principle = float(input("enter the principle: "))
    if principle <= 0:
        print("principle shouldnt be less than or equal to zero:")

# Validate the annual interest rate and the time period in the same way.
while rate <= 0:
    rate = float(input("enter the intrest rate: "))
    if rate <= 0:
        print("intrest rate shouldnt be less than or equal to zero:")

while time <= 0:
    time = float(input("enter the time in years: "))
    if time <= 0:
        print("time shouldnt be less than or equal to zero:")

# Compound interest formula: P * (1 + r/100) ** t.
total = principle * pow((1 + rate / 100), time)

print(f" balance after {time} years is {total} :")