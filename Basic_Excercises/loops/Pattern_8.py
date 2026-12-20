"""
PATTERN 8: Centered Pyramid
Stage 3 — Linear Formulas & Symmetry

Sample Output (N = 4):
   *
  ***
 *****
*******

Row Table (0-indexed `i`):
  i | spaces | stars
  0 | 3      | 1   (2*0 + 1)
  1 | 2      | 3   (2*1 + 1)
  2 | 1      | 5   (2*2 + 1)
  3 | 0      | 7   (2*3 + 1)
  Formula: spaces = n - 1 - i, stars = 2*i + 1
  Total width = 2*n - 1, center column `mid = n - 1`.

Why This Logic?
Each row grows by 2 stars (1 on the left, 1 on the right), which shifts the
left edge inward by 1 space — keeping the center aligned on column `n - 1`.
We don't need to print trailing spaces on the right unless an OA explicitly asks.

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


# Approach 1 (Easy): Two sibling inner `for` loops using row-table formulas
def approach_1_two_inner_loops(n):
    for i in range(n):
        for _ in range(n - 1 - i):
            print(" ", end="")
        for _ in range(2 * i + 1):
            print("*", end="")
        print()


# Approach 2 (Easy-Med): `while` loop updating `spaces -= 1`, `stars += 2`
# Zero multiplication formulas — great for seeing how state evolves step by step.
def approach_2_while_incremental(n):
    row = 0
    spaces = n - 1
    stars = 1
    while row < n:
        s = 0
        while s < spaces:
            print(" ", end="")
            s += 1
        k = 0
        while k < stars:
            print("*", end="")
            k += 1
        print()
        spaces -= 1
        stars += 2
        row += 1


# Approach 3 (Medium/Coordinate): N x (2N - 1) grid using distance from center `mid`
# Cell `(i, j)` is inside the pyramid iff its horizontal distance from `mid` <= `i`.
def approach_3_coordinate_abs(n):
    width = 2 * n - 1
    mid = n - 1
    for i in range(n):
        for j in range(width):
            print("*" if abs(j - mid) <= i else " ", end="")
        print()


# Approach 4 (Hard/Pythonic): `.center(width)` handles padding automatically
def approach_4_pythonic(n):
    width = 2 * n - 1
    for i in range(n):
        print(("*" * (2 * i + 1)).center(width))


# --- BONUS NUMBER VARIANTS ---

# Variant 1: Spaced pyramid -> "   * /  * * / * * * / * * * *"
# Just reuse Pattern 6, replacing "*" with "* "!
def variant_1_spaced_pyramid(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "* " * i)


# Variant 2: Odd-width counting pyramid -> "   1 /  123 / 12345 / 1234567"
def variant_2_odd_numbers(n):
    for i in range(n):
        print(" " * (n - 1 - i), end="")
        for val in range(1, 2 * i + 2):
            print(val, end="")
        print()


# Variant 3 (Challenge): Palindromic pyramid -> "   1 /  121 / 12321 / 1234321"
# Shown with 3 sequential inner loops (spaces, up, down) AND with 1 `abs()` formula!
def variant_3_palindromic(n):
    print("-- Method A: 3 inner loops --")
    for i in range(1, n + 1):
        for _ in range(n - i):
            print(" ", end="")
        for val in range(1, i + 1):
            print(val, end="")
        for val in range(i - 1, 0, -1):
            print(val, end="")
        print()

    print("-- Method B: distance from center --")
    width = 2 * n - 1
    mid = n - 1
    for i in range(n):
        for j in range(width):
            dist = abs(j - mid)
            print(i + 1 - dist if dist <= i else " ", end="")
        print()


def solve():
    n = int(input())
    print("=== Approach 1: two inner loops ==="); approach_1_two_inner_loops(n)
    print("=== Approach 2: while incremental ==="); approach_2_while_incremental(n)
    print("=== Approach 3: coordinate abs ==="); approach_3_coordinate_abs(n)
    print("=== Approach 4: pythonic ==="); approach_4_pythonic(n)
    print("=== Variant 1: spaced pyramid ==="); variant_1_spaced_pyramid(n)
    print("=== Variant 2: odd numbers ==="); variant_2_odd_numbers(n)
    print("=== Variant 3: palindromic ==="); variant_3_palindromic(n)


if __name__ == "__main__":
    solve()
