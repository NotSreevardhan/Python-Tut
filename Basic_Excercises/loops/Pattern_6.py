"""
PATTERN 6: Right-Aligned Increasing Triangle
Stage 2 — Two Sequential Inner Loops

Sample Output (N = 4):
   *
  **
 ***
****

Row Table (1-indexed `i`):
  i | spaces | stars | spaces + stars
  1 | 3      | 1     | 4
  2 | 2      | 2     | 4
  3 | 1      | 3     | 4
  4 | 0      | 4     | 4
  Formula: spaces = n - i, stars = i

Why This Logic?
Terminals always print left-to-right. To push stars to the right,
you MUST explicitly print leading spaces first (they are real characters!).
Notice the two inner loops are SIBLINGS (one after another), NOT nested inside each other.

Common Trap:
Nesting the stars loop inside the spaces loop by accidentally indenting it too far.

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


# Approach 1 (Easy): Two sibling inner `for` loops (spaces first, then stars)
def approach_1_two_inner_loops(n):
    for i in range(1, n + 1):
        for _ in range(n - i):
            print(" ", end="")
        for _ in range(i):
            print("*", end="")
        print()


# Approach 2 (Easy-Med): `while` loops tracking `spaces` and `stars` as live state
def approach_2_while_state(n):
    spaces, stars = n - 1, 1
    while stars <= n:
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
        stars += 1


# Approach 3 (Medium/Coordinate): Single N x N loop with `if / else`
# Anti-diagonal starts at `i + j == n - 1`, so print '*' whenever `i + j >= n - 1`.
def approach_3_coordinate_grid(n):
    for i in range(n):
        for j in range(n):
            print("*" if i + j >= n - 1 else " ", end="")
        print()


# Approach 4 (Hard/Pythonic): String concat or built-in right alignment (`:>n`)
def approach_4_pythonic(n):
    for i in range(1, n + 1):
        print(f"{'*' * i:>{n}}")  # Same as " " * (n - i) + "*" * i


# --- BONUS NUMBER VARIANTS ---

# Variant 1: Right-aligned ascending -> "   1 /  12 / 123 / 1234"
def variant_1_right_asc(n):
    for i in range(1, n + 1):
        print(" " * (n - i), end="")
        for j in range(1, i + 1):
            print(j, end="")
        print()


# Variant 2: Right-aligned countdown -> "   1 /  21 / 321 / 4321"
def variant_2_right_desc(n):
    for i in range(1, n + 1):
        print(" " * (n - i), end="")
        for j in range(i, 0, -1):
            print(j, end="")
        print()


# Variant 3: Right-aligned column positions -> "   4 /  34 / 234 / 1234"
def variant_3_right_col_pos(n):
    for i in range(n):
        for j in range(n):
            print(j + 1 if i + j >= n - 1 else " ", end="")
        print()


def solve():
    n = int(input())
    print("=== Approach 1: two inner loops ==="); approach_1_two_inner_loops(n)
    print("=== Approach 2: while state ==="); approach_2_while_state(n)
    print("=== Approach 3: coordinate grid ==="); approach_3_coordinate_grid(n)
    print("=== Approach 4: pythonic ==="); approach_4_pythonic(n)
    print("=== Variant 1: right asc ==="); variant_1_right_asc(n)
    print("=== Variant 2: right desc ==="); variant_2_right_desc(n)
    print("=== Variant 3: right col pos ==="); variant_3_right_col_pos(n)


if __name__ == "__main__":
    solve()
