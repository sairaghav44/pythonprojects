# Python Projects and Beginner Practice Guide

A collection of small Python programs created while learning the language. This repository is intended for students who want to read working examples, run them, understand the logic, and then experiment by changing the code.

The projects are deliberately small. You do not need to understand every line before starting. Pick a project that matches what you have learned, read the relevant explanation, run the program, and trace what happens.

## Getting started

### Requirements

- Python 3 installed on your computer.
- A code editor or terminal.
- No third-party packages are required for the projects in this repository. The programs use Python's standard library.

### Run a project

1. Download or clone this repository.
2. Open a terminal in the folder containing the Python files.
3. Run one file at a time:

```bash
python calculator.py
```

On some systems, the command may be `python3` instead:

```bash
python3 calculator.py
```

Replace `calculator.py` with the name of the project you want to run. If a filename contains spaces, keep the filename inside quotes when running it from a terminal.

## How to learn from these projects

For each project:

1. Read the explanation before looking at the code.
2. Identify the inputs, the processing, and the output.
3. Run the program with ordinary values.
4. Try unusual values and observe what happens.
5. Explain the important lines in your own words.
6. Make one small change, run it again, and check whether your prediction was correct.

Do not just copy and paste. The useful part is understanding why the program behaves the way it does.

---

# Project guide

## 1. Basic calculator
**File:** `calculator.py`

**What it does:** Takes two numbers and an arithmetic operator, then prints the result.

**Concepts used:**
- `input()` for reading user input.
- `float()` for converting text into a number.
- `if / elif / else` for choosing an operation.
- Arithmetic operators: `+`, `-`, `*`, and `/`.
- `round()` for limiting the displayed decimal places.

**How the program works:**
1. It asks the user which operation to perform.
2. It reads two numbers and converts them to floating-point values.
3. It compares the operator with each supported symbol.
4. The matching branch performs the calculation and prints the result.
5. If the operator is not supported, the final `else` branch prints an error message.

**Try changing it:** Add a remainder operation using `%`. Then consider what should happen if the second number is zero during division.

## 2. Calculator with regular expressions
**File:** `caliculator_v02.py`

**What it does:** A second calculator attempt. It uses a regular expression to extract digit sequences from the entered text before calculating.

**Concepts used:**
- Importing a standard-library module with `import re`.
- `re.findall()` for finding text that matches a pattern.
- Lists and indexing, because `findall()` returns a list.
- Converting extracted text with `int()`.
- Conditional statements and arithmetic.

**How the program works:**
1. It reads two inputs as strings.
2. The pattern `\\d+` finds one or more consecutive digits.
3. The first match is selected with `[0]` and converted to an integer.
4. The operator determines which arithmetic operation runs.

**Important limitation:** This version extracts digit sequences, not complete signed or decimal numbers. For example, decimal points and minus signs are not handled as part of the number. It also assumes that a digit sequence exists in each input.

**Try changing it:** Compare this approach with the simpler `float(input(...))` approach in `calculator.py`. Work out which inputs each version accepts.

## 3. Compound interest calculator
**File:** `compound_intrest_caliculator.py`

**What it does:** Calculates the balance after applying compound interest for a given number of years.

**Concepts used:**
- Variables and numeric input.
- `while` loops for input validation.
- Comparison operators.
- The `pow()` function.
- An f-string for displaying the result.

**Formula:**

```
A = P * (1 + r / 100) ** t
```

- `P` is the starting principal.
- `r` is the interest rate per year, expressed as a percentage.
- `t` is the time in years.
- `A` is the resulting balance.

**How the program works:**
1. It asks for the principal and repeats the prompt while the value is not positive.
2. It validates the interest rate and time period in the same way.
3. It applies the compound interest formula.
4. It prints the resulting balance.

**Try changing it:** Display the interest earned separately by subtracting the original principal from the final balance.

## 4. Dice roller
**File:** `dice_roller_programme.py`

