"""
PATTERN 4: Left-Aligned Increasing Triangle
Stage 2 — Dependent Inner Loops

Sample Output (N = 4):
*
**
***
****

Row Table (0-indexed `i`):
  i | stars
  0 | 1   (i + 1)
  1 | 2   (i + 1)
  2 | 3   (i + 1)
  3 | 4   (i + 1)

Why This Logic?
For the first time, the inner loop's stopping point DEPENDS on the outer loop (`i`).
Total prints = 1 + 2 + ... + N = N*(N + 1)/2 = O(N^2).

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


# Approach 1 (Easy): Dependent inner bound `range(i + 1)`
def approach_1_nested_for(n):
    for i in range(n):
        for j in range(i + 1):
            print("*", end="")
        print()


# Approach 2 (Easy-Med): Nested `while` loops (inner stops when `j > i`)
def approach_2_nested_while(n):
    i = 0
    while i < n:
        j = 0
        while j <= i:
            print("*", end="")
            j += 1
        print()
        i += 1


# Approach 3 (Medium): Coordinate-grid lens — walk full N x N grid, filter by `j <= i`
# This exact lens unlocks hollow shapes, diagonals, and circles later!
def approach_3_coordinate_grid(n):
    for i in range(n):
        for j in range(n):
            if j <= i:
                print("*", end="")
        print()


# Approach 4 (Hard/Pythonic): Single loop using 1-indexed `range` + string multiplication
def approach_4_pythonic(n):
    for i in range(1, n + 1):
        print("*" * i)


# --- BONUS NUMBER VARIANTS ---

# Variant 1: Classic 1 / 1 2 / 1 2 3 and 1 / 2 2 / 3 3 3
def variant_1_basic_numbers(n):
    print("-- Col value (j) --")
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

    print("-- Row value (i) --")
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(i, end=" ")
        print()


# Variant 2 (Bridge): Multiplication triangle starting at 1 -> 1 / 2 4 / 3 6 9
def variant_2_mult_from_1(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(i * j, end=" ")
        print()


# Variant 3 (Challenge): Shifted multiplication triangle -> 4 / 6 9 / 8 12 16 / 10 15 20 25
# Shows two clean ways: shifting `range(2, ...)` vs using step `range(2*i, i*i + 1, i)`.
def variant_3_shifted_mult_from_2(n):
    print("-- Method A: shifted range(2, ...) --")
    for i in range(2, n + 2):
        for j in range(2, i + 1):
            print(i * j, end=" ")
        print()

    print("-- Method B: stepped range(start, stop, step) --")
    for i in range(2, n + 2):
        for val in range(2 * i, i * i + 1, i):
            print(val, end=" ")
        print()


# Variant 4: Reverse countdown per row -> 1 / 2 1 / 3 2 1 / 4 3 2 1
def variant_4_reverse_row(n):
    for i in range(1, n + 1):
        for j in range(i, 0, -1):
            print(j, end=" ")
        print()


def solve():
    n = int(input())
    print("=== Approach 1: nested for ==="); approach_1_nested_for(n)
    print("=== Approach 2: nested while ==="); approach_2_nested_while(n)
    print("=== Approach 3: coordinate grid ==="); approach_3_coordinate_grid(n)
    print("=== Approach 4: pythonic ==="); approach_4_pythonic(n)
    print("=== Variant 1: basic numbers ==="); variant_1_basic_numbers(n)
    print("=== Variant 2: mult from 1 (bridge) ==="); variant_2_mult_from_1(n)
    print("=== Variant 3: shifted mult from 2 ==="); variant_3_shifted_mult_from_2(n)
    print("=== Variant 4: reverse row ==="); variant_4_reverse_row(n)


if __name__ == "__main__":
    solve()
