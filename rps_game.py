import random

# A tuple stores the valid choices; random.choice() selects the computer's move.
options = ("rock", "paper", "scissors")
player = None
computer = random.choice(options)

# Keep asking until the player enters one of the allowed choices.
while player not in options:
    player = input("Enter a choice (rock, paper, scissors): ").lower()

print(f"player : {player}")
print(f"computer : {computer}")

# First handle a tie, then check the winning combinations for each player choice.
if player == computer:
    print("It's a tie!")
elif player == "rock":
    if computer == "paper":
        print("You lose!")
    else:
        print("You win!")
elif player == "paper":
    if computer == "scissors":
        print("You lose!")
    else:
        print("You win!")
elif player == "scissors":
    if computer == "rock":
        print("You lose!")
    else:
        print("You win!")