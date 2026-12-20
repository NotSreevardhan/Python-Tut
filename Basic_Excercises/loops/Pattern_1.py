"""
PATTERN 1: Single Row & Single Column
Stage 1 — Loop Mechanics (Independent Loops)

Sample Output (N = 4):
Row:
****

Column:
*
*
*
*

Mental Model:
- print("*", end="") stays on the SAME line (no invisible '\n' at the end).
- print("*")         prints '*' AND hits Enter ('\n').
- print()            just hits Enter to move the cursor to the next line.

Why This Logic?
Every 2D pattern is just a sequence of horizontal prints followed by Enter.
Master `end` and `sep` here before adding a second loop.

Common Traps:
1. Forgetting a bare `print()` after a row loop -> next output glues onto the same line.
2. In a `while` loop, forgetting `i += 1` -> infinite loop.

Expected Input.txt:
4
"""

import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")

input = sys.stdin.readline


# Approach 1 (Easy): Standard `for` loop — shows `end=""` vs default `end="\n"`
def approach_1_for(n):
    for _ in range(n):
        print("*", end="")
    print()  # Flush cursor to next line

    for _ in range(n):
        print("*")


# Approach 2 (Easy-Med): `while` loop — makes loop state (init, check, update) explicit
def approach_2_while(n):
    i = 0
    while i < n:
        print("*", end="")
        i += 1
    print()

    i = 0
    while i < n:
        print("*")
        i += 1


# Approach 3 (Medium): Single `for` loop with `if` checking last element
# Useful when you want NO trailing space after the final item (e.g., "* * * *")
def approach_3_no_trailing_space(n):
    for i in range(n):
        if i == n - 1:
            print("*")
        else:
            print("*", end=" ")


# Approach 4 (Hard/Pythonic): String repetition & `join` (O(N) buffered output, avoids N print calls)
def approach_4_pythonic(n):
    print("*" * n)
    print("\n".join(["*"] * n))


# --- BONUS NUMBER VARIANTS ---

# Variant 1: Odd numbers in a row (step = 2) + countdown column (step = -1)
def variant_1_stepped_and_countdown(n):
    for val in range(1, 2 * n, 2):
        print(val, end=" ")
    print()

    for val in range(n, 0, -1):
        print(val)


# Variant 2: Alternating symbols using parity (i % 2) -> "* - * -"
def variant_2_alternating(n):
    for i in range(n):
        print("*" if i % 2 == 0 else "-", end=" ")
    print()


# Variant 3: Prefix / running sum across a single loop -> "1 3 6 10"
# Teaches maintaining a state variable (`total`) outside the loop.
def variant_3_running_sum(n):
    total = 0
    for i in range(1, n + 1):
        total += i
        print(total, end=" ")
    print()


def solve():
    n = int(input())
    print("=== Approach 1: for ==="); approach_1_for(n)
    print("=== Approach 2: while ==="); approach_2_while(n)
    print("=== Approach 3: no trailing space ==="); approach_3_no_trailing_space(n)
    print("=== Approach 4: pythonic ==="); approach_4_pythonic(n)
    print("=== Variant 1: stepped & countdown ==="); variant_1_stepped_and_countdown(n)
    print("=== Variant 2: alternating ==="); variant_2_alternating(n)
    print("=== Variant 3: running sum ==="); variant_3_running_sum(n)


if __name__ == "__main__":
    solve()
