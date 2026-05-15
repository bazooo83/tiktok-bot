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
