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
    CHAPTER 1.4: Reading Basic Inputs (Single Values & Fixed Pairs)
    GOAL: Read text, single numbers, and two values on the same line.
    PREREQUISITES: Chapters 1.1 - 1.3 (type casting, strings, strip).
    NOTE: Reading lists of numbers and multi-line inputs will be covered
          right after we learn Loops (Chapter 2) and Lists (Chapter 4).
    """

    # ---------------------------------------------------------
    # 1. READING A CLEAN WORD OR LINE OF TEXT
    # ---------------------------------------------------------
    # input() reads one line as a string (str).
    # Always attach .strip() so hidden newline characters ('\n') are removed.
    raw_text = "   Hello Python\n"
    clean_text = raw_text.strip()
    print("Clean text:", clean_text)

    # In a real problem, you write:
    # word = input().strip()

    # ---------------------------------------------------------
    # 2. READING ONE INTEGER OR ONE DECIMAL NUMBER
    # ---------------------------------------------------------
    # Wrap input() inside int() or float() to convert the text into a number:
    num_text = "42"
    n = int(num_text)
    print("Number + 8:", n + 8)

    # In a real problem, you write:
    # n = int(input())
    # price = float(input())

    # ---------------------------------------------------------
    # 3. READING TWO VALUES ON THE SAME LINE (.split())
    # ---------------------------------------------------------
    # Often, input gives two numbers separated by a space on one line, e.g.:
    #   10 20
    #
    # Calling .split() breaks the string wherever there is whitespace: returns a list
    line = "10 20"
    a_text, b_text = line.split()   # a_text = "10", b_text = "20"

    # Now convert each piece into an integer:
    a = int(a_text)
    b = int(b_text)
    print("Two numbers:", a, b, "| Sum:", a + b)

    # ---------------------------------------------------------
    # 4. SHORTHAND FOR TWO NUMBERS: map(int, ...)
    # ---------------------------------------------------------
    # Instead of converting a_text and b_text one by one, map(int, ...)
    # automatically applies int() to every piece returned by .split():
    x, y = map(int, "15 25".split())

    print("Shorthand sum:", x + y)

    print(sys.stdin.readline().split())

    # In a real problem, you write:
    # a, b = map(int, input().split())

    # =========================================================
    # DEEP DIVE (Optional — Competitive Programming Note)
    # =========================================================
    # - `input()` is simple and safe for beginners, though slightly slower when
    #   reading hundreds of thousands of lines in competitive programming.
    # - In CP, placing `input = sys.stdin.readline` at the top of `solve()`
    #   makes `int(input())` and `map(int, input().split())` run at C speed.
    # - Remember: `sys.stdin.readline()` keeps the trailing `\n`, so always
    #   use `input().strip()` when reading strings!


if __name__ == "__main__":
    solve()
