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
    CHAPTER 0.3: Arithmetic, Comparison & Logical Operators
    GOAL: Perform math operations, compare values, and combine conditions.
    PREREQUISITES: Chapter 0.2 (variables, int, float, bool).
    """

    # ---------------------------------------------------------
    # 1. ARITHMETIC OPERATORS (Math)
    # ---------------------------------------------------------
    a = -10
    b = 3

    print("Addition (10 + 3):", a + b)            # 13
    print("Subtraction (10 - 3):", a - b)         # 7
    print("Multiplication (10 * 3):", a * b)      # 30

    # Division has TWO distinct operators in Python:
    print("True Division (10 / 3):", a / b)       # -3.3333333333333335 (returns float)
    print("Floor Division (10 // 3):", a // b)    # 3 (drops decimal, rounds down)
    print(-11//3 , 13//3)
    # Remainder & Exponents:
    print("Remainder / Modulo (10 % 3):", a % b)  # 1 (remainder of 10 divided by 3)
    print("Power / Exponent (10 ** 3):", a ** b)  # 1000 (10 raised to the power 3)

    # ---------------------------------------------------------
    # 2. OPERATOR PRECEDENCE (Order of Operations)
    # ---------------------------------------------------------
    # Python follows standard math order (PEMDAS):
    # Parentheses () -> Exponents ** -> *, /, //, % -> +, -
    print("Without parentheses (2 + 3 * 4):", 2 + 3 * 4)      # 14
    print("With parentheses ((2 + 3) * 4):", (2 + 3) * 4)     # 20

    # ---------------------------------------------------------
    # 3. SHORTHAND ASSIGNMENT OPERATORS
    # ---------------------------------------------------------
    count = 5
    count += 2   # same as: count = count + 2 -> 7
    count -= 1   # same as: count = count - 1 -> 6
    count *= 3   # same as: count = count * 3 -> 18
    print("Updated count:", count)

    # ---------------------------------------------------------
    # 4. COMPARISON OPERATORS (Result is always True or False)
    # ---------------------------------------------------------
    x = 10
    y = 20

    print("Equal (x == y):", x == y)                   # False (`=` assigns, `==` compares)
    print("Not equal (x != y):", x != y)               # True
    print("Less than (x < y):", x < y)                 # True
    print("Greater than (x > y):", x > y)              # False
    print("Less than or equal (x <= 10):", x <= 10)    # True
    print("Greater than or equal (y >= 25):", y >= 25) # False

    # Python allows chaining comparisons naturally (like math notation):
    mid = 15
    print("Is 10 < 15 < 20?:", x < mid < y)            # True

    # ---------------------------------------------------------
    # 5. LOGICAL OPERATORS (and, or, not)
    # ---------------------------------------------------------
    # Python uses English keywords instead of &&, ||, !
    has_ticket = True
    has_id = False

    print("Both true (and):", has_ticket and has_id)     # False
    print("At least one true (or):", has_ticket or has_id)  # True
    print("Opposite (not):", not has_ticket)             # False

    # =========================================================
    # DEEP DIVE (Optional — Crucial C++ Differences)
    # =========================================================
    # 1. `/` vs `//`: In C++, `10 / 3` evaluates to `3` (integer division) because
    #    both operands are `int`. In Python, `/` performs floating-point division
    #    (`3.333...`). Use `//` when you want integer floor division.
    # 2. Negative Floor Division & Modulo:
    #    - C++ truncates toward zero: `-7 / 2 == -3` and `-7 % 2 == -1`.
    #    - Python floors toward -infinity: `-7 // 2 == -4` and `-7 % 2 == 1`.
    #    - In Python, `a % b` shares the sign of the divisor `b`, so modular
    #      reduction `(a - b) % mod` works cleanly without adding `+ mod` first.
    print("Modular for -ve numbers would be :",(3 - 5) % 9)
    print(-1234//10) # -123.4
    # 3. Short-Circuit Evaluation: `A and B` stops if `A` is False; `A or B`
    #    stops if `A` is True (same as C++ `&&` and `||`).
    # 4. No `++` or `--`: Python has no increment/decrement operators; use `+= 1`.
    print(round(-13/7))

if __name__ == "__main__":
    solve()
