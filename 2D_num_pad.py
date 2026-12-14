# 2D key pad

# A tuple containing four smaller tuples creates a 2D structure (rows and columns).
# Each inner tuple represents one row of the keypad.
num_pad = ((1, 2, 3), 
           (4, 5, 6), 
           (7, 8, 9), 
           ('*', 0, '#'))

# The outer loop visits each row; the inner loop prints every item in that row.
for row in num_pad:
    for num in row:
        print(num, end=" ")

    # Move to the next line after printing one complete row.
    print()