"""
PATTERN 9: Inverted Centered Pyramid
Stage 3 — Linear Formulas & Symmetry

Sample Output (N = 4):
*******
 *****
  ***
   *

Row Table (0-indexed `i`):
  i | spaces | stars
  0 | 0      | 7   (2*(4 - 0) - 1)
  1 | 1      | 5   (2*(4 - 1) - 1)
  2 | 2      | 3   (2*(4 - 2) - 1)
  3 | 3      | 1   (2*(4 - 3) - 1)
  Formula: spaces = i, stars = 2*(n - i) - 1

Why This Logic?
Two ways to invert ANY symmetric pattern:
1. Derive fresh downward formulas (`i` and `2*(n - i) - 1`).
2. Keep Pattern 8's exact body and ONLY flip the outer loop to `range(n - 1, -1, -1)`.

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


# Approach 1 (Easy): Outer goes UP, formulas shrink
def approach_1_two_inner_loops(n):
    for i in range(n):
        for _ in range(i):
            print(" ", end="")
        for _ in range(2 * (n - i) - 1):
            print("*", end="")
        print()


# Approach 2 (Easy-Med): Reuse Pattern 8 verbatim by flipping ONLY the outer loop!
def approach_2_reverse_outer(n):
    for i in range(n - 1, -1, -1):
        for _ in range(n - 1 - i):
            print(" ", end="")
        for _ in range(2 * i + 1):
            print("*", end="")
        print()


# Approach 3 (Medium): `while` loop updating `spaces += 1`, `stars -= 2`
def approach_3_while_incremental(n):
    spaces = 0
    stars = 2 * n - 1
    while stars > 0:
        s = 0
        while s < spaces:
            print(" ", end="")
            s += 1
        k = 0
        while k < stars:
            print("*", end="")
            k += 1
        print()
        spaces += 1
        stars -= 2


# Approach 4 (Hard/Coordinate): Distance from center `mid` <= remaining height `n - 1 - i`
def approach_4_coordinate_abs(n):
    width = 2 * n - 1
    mid = n - 1
    for i in range(n):
        for j in range(width):
            print("*" if abs(j - mid) <= n - 1 - i else " ", end="")
        print()


# Approach 5 (Pythonic): `.center(width)` with reversed star count
def approach_5_pythonic(n):
    width = 2 * n - 1
    for stars in range(width, 0, -2):
        print(("*" * stars).center(width))


# --- BONUS NUMBER VARIANTS ---

# Variant 1: Inverted row numbers -> 4444444 /  33333 /   222 /    1
def variant_1_row_numbers(n):
    for i in range(n, 0, -1):
        print(" " * (n - i) + str(i) * (2 * i - 1))


# Variant 2: Inverted palindromic pyramid -> 1234321 /  12321 /   121 /    1
def variant_2_inverted_palindrome(n):
    width = 2 * n - 1
    mid = n - 1
    for i in range(n):
        radius = n - 1 - i
        for j in range(width):
            dist = abs(j - mid)
            print(radius + 1 - dist if dist <= radius else " ", end="")
        print()


# Variant 3 (Challenge): Inverted valley -> 4321234 /  32123 /   212 /    1
# Notice: the value at every valid cell is simply `abs(j - mid) + 1`!
def variant_3_inverted_valley(n):
    width = 2 * n - 1
    mid = n - 1
    for i in range(n):
        radius = n - 1 - i
        for j in range(width):
            dist = abs(j - mid)
            print(dist + 1 if dist <= radius else " ", end="")
        print()


def solve():
    n = int(input())
    print("=== Approach 1: two inner loops ==="); approach_1_two_inner_loops(n)
    print("=== Approach 2: reverse outer ==="); approach_2_reverse_outer(n)
    print("=== Approach 3: while incremental ==="); approach_3_while_incremental(n)
    print("=== Approach 4: coordinate abs ==="); approach_4_coordinate_abs(n)
    print("=== Approach 5: pythonic ==="); approach_5_pythonic(n)
    print("=== Variant 1: row numbers ==="); variant_1_row_numbers(n)
    print("=== Variant 2: inverted palindrome ==="); variant_2_inverted_palindrome(n)
    print("=== Variant 3: inverted valley ==="); variant_3_inverted_valley(n)


if __name__ == "__main__":
    solve()
