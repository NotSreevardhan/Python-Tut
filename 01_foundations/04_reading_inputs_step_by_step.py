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
    CHAPTER 1.4: Reading Every Kind of Input (Beginner -> Competitive Programming)
    GOAL: Parse single numbers, multiple values on one line, lists, and grids.
    PREREQUISITES: Chapters 1.1 - 1.3 (type casting, strings, strip).
    """

    # ---------------------------------------------------------
    # PATTERN 1: Single Integer on One Line
    # Input example:
    #   42
    # ---------------------------------------------------------
    # n = int(input())

    # ---------------------------------------------------------
    # PATTERN 2: Two or Three Space-Separated Integers on One Line
    # Input example:
    #   10 20
    # ---------------------------------------------------------
    # Step-by-step breakdown of how `map(int, input().split())` works:
    #   1. input()          -> reads "10 20" (one string)
    #   2. .split()         -> splits on whitespace into ["10", "20"] (list of strings)
    #   3. map(int, ...)    -> applies int() to each string lazily
    #   4. a, b = ...       -> unpacks the two integers into `a` and `b`
    sample_line = "10 20"
    a, b = map(int, sample_line.split())
    print("Pattern 2 (a, b):", a, b, "| Sum:", a + b)

    # ---------------------------------------------------------
    # PATTERN 3: A Whole Line of Integers Into a List (Array)
    # Input example:
    #   5 12 7 3 9
    # ---------------------------------------------------------
    # Wrap map(int, ...) inside list(...) to collect all numbers into a list:
    sample_array_line = "5 12 7 3 9"
    arr = list(map(int, sample_array_line.split()))
    print("Pattern 3 (arr):", arr, "| First:", arr[0], "| Length:", len(arr))

    # ---------------------------------------------------------
    # PATTERN 4: A Single String (Word) Without Trailing Newline
    # Input example:
    #   localization
    # ---------------------------------------------------------
    # Always call .strip() so trailing '\n' or '\r' characters don't sneak in!
    sample_word = "  localization\n"
    word = sample_word.strip()
    print("Pattern 4 (word):", word, "| Length:", len(word))

    # ---------------------------------------------------------
    # PATTERN 5: Mixed Types on One Line (e.g., Name and Age)
    # Input example:
    #   Alice 21
    # ---------------------------------------------------------
    mixed_line = "Alice 21"
    name_str, age_str = mixed_line.split()
    age = int(age_str)
    print(f"Pattern 5: {name_str} is {age} years old.")

    # =========================================================
    # DEEP DIVE (Competitive Programming Fast I/O)
    # =========================================================
    # 1. Why `input()` is slow in CP:
    #    Built-in `input()` strips newlines and handles prompt flushing on every call.
    #    For N = 200,000 lines, `input()` alone can take ~0.4s-0.8s (causing TLE).
    #
    # 2. Fast Line-by-Line I/O (Drop-in replacement):
    #    Put `input = sys.stdin.readline` at the top of `solve()`.
    #    - `int(input())` works identically (int() ignores trailing '\n').
    #    - `map(int, input().split())` works identically (.split() ignores '\n').
    #    - IMPORTANT: For reading a string, ALWAYS write `input().strip()`,
    #      because `sys.stdin.readline()` keeps the trailing '\n'!
    #
    # 3. Ultra-Fast Token-Based I/O (Reads entire input at once):
    #    tokens = sys.stdin.read().split()
    #    it = iter(tokens)
    #    n = int(next(it))
    #    arr = [int(next(it)) for _ in range(n)]
    #    This handles arbitrary line breaks/spaces across any input file in C-speed.


if __name__ == "__main__":
    solve()
