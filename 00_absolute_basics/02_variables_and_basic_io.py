import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")


def solve():
    """
    CHAPTER 0.2: Variables, Basic Data Types & User Input
    GOAL: Store information in variables, inspect their types, and read input.
    PREREQUISITES: Chapter 0.1 (print and comments).
    """

    # ---------------------------------------------------------
    # 1. WHAT IS A VARIABLE?
    # ---------------------------------------------------------
    # Think of a variable as a sticky note with a name attached to a value.
    # Use `=` to assign a value to a variable name.

    name = "Sreevardhan"
    age = 22
    height = 5.9
    is_student = False

    multilinepara = """
Hey
bro
how are you?
"""

    # Pass variable names directly to print():
    print(name)
    print(age)
    print(multilinepara)

    # Separate multiple items with commas (Python inserts a space automatically):
    print("Name:", name, "| Age:", age , sep="X")

    # ---------------------------------------------------------
    # 2. UPDATING A VARIABLE'S VALUE
    # ---------------------------------------------------------
    # Variables can be reassigned anytime. New values replace old ones.
    score = 10
    print("Initial score:", score)

    score = 25
    print("Updated score:", score)

    # ---------------------------------------------------------
    # 3. THE 4 BASIC DATA TYPES
    # ---------------------------------------------------------
    # Python automatically determines the data type from the value assigned.
    # Use type() to inspect what type a value has.

    whole_number = 42          # int   (integer: whole numbers, positive or negative)
    decimal_number = 3.14      # float (floating-point: numbers with a decimal point)
    text = "Hello"             # str   (string: text wrapped in single or double quotes)
    flag = True                # bool  (boolean: only True or False — capital T and F)

    print(type(whole_number))    # <class 'int'>
    print(type(decimal_number))  # <class 'float'>
    print(type(text))            # <class 'str'>
    print(type(flag))            # <class 'bool'>

    # ---------------------------------------------------------
    # 4. NAMING RULES & CONVENTIONS
    # ---------------------------------------------------------
    # - Allowed characters: letters (a-z, A-Z), digits (0-9), underscore (_).
    # - Cannot start with a digit (e.g., `2nd_place` is invalid).
    # - Case-sensitive (`age` and `Age` are different variables).
    # - Python convention uses snake_case for variables:
    user_name = "NotSreevardhan"
    max_score_2 = 100
    print("User:", user_name, "| Max:", max_score_2)

    # ---------------------------------------------------------
    # 5. TAKING INPUT WITH input()
    # ---------------------------------------------------------
    # input() reads one line of text from standard input (or Input.txt here)
    # and returns it as a string (`str`).
    #
    # To test: put a word or name on line 1 of Input.txt and uncomment below:
    st = "3 4"
    favorite_lang = input()
    op = list(favorite_lang)
    print(op)
    print("You entered:", favorite_lang)

    # =========================================================
    # DEEP DIVE (Optional — For C++ Developers & Future Review)
    # =========================================================
    # - Dynamic Typing: Unlike C++ (`int x = 10;`), variable names in Python do
    #   not have fixed types. `x = 10` followed by `x = "hello"` is valid.
    # - Reference Semantics: Variables are name bindings (references) pointing to
    #   heap-allocated objects (`PyObject`), not fixed stack memory boxes.
    # - `input()` returns `str` even when the user types digits like `42`.
    #   Chapter 1 covers converting strings to `int` and `float`.


if __name__ == "__main__":
    solve()
