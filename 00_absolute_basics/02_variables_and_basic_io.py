"""
CHAPTER 0.2: Variables, Basic Data Types & User Input
GOAL: Store information in variables, check their types, and read user input.
PREREQUISITES: Chapter 0.1 (print and comments).
"""

# ---------------------------------------------------------
# 1. WHAT IS A VARIABLE?
# ---------------------------------------------------------
# Think of a variable as a sticky note with a name attached to a piece of data.
# Use `=` to assign a value to a variable name.

name = "Sreevardhan"
age = 22
height = 5.9
is_student = False

# You can print variables by passing their names to print():
print(name)
print(age)

# Separate multiple items with commas inside print() (Python adds a space automatically):
print("Name:", name, "| Age:", age)


# ---------------------------------------------------------
# 2. CHANGING A VARIABLE'S VALUE
# ---------------------------------------------------------
# Variables can be updated anytime. New values overwrite old ones.
score = 10
print("Initial score:", score)

score = 25
print("Updated score:", score)


# ---------------------------------------------------------
# 3. THE 4 BASIC DATA TYPES
# ---------------------------------------------------------
# Python automatically figures out what kind of data you stored.
# Use type() to check the data type of any value.

whole_number = 42          # int   (integer: whole numbers, positive or negative)
decimal_number = 3.14      # float (floating-point: numbers with a decimal point)
text = "Hello"             # str   (string: text wrapped in single or double quotes)
flag = True                # bool  (boolean: only True or False — capital T and F)

print(type(whole_number))    # <class 'int'>
print(type(decimal_number))  # <class 'float'>
print(type(text))            # <class 'str'>
print(type(flag))            # <class 'bool'>


# ---------------------------------------------------------
# 4. NAMING RULES FOR VARIABLES
# ---------------------------------------------------------
# Valid names: letters, numbers, and underscores `_` (cannot start with a number).
# Standard Python style uses lowercase words separated by underscores (snake_case):
user_name = "NotSreevardhan"
max_score_2 = 100


# ---------------------------------------------------------
# 5. TAKING INPUT FROM THE USER (Commented out so file runs cleanly)
# ---------------------------------------------------------
# input() pauses the program, waits for the user to type something and press Enter,
# and ALWAYS gives back the result as text (str).
#
# Uncomment the 2 lines below to test interactively:
# favorite_lang = input("What language are you learning? ")
# print("You typed:", favorite_lang)


# =========================================================
# DEEP DIVE (Optional — For C++ Developers & Future Review)
# =========================================================
# - Dynamic Typing: Unlike C++ (`int x = 10;`), variable names in Python have
#   no fixed type. You can do `x = 10` and later `x = "hello"` without error.
# - Reference Semantics: In Python, variables are references (labels) bound to
#   objects in heap memory rather than fixed memory slots on the stack.
# - `input()` always returns `str`—even if the user types `42`. In Chapter 1,
#   we will cover converting that text into numbers using `int()` and `float()`.
