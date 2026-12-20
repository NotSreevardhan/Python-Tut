"""
FUNCTION 1: print() vs return (The `None` Trap)
Stage 1 — Function Basics (No Data Structures Yet)

What This File Covers:
- Defining a function with `def` and calling it
- Why `print()` is for humans (screen output) and `return` is for your program (reusable value)
- Why a function without `return` silently hands back `None` (`NoneType`)
- String immutability with `.strip()` and `.upper()` inside a function

Mental Model:
- `def` does NOT run the code inside — it only saves the recipe in memory.
- `print(x)` writes `x` on the screen and drops it on the floor.
- `return x` hands `x` back to whoever called the function so it can be stored or reused.
- No `return` statement = Python secretly appends `return None` at the end.

Common Traps:
1. Calling `name.strip()` without saving it (`clean = name.strip()`). Strings are immutable
   (like ink on paper), so `.strip()` returns a new photocopy instead of editing `name`.
2. Doing `a = greet_print("sam")` and then `a.upper()` -> crashes with `AttributeError`
   because `a` is `None`, not a string.
3. Confusing "I saw it printed on screen" with "my variable holds that value."

Expected Input.txt (spaces around the name are intentional):
  sam  
"""

import sys
from pathlib import Path

for parent in Path(__file__).resolve().parents:
    if (parent / "Input.txt").exists():
        sys.stdin = open(parent / "Input.txt", "r")
        sys.stdout = open(parent / "Output.txt", "w")
        break

input = sys.stdin.readline


# --- HELPER FUNCTIONS ---

# Prints the greeting directly; returns nothing (so Python returns `None`).
def greet_print(name):
    clean = name.strip()  # Removes leading/trailing spaces, tabs, and newlines
    print(f"Hi, {clean}!")  # f-string inserts the value of `clean` into the text


# Builds and returns the greeting string; prints nothing on its own.
def greet_return(name):
    clean = name.strip()
    return f"Hi, {clean}!"


# --- APPROACHES (Easy -> Better) ---

# Approach 1 (Easy): Using a print-only function (cannot reuse its output)
def approach_1_print_only(raw_name):
    # `greet_print` runs and displays "Hi, sam!", then hands back `None` into `result`.
    result = greet_print(raw_name)
    # Comma-separated items in `print` are automatically joined by a single space.
    print("Stored value:", result, "| Type:", type(result))


# Approach 2 (Better): Using `return` so the caller can store and transform the value
def approach_2_return_and_store(raw_name):
    # Nothing is printed here yet; the returned string is saved inside `message`.
    message = greet_return(raw_name)
    print("Original:", message)
    print("Uppercase:", message.upper())  # Works because `message` is a `str`, not `None`
    print("Length:", len(message))


# Approach 3 (Cleaner): Chaining calls without creating an extra temporary variable
# Python always evaluates the innermost call first: greet_return -> .upper() -> print.
def approach_3_chaining(raw_name):
    print(greet_return(raw_name).upper())


# --- BONUS VARIANTS ---

def double_print(x):
    print("Inside double_print:", x * 2)


def double_return(x):
    return x * 2


# Variant 1: Trying to do math with `print` vs `return`
def variant_1_math_reuse():
    a = double_print(5)  # Prints 10, stores `None` in `a`
    print("a is:", a)
    # a + 10  <-- WOULD CRASH: TypeError (cannot add NoneType and int)

    b = double_return(5)  # Stores 10 in `b`
    print("b + 10 =", b + 10)  # 20


# Variant 2: A bare `return` (with nothing after it) also returns `None`
def check_non_empty(text):
    if text.strip() == "":
        print("Empty input received.")
        return  # Exits early and returns `None`
    print("Valid input:", text.strip())


def variant_2_bare_return(raw_name):
    res1 = check_non_empty("   ")
    res2 = check_non_empty(raw_name)
    print("Return values:", res1, res2)


# Variant 3: Reusable string builder (`clean_initials`)
def clean_initials(first, last):
    f = first.strip()[0].upper()  # Index [0] grabs the first character of the string
    l = last.strip()[0].upper()
    return f"{f}.{l}."


def variant_3_initials():
    tag = clean_initials("  sree ", "  elavarthi ")
    print("Initials:", tag)


def solve():
    # `.rstrip("\r\n")` removes ONLY the trailing line break, keeping the spaces
    # so we can see `.strip()` actually do its job inside the functions.
    raw_name = input().rstrip("\r\n")
    print("=== Approach 1: print only ==="); approach_1_print_only(raw_name)
    print("=== Approach 2: return and store ==="); approach_2_return_and_store(raw_name)
    print("=== Approach 3: chaining ==="); approach_3_chaining(raw_name)
    print("=== Variant 1: math reuse ==="); variant_1_math_reuse()
    print("=== Variant 2: bare return ==="); variant_2_bare_return(raw_name)
    print("=== Variant 3: initials ==="); variant_3_initials()


if __name__ == "__main__":
    solve()
