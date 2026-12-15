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
    CHAPTER 1.1: Type Conversion (Casting), None & Truthiness
    GOAL: Convert data between str, int, float, and bool safely.
    PREREQUISITES: Chapter 0 (variables, basic types, operators).
    """
    # ---------------------------------------------------------
    # 1. WHY TYPE CONVERSION MATTERS
    # ---------------------------------------------------------
    # Remember: input() ALWAYS gives you text (str), even if the user types 25.
    # You cannot do math directly on text:
    age_text = "25"
    # age_text + 5   <-- This crashes with TypeError!

    age = int(age_text)
    print(type(age) , type(age_text))

    # Convert text to an integer using int():
    age_text = int(age_text)
    print(type(age) , type(age_text))

    print("Age next year:", age_text + 1)          # 26

    # Convert text to a decimal number using float():
    price_text = "19.99"
    price = int(float(price_text))
    print(type(price))
    print("Double price:", price * 2)         # 39.98

    # ---------------------------------------------------------
    # 2. CONVERTING BETWEEN int, float, AND str
    # ---------------------------------------------------------
    # float -> int (truncates everything after the decimal point):
    print("int(3.99):", int(3.99))            # 3
    print("int(-3.99):", int(-3.99))          # -3

    # int -> float:
    print("float(7):", float(7))              # 7.0

    # int / float -> str (useful when joining numbers with text using `+`):
    score = 100
    message = "Your score is " + str(score)
    print(message)

    # Note: int("3.14") fails because "3.14" has a dot. Convert to float first:
    print("int(float('3.14')):", int(float("3.14")))  # 3

    # ---------------------------------------------------------
    # 3. THE `None` TYPE (Representing "Nothing")
    # ---------------------------------------------------------
    # None is a special value meaning "no value assigned yet" or "empty".
    winner = None
    print("Winner:", winner, "| Type:", type(winner))  # None | <class 'NoneType'>

    # ---------------------------------------------------------
    # 4. BOOLEAN CONVERSION (Truthy vs. Falsy Values)
    # ---------------------------------------------------------
    # bool() turns any value into True or False.
    # Rule of thumb: "Empty or zero" is False; everything else is True.
    print("bool(0):", bool(0))                # False
    print("bool(0.0):", bool(0.0))            # False
    print("bool(''):", bool(""))              # False (empty string)
    print("bool(None):", bool(None))          # False

    print("bool(42):", bool(42))              # True
    print("bool(-1):", bool(-1))              # True
    print("bool('hello'):", bool("hello"))    # True
    print("bool(' '):", bool(" "))            # True (a space is still 1 character!)

    # ---------------------------------------------------------
    # 5. NUMBER BASE CONVERSIONS (Binary, Octal, Hex)
    # ---------------------------------------------------------
    # Convert an integer into base-2, base-8, or base-16 strings:
    num = 42
    print("Binary (bin):", bin(num))          # '0b101010'
    print("Octal (oct):", oct(num))           # '0o52'
    print("Hexadecimal (hex):", hex(num))     # '0x2a' i.e 0-9 and a-f (10-15)

    # Convert a string from ANY base (2 to 36) back to base-10 int:
    print("Binary '101010' -> int:", int("101010", 2))  # 42
    print("Hex '2a' -> int:", int("2a", 16))            # 42

    # =========================================================
    # DEEP DIVE (Optional — C++ & Internals Comparison)
    # =========================================================
    # 1. Arbitrary Precision `int`: Unlike C++ (`int` = 32-bit, `long long` = 64-bit),
    #    Python integers have NO fixed bit width—they grow dynamically to hold
    #    1000+ digit numbers without overflowing. (Tradeoff: big-int math slows down
    #    from O(1) to O(k^2) where k is number of 30-bit limbs.)
    # 2. `None` vs `nullptr`: `None` is a singleton object (`NoneType`). Always check
    #    for None using `x is None` or `x is not None` rather than `x == None`.
    # 3. `bool` is a subclass of `int`: `True == 1` and `False == 0` are both True,
    #    so `True + True == 2` works (handy for counting conditions in CP).


if __name__ == "__main__":
    solve()
