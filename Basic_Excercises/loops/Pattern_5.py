"""
PATTERN 5: Left-Aligned Inverted Triangle
Stage 2 — Dependent Inner Loops (Shrinking Bounds)

Sample Output (N = 4):
****
***
**
*

Row Table (0-indexed `i`):
  i | stars
  0 | 4   (n - 0)
  1 | 3   (n - 1)
  2 | 2   (n - 2)
  3 | 1   (n - 3)

Why This Logic?
Two ways to shrink a loop:
1. Keep `i` going UP (0..n-1) and shrink the inner formula (`n - i`).
2. Run `i` going DOWN (n..1) and reuse a simple inner loop (`range(i)`).

Common Trap:
`range(n, 0, -1)` stops at `1` (NOT `0`). Use `range(n, -1, -1)` if you need `0`.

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


# Approach 1 (Easy): Outer goes UP, inner bound shrinks (`n - i`)
def approach_1_shrinking_inner(n):
    for i in range(n):
        for j in range(n - i):
            print("*", end="")
        print()


# Approach 2 (Easy-Med): Outer goes DOWN via negative step `range(n, 0, -1)`
def approach_2_reverse_outer(n):
    for stars in range(n, 0, -1):
        for _ in range(stars):
            print("*", end="")
        print()


# Approach 3 (Medium): Nested `while` loop counting down
def approach_3_while_countdown(n):
    stars = n
    while stars > 0:
        j = 0
        while j < stars:
            print("*", end="")
            j += 1
        print()
        stars -= 1


# Approach 4 (Hard/Coordinate): Full N x N grid filtered by anti-diagonal `i + j < n`
def approach_4_coordinate_grid(n):
    for i in range(n):
        for j in range(n):
            if i + j < n:
                print("*", end="")
        print()


# Approach 5 (Pythonic): Single reverse loop + string multiplication
def approach_5_pythonic(n):
    for stars in range(n, 0, -1):
        print("*" * stars)


# --- BONUS NUMBER VARIANTS ---

# Variant 1: 1 2 3 4 / 1 2 3 / 1 2 / 1
def variant_1_shrinking_asc(n):
    for length in range(n, 0, -1):
        for j in range(1, length + 1):
            print(j, end=" ")
        print()


# Variant 2: 4 3 2 1 / 3 2 1 / 2 1 / 1
def variant_2_shrinking_desc(n):
    for start in range(n, 0, -1):
        for j in range(start, 0, -1):
            print(j, end=" ")
        print()


# Variant 3 (Challenge): Reverse Floyd's triangle (10 9 8 7 / 6 5 4 / 3 2 / 1)
# Uses Gauss's formula `n * (n + 1) // 2` to compute the starting number.
def variant_3_reverse_floyd(n):
    val = n * (n + 1) // 2
    width = len(str(val))
    for i in range(n):
        for _ in range(n - i):
            print(f"{val:>{width}}", end=" ")
            val -= 1
        print()


def solve():
    n = int(input())
    print("=== Approach 1: shrinking inner ==="); approach_1_shrinking_inner(n)
    print("=== Approach 2: reverse outer ==="); approach_2_reverse_outer(n)
    print("=== Approach 3: while countdown ==="); approach_3_while_countdown(n)
    print("=== Approach 4: coordinate grid ==="); approach_4_coordinate_grid(n)
    print("=== Approach 5: pythonic ==="); approach_5_pythonic(n)
    print("=== Variant 1: shrinking asc ==="); variant_1_shrinking_asc(n)
    print("=== Variant 2: shrinking desc ==="); variant_2_shrinking_desc(n)
    print("=== Variant 3: reverse Floyd ==="); variant_3_reverse_floyd(n)


if __name__ == "__main__":
    solve()
