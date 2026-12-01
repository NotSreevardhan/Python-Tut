"""
CHAPTER 0.3: Arithmetic & Comparison Operators
GOAL: Perform math calculations and compare values in Python.
PREREQUISITES: Chapter 0.2 (variables, int, float, bool).
"""

# ---------------------------------------------------------
# 1. ARITHMETIC OPERATORS (Math)
# ---------------------------------------------------------
a = 10
b = 3

print("Addition (10 + 3):", a + b)            # 13
print("Subtraction (10 - 3):", a - b)         # 7
print("Multiplication (10 * 3):", a * b)      # 30

# Division has TWO operators in Python:
print("True Division (10 / 3):", a / b)       # 3.3333333333333335 (always gives a float)
print("Floor Division (10 // 3):", a // b)    # 3 (drops the decimal, gives whole number)

# Remainder & Exponents:
print("Remainder / Modulo (10 % 3):", a % b)  # 1 (10 divided by 3 leaves remainder 1)
print("Power / Exponent (10 ** 3):", a ** b)  # 1000 (10 to the power of 3)


# ---------------------------------------------------------
# 2. SHORTHAND ASSIGNMENT OPERATORS
# ---------------------------------------------------------
# Instead of writing `count = count + 1`, use `+=`:
count = 5
count += 2   # same as: count = count + 2 -> 7
count *= 3   # same as: count = count * 3 -> 21
print("Updated count:", count)


# ---------------------------------------------------------
# 3. COMPARISON OPERATORS (Always produce True or False)
# ---------------------------------------------------------
x = 10
y = 20

print("Is x equal to y? (==):", x == y)         # False  (NOTE: `=` assigns, `==` compares!)
print("Is x not equal to y? (!=):", x != y)     # True
print("Is x less than y? (<):", x < y)          # True
print("Is x greater than y? (>):", x > y)       # False
print("Less than or equal (<=):", x <= 10)      # True
print("Greater than or equal (>=):", y >= 25)   # False


# ---------------------------------------------------------
# 4. LOGICAL OPERATORS (and, or, not)
# ---------------------------------------------------------
# Python uses plain English words instead of &&, ||, !
has_ticket = True
has_id = False

print("Both true (and):", has_ticket and has_id)     # False
print("At least one true (or):", has_ticket or has_id)  # True
print("Flip boolean (not):", not has_ticket)         # False


# =========================================================
# DEEP DIVE (Optional — Crucial C++ Differences)
# =========================================================
# 1. `/` vs `//`: In C++, `10 / 3` is integer division (`3`) because both operands
#    are `int`. In Python, `/` ALWAYS performs floating-point division (`3.333...`).
#    You must explicitly use `//` for integer floor division.
# 2. Negative Floor Division & Modulo:
#    - C++ truncates toward zero: `-7 / 2 == -3` and `-7 % 2 == -1`.
#    - Python rounds toward -infinity: `-7 // 2 == -4` and `-7 % 2 == 1`.
#    - In Python, `a % b` ALWAYS has the same sign as the divisor `b`—which is
#      actually cleaner for modular arithmetic in CP (no `(a % mod + mod) % mod` needed!).
# 3. No `++` or `--`: Python does NOT have `i++` or `++i`. Always write `i += 1`.
