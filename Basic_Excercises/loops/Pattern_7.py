"""
PATTERN 7: Right-Aligned Inverted Triangle
Stage 2 — Two Sequential Inner Loops (Opposite Directions)

Sample Output (N = 4):
****
 ***
  **
   *

Row Table (0-indexed `i`):
  i | spaces | stars
  0 | 0      | 4
  1 | 1      | 3
  2 | 2      | 2
  3 | 3      | 1
  Formula: spaces = i, stars = n - i

Why This Logic?
Compare with Pattern 6:
- Pattern 6: spaces shrink (`n - 1 - i`), stars grow (`i + 1`).
- Pattern 7: spaces grow (`i`), stars shrink (`n - i`).
In the coordinate grid, it is simply the upper-right triangle (`j >= i`).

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


# Approach 1 (Easy): Two sibling inner `for` loops
def approach_1_two_inner_loops(n):
    for i in range(n):
        for _ in range(i):
            print(" ", end="")
        for _ in range(n - i):
            print("*", end="")
        print()


# Approach 2 (Easy-Med): `while` loop tracking `spaces` and `stars`
def approach_2_while_state(n):
    spaces, stars = 0, n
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
        stars -= 1


# Approach 3 (Medium/Coordinate): Full N x N grid filtered by `j >= i`
def approach_3_coordinate_grid(n):
    for i in range(n):
        for j in range(n):
            print("*" if j >= i else " ", end="")
        print()


# Approach 4 (Hard/Pythonic): Right-aligned f-string
def approach_4_pythonic(n):
    for i in range(n):
        print(f"{'*' * (n - i):>{n}}")


# --- BONUS NUMBER VARIANTS ---

# Variant 1: Right-aligned 1234 /  123 /   12 /    1
def variant_1_restart_at_1(n):
    for i in range(n):
        print(" " * i, end="")
        for j in range(1, n - i + 1):
            print(j, end="")
        print()


# Variant 2: Shifted start -> 1234 /  234 /   34 /    4
# Notice how trivial this is using the coordinate grid `j >= i`!
def variant_2_shifted_start(n):
    for i in range(n):
        for j in range(n):
            print(j + 1 if j >= i else " ", end="")
        print()


# Variant 3: Descending from N each row -> 4321 /  432 /   43 /    4
def variant_3_desc_from_n(n):
    for i in range(n):
        for j in range(n):
            print(n - (j - i) if j >= i else " ", end="")
        print()


def solve():
    n = int(input())
    print("=== Approach 1: two inner loops ==="); approach_1_two_inner_loops(n)
    print("=== Approach 2: while state ==="); approach_2_while_state(n)
    print("=== Approach 3: coordinate grid ==="); approach_3_coordinate_grid(n)
    print("=== Approach 4: pythonic ==="); approach_4_pythonic(n)
    print("=== Variant 1: restart at 1 ==="); variant_1_restart_at_1(n)
    print("=== Variant 2: shifted start ==="); variant_2_shifted_start(n)
    print("=== Variant 3: desc from N ==="); variant_3_desc_from_n(n)


if __name__ == "__main__":
    solve()