**What it does:** Simulates rolling one or more six-sided dice, draws each result using text characters, and prints the sum.

**Concepts used:**
- Importing the `random` module.
- `random.randint()` for generating a random integer.
- Dictionaries and tuples.
- Lists and `append()`.
- Nested loops.
- Accumulators, such as `total`.

**How the program works:**
1. A dictionary named `dice_art` maps each possible dice value to a tuple of text lines.
2. The user chooses how many dice to roll.
3. A loop generates a random value for every die and stores it in a list.
4. Another loop looks up and prints the matching drawing.
5. A final loop adds all values to calculate the total.

**Try changing it:** Print the individual dice values before drawing them. Then experiment with calculating the average roll.

## 5. Expense tracker
**File:** `expense_tracker.py`

**What it does:** Collects expense descriptions and amounts, displays the entries, and calculates the total.

**Concepts used:**
- Lists containing dictionaries.
- `while` loops and `break`.
- String methods such as `lower()` and `strip()`.
- `split()` for separating a description from an amount.
- Dictionary keys and values.
- A running total.

**How the program works:**
1. It repeatedly asks for an entry in the format `Description : Amount`.
2. Typing `done` ends the input loop.
3. `split(":")` separates the description and amount.
4. A dictionary stores those two pieces of information.
5. The dictionary is appended to the `expenses` list.
6. A final loop adds the amount from each dictionary.

**Important limitation:** The program expects the user to enter the correct format and a valid number. An empty amount or a missing colon can cause an error. The imports at the top are not currently needed by the program.

**Try changing it:** Add a check that rejects an entry unless it contains both a description and an amount. You could also display the number of expenses recorded.

## 6. Online food ordering practice
**File:** `online _order_shi.py`

**What it does:** Displays a small menu, lets the user select food items, and calculates the cart total.

**Concepts used:**
- Dictionaries.
- `.items()` to access keys and values.
- `.get()` to look up a dictionary value safely.
- Lists and `append()`.
- `while` loops and conditional statements.
- Accumulating a total.

**How the program works:**
1. The `menu` dictionary stores each food item as a key and its price as the value.
2. A loop displays every item and its price.
3. The user enters an item name or types `q` to finish.
4. Valid item names are appended to the `cart` list.
5. The checkout loop looks up each item's price and adds it to the total.

**Try changing it:** Print the quantity of each item, or add a message when the user enters an item that is not on the menu.

## 7. Find the smallest of three numbers
**File:** `practice.py`

**What it does:** Reads three numbers and prints the smallest one.

**Concepts used:**
- Numeric input with `float()`.
- Lists.
- The built-in `min()` function.
- Variables and f-strings.

**How the program works:**
1. It asks for three values and converts each to a number.
2. It places the values in a list.
3. `min()` returns the smallest value in that list.
4. The result is printed.

**Try changing it:** Use `max()` to find the largest value. Then try solving the same problem using only `if / elif / else`.

## 8. Number guessing game
**File:** `py_num_guessing_game.py`

**What it does:** The computer chooses a random number between 1 and 100. The player keeps guessing until the correct number is found.

**Concepts used:**
- The `random` module.
- `random.randint()`.
- A `while` loop controlled by a Boolean variable.
- `isdigit()` and `int()`.
- Nested conditional statements.
- A counter.

**How the program works:**
1. The computer generates a secret number.
2. The loop asks the player for a guess.
3. `isdigit()` checks whether the input contains only digits.
4. The program checks whether the guess is in range.
5. It prints a higher-or-lower hint.
6. When the guess is correct, it changes `is_running` to `False`, ending the loop.

**Try changing it:** Add a maximum number of guesses. You could also let the player choose the minimum and maximum values.

## 9. Quiz game
**File:** `quiz_game.py`

**What it does:** Displays multiple-choice questions, checks answers, records guesses, and calculates a percentage score.

**Concepts used:**
- Tuples.
- Nested tuples.
- Lists.
- Indexing.
- `for` loops.
- `upper()` for normalizing input.
- Counters and percentage calculations.

