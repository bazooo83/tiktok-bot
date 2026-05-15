# Hello World in Python
# This is a comment - comments start with a # symbol

# --- PRINTING ---
# Print a simple greeting to the screen
print("Hello, World!")
print("Welcome to Python!")
print()  # prints a blank line

# --- VARIABLES ---
# Variables store values so you can use them later
name = "Learner"
age = 20
print("Name:", name)
print("Age:", age)
print()

# --- BASIC MATH ---
print("2 + 2 =", 2 + 2)
print("10 - 3 =", 10 - 3)
print("4 * 5 =", 4 * 5)
print("9 / 2 =", 9 / 2)
print()

# --- LISTS ---
# A list holds multiple values in one variable
fruits = ["apple", "banana", "cherry"]
print("My favourite fruits:", fruits)
print("First fruit:", fruits[0])   # lists start at index 0
print("Number of fruits:", len(fruits))
print()

# --- LOOPS ---
# A for-loop repeats code for each item in a list
print("All fruits:")
for fruit in fruits:
    print(" -", fruit)
print()

# A range-based loop counts numbers
print("Counting to 5:")
for number in range(1, 6):
    print(" ", number)
print()

# --- USER INPUT ---
# input() pauses the program and waits for the user to type something
user_name = input("What is your name? ")
print("Nice to meet you,", user_name + "!")
print()

# --- IF / ELSE ---
# if/else lets your program make decisions
user_age = int(input("How old are you? "))  # int() converts text to a number

if user_age < 13:
    print("You're a kid — great time to start learning Python!")
elif user_age < 18:
    print("You're a teenager — Python is an awesome skill to have!")
elif user_age < 65:
    print("You're an adult — Python can supercharge your career!")
else:
    print("It's never too late to learn Python!")

# A simple even/odd check
print()
number = int(input("Pick a number: "))

if number % 2 == 0:
    print(number, "is even.")
else:
    print(number, "is odd.")
