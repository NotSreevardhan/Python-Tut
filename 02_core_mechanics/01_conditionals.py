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
    CHAPTER 2.1: Conditionals & Decision Making (if / elif / else)
    GOAL: Make your program choose different paths based on conditions.
    PREREQUISITES: Chapter 0 & 1 (booleans, comparison operators, logical operators).
    """

    # ---------------------------------------------------------
    # 1. BASIC if / else STATEMENT
    # ---------------------------------------------------------
    # Note the colon `:` at the end of the `if` line, and 4 spaces of indentation
    # for the code that belongs inside that branch.
    age = 20

    if age >= 18:
        print("Eligible to vote.")
    else:
        print("Not eligible yet.")

    # ---------------------------------------------------------
    # 2. MULTIPLE BRANCHES WITH elif ("else if")
    # ---------------------------------------------------------
    # Python checks conditions from TOP to BOTTOM and runs ONLY the FIRST
    # branch whose condition evaluates to True.
    score = 84

    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "D"

    print(f"Score {score} -> Grade {grade}")

    # ---------------------------------------------------------
    # 3. COMBINING CONDITIONS (and, or, not) & NESTING
    # ---------------------------------------------------------
    has_ticket = True
    is_vip = False

    if not True or False and True:
        print("Vip.")

    if not has_ticket and is_vip or has_ticket:
        print("Enter through VIP lounge.")
    elif has_ticket or is_vip:
        print("Enter through main gate.")
    else:
        print("Access denied.")

    # Nested if (an `if` inside another `if`):
    num = 12
    if num > 0:
        if num % 2 == 0:
            print(f"{num} is a positive even number.")
        else:
            print(f"{num} is a positive odd number.")

    # ---------------------------------------------------------
    # 4. TRUTHY / FALSY SHORTCUTS IN CONDITIONS
    # ---------------------------------------------------------
    # Remember from Chapter 1.1: 0, 0.0, "", and None are treated as False.
    # Anything non-zero or non-empty is treated as True.
    username = "NotSreevardhan"

    if username:  # Cleaner than writing `if len(username) > 0:`
        print(f"Welcome back, {username}!")

    remainder = 0
    if not remainder:  # True when remainder == 0
        print("Divisible with zero remainder!")

    # ---------------------------------------------------------
    # 5. TERNARY EXPRESSION (One-Line if / else)
    # ---------------------------------------------------------
    # Syntax: <value_if_true> if <condition> else <value_if_false>
    a, b = 28, 27
    larger = a if a > b else b
    parity = "Even" if larger % 2 == 0 else "Odd"
    print(f"Larger: {larger} ({parity})")

    # =========================================================
    # DEEP DIVE (Optional — C++ Comparison & CP Notes)
    # =========================================================
    # 1. C++ `else if` vs Python `elif`: Python uses `elif` to avoid deeply
    #    nested indentation levels.
    # 2. C++ `cond ? x : y` vs Python `x if cond else y`: Notice the condition
    #    sits in the MIDDLE in Python. Both sides evaluate lazily (only the
    #    chosen branch executes).
    # 3. `match / case` (Python 3.10+): Python also has structural pattern
    #    matching (`match x: case 1: ... case _: ...`), which acts like an
    #    upgraded C++ `switch` statement without fall-through bugs.
    # 4. Classic CP Problem Using Only Conditionals: Codeforces 4A (Watermelon)
    #    -> `print("YES" if w > 2 and w % 2 == 0 else "NO")`.


if __name__ == "__main__":
    solve()
