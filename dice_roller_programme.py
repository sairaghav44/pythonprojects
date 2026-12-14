# Dice roller using text-based dice drawings.
import random

# Each dictionary value stores the five text lines used to draw that dice face.
# The key is the dice value, so dice_art[4] gives the drawing for a four.
dice_art = {
    1: (
        "┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘"),
    2: (
        "┌─────────┐",
        "│ ●       │",
        "│         │",
        "│       ● │",
        "└─────────┘"),
    3: (
        "┌─────────┐",
        "│  ●    ● │",
        "│         │",
        "│    ●    │",
        "└─────────┘"),
    4: (
        "┌─────────┐",
        "│ ●     ● │",
        "│         │",
        "│ ●     ● │",
        "└─────────┘"),
    5: (
        "┌─────────┐",
        "│ ●     ● │",
        "│    ●    │",
        "│ ●     ● │",
        "└─────────┘"),
    6: (
        "┌─────────┐",
        "│ ●     ● │",
        "│ ●     ● │",
        "│ ●     ● │",
        "└─────────┘")
}

# Store every random roll in a list so it can be drawn and added later.
dice = []
total = 0
num_of_dice = int(input("How many dice ?:  "))

# randint() includes both endpoints, so each roll is from 1 through 6.
for die in range(num_of_dice):
    dice.append(random.randint(1, 6))

# Look up the matching drawing for each roll and print its lines.
for die in range(num_of_dice):
    for line in dice_art.get(dice[die]):
        print(line)

# Add all rolled values to calculate the final total.
for die in dice:
    total += die

print(f"total : {total}")