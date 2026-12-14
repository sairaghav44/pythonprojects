# Username validator

username = input("enter a username :   ")

# len() checks the number of characters in the entered username.
if len(username) > 12:
    print("your user name cannot contain more than 12 characters")
# find(" ") returns the position of a space, or -1 when no space exists.
elif not username.find(" ") == -1:
    print("your yser name shouldnt contain any spaces")
# isalpha() is True only when every character is a letter.
elif not username.isalpha():
    print("your username should cant contain numbers or special characters")
else:
    # Reaching this branch means all three checks passed.
    print(f"welcome {username}")