**How the program works:**
1. The `questions`, `options`, and `answers` tuples store related information in matching positions.
2. The loop displays one question.
3. The current question index selects the correct group of options.
4. The player's answer is converted to uppercase and compared with the answer key.
5. Correct answers increase the score; all guesses are saved in a list.
6. At the end, the program displays the answer key, guesses, and percentage.

**Important detail:** The question, option, and answer positions must stay aligned. If you add a question, add its options and correct answer at the same index.

**Try changing it:** Accept only A, B, C, or D as a valid answer. Then add another question with its matching options and answer.

**Before sharing:** Some existing quiz output messages use very informal language. Review those printed strings and replace them with classroom-appropriate wording before presenting the program to others.

## 10. Rock, paper, scissors
**File:** `rps_game.py`

**What it does:** Lets a player choose rock, paper, or scissors and compares the choice with the computer's random selection.

**Concepts used:**
- Tuples.
- `random.choice()`.
- `while` loops.
- Membership testing with `in`.
- Nested `if / elif / else` statements.

**How the program works:**
1. The tuple stores the three valid choices.
2. The computer selects one choice randomly.
3. The input loop repeats until the player enters a valid choice.
4. The program checks for a tie.
5. It then checks the winning and losing combinations for the player's choice.

**Try changing it:** Add a score counter and repeat the game for several rounds.

## 11. Shopping cart
**File:** `shopping_cart.py`

**What it does:** Collects item names and their prices, then prints the cart and total cost.

**Concepts used:**
- Lists.
- `append()`.
- `while` loops and `break`.
- `for` loops.
- Numeric conversion with `float()`.
- Accumulators and formatted output.

**How the program works:**
1. The user enters an item name.
2. Typing `q` ends the input loop.
3. Otherwise, the program asks for the item's price.
4. The item and price are appended to separate lists.
5. The program prints the item names and adds all prices.

**Important detail:** The item at index 0 in `foods` belongs to the price at index 0 in `prices`. The same index relationship must be preserved in both lists.

**Try changing it:** Print each item beside its price. Then consider storing each item and price together in a dictionary.

## 12. Temperature converter
**File:** `temprature_converter.py`

**What it does:** Converts a temperature from Celsius to Fahrenheit or from Fahrenheit to Celsius.

**Concepts used:**
- User input.
- `float()`.
- Conditional statements.
- Arithmetic expressions.
- Reassigning a variable.

**Formulas:**

```
F = (C * 9 / 5) + 32
C = (F - 32) * 5 / 9
```

**How the program works:**
1. The user chooses C or F.
2. The program reads the temperature.
3. If the unit is C, it applies the Celsius-to-Fahrenheit formula.
4. If the unit is F, it applies the Fahrenheit-to-Celsius formula.
5. Any other unit produces an error message.

**Try changing it:** Make the unit input case-insensitive by converting it with `upper()`.

## 13. Countdown timer
**File:** `timer.py`

**What it does:** Counts down from a number of seconds to one, displaying hours, minutes, and seconds.

**Concepts used:**
- The `time` module.
- `range()` with a negative step.
- Integer division and modulo.
- F-string formatting.
- `time.sleep()`.

**How the program works:**
1. The user enters the duration in seconds.
2. The loop counts down by one on every iteration.
3. Modulo and division split the remaining seconds into hours, minutes, and seconds.
4. The format specifier `:02d` displays each part with at least two digits.
5. `time.sleep(1)` pauses for one second between updates.

**Try changing it:** Display the time with colons instead of periods. Then investigate how the program should handle a negative starting value.

## 14. Username validator
**File:** `username.py`

**What it does:** Checks a username against three simple rules before accepting it.

**Concepts used:**
- `len()`.
- String methods: `find()` and `isalpha()`.
- Conditional statements.
- Boolean expressions.

**How the program works:**
1. It reads a username.
2. It rejects names longer than 12 characters.
3. It rejects names containing a space.
4. It rejects names containing anything other than letters.
5. If all checks pass, it prints a welcome message.

**Try changing it:** Allow numbers but continue rejecting spaces. Research `isalnum()` and compare it with `isalpha()`.

## 15. Weight converter
**File:** `weight_converter.py`

**What it does:** Converts kilograms to pounds or pounds to kilograms.

**Concepts used:**
- Numeric input.
- Conditional statements.
- Arithmetic.
- Variable reassignment.
- `round()`.

**Conversion factor:** One kilogram is approximately 2.205 pounds.

**How the program works:**
1. The user enters a weight and selects K or L.
2. K multiplies the value by 2.205 to convert kilograms to pounds.
3. L divides the value by 2.205 to convert pounds to kilograms.
4. The result is rounded to one decimal place.
5. An unsupported unit produces an error message.

**Try changing it:** Make the unit input case-insensitive, or display a more descriptive message showing both the original and converted values.

## 16. Two-dimensional number pad
**File:** `2D_num_pad.py`

**What it does:** Prints a keypad layout using rows and columns.

**Concepts used:**
- Tuples.
- Nested tuples.
- Nested `for` loops.
- The `end` parameter in `print()`.

**How the program works:**
1. The outer tuple contains four inner tuples.
2. Each inner tuple represents one row.
3. The outer loop selects a row.
4. The inner loop prints each value in that row.
5. The final `print()` moves output to the next line.

**Try changing it:** Add another row or change the keypad layout. Observe how the nested loops print the new structure without needing to change the loops themselves.

---

# Quick concept map

| Concept | Projects where you can see it |
|---|---|
| Variables and data types | All projects |
| `input()` and type conversion | Calculator, converters, timer, games |
| `if / elif / else` | Calculator, converters, username validator, games |
| `while` loops | Expense tracker, ordering, guessing game, shopping cart |
| `for` loops | Dice roller, quiz, timer, number pad |
| Lists | Dice roller, expense tracker, shopping cart, quiz |
| Tuples | Number pad, quiz, rock-paper-scissors, dice drawings |
| Dictionaries | Expense tracker, food ordering, dice drawings |
| String methods | Expense tracker, username validator, games |
| Random numbers | Dice roller, guessing game, rock-paper-scissors |
| Standard-library modules | `random`, `re`, `time` |
| Arithmetic and formulas | Calculators, converters, compound interest, timer |

# A few useful reminders

- `input()` returns a string. Convert it with `int()` or `float()` when you need a number.
- A list uses square brackets: `[]`. A tuple uses parentheses: `()`. A dictionary uses key-value pairs inside braces: `{}`.
- A set stores unique values. A dictionary also has unique keys, but its values can repeat.
- `append()` adds one item to the end of a list.
- `range()` generates a sequence of numbers. Its stop value is excluded.
- `break` exits the nearest loop.
- `return` sends a value back from a function. These examples mostly use `print()` because they are small beginner programs.
- Read error messages carefully. They usually point to the line where Python noticed a problem, not necessarily the exact place where the mistake began.

# Suggested learning order

If you are new to Python, try this order:

1. `practice.py`
2. `calculator.py`
3. `temprature_converter.py`
4. `weight_converter.py`
5. `username.py`
6. `2D_num_pad.py`
7. `shopping_cart.py`
8. `online _order_shi.py`
9. `py_num_guessing_game.py`
10. `rps_game.py`
11. `quiz_game.py`
12. `dice_roller_programme.py`
13. `timer.py`
14. `compound_intrest_caliculator.py`
15. `expense_tracker.py`
16. `caliculator_v02.py`

This is only a suggested path. You can jump to any project whose concepts you already understand.

# Final note

These programs are learning exercises, not production-ready applications. They are useful for practicing the building blocks of Python: taking input, storing data, making decisions, repeating work, and displaying results.

The best next step after running a project is to change one thing yourself. Keep the original version understandable, experiment carefully, and make sure you can explain the changes you made.
