"""
PATTERN 2: Solid N x N Square
Stage 1 — Loop Mechanics (Independent Nested Loops)

Sample Output (N = 4):
****
****
****
****

Mental Model (The Analog Clock):
- Outer loop (`i`) = Hour hand (picks the row: 0, 1, 2, 3).
- Inner loop (`j`) = Minute hand (does a FULL lap 0, 1, 2, 3 for every single row `i`).
- Time complexity: N outer ticks * N inner ticks = O(N^2).

Common Traps:
1. Putting `print()` INSIDE the inner loop -> prints 1 star per line (16 lines).
2. In nested `while` loops, putting `j = 0` OUTSIDE the outer loop -> only prints row 0!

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


# Approach 1 (Easy): Standard nested `for` loops (outer = row, inner = col)
def approach_1_nested_for(n):
    for i in range(n):
        for j in range(n):
            print("*", end="")
        print()


# Approach 2 (Easy-Med): Nested `while` loops — highlights resetting `j = 0` each row
def approach_2_nested_while(n):
    i = 0
    while i < n:
        j = 0  # MUST reset here, otherwise j stays `n` for all remaining rows
        while j < n:
            print("*", end="")
            j += 1
        print()
        i += 1


# Approach 3 (Medium/Pythonic): Single `for` loop using string repetition
def approach_3_single_loop_str(n):
    for _ in range(n):
        print("*" * n)


# Approach 4 (Hard/Flattened): Single loop over N*N cells using modulo (`%`)
# Concept: 1D index `idx` maps to 2D via `row = idx // n`, `col = idx % n`.
def approach_4_flattened_1d(n):
    for idx in range(n * n):
        print("*", end="")
        if (idx + 1) % n == 0:  # End of a row
            print()


# --- BONUS NUMBER VARIANTS ---

# Variant 1: Coordinate grid `(i,j)` — best visual aid to prove how nested loops tick
def variant_1_coordinates(n):
    for i in range(n):
        for j in range(n):
            print(f"({i},{j})", end=" ")
        print()


# Variant 2: Row-number grid vs Col-number grid (shows which variable is frozen)
def variant_2_row_vs_col(n):
    print("-- Row index (i + 1) --")
    for i in range(n):
        for j in range(n):
            print(i + 1, end=" ")
        print()

    print("-- Col index (j + 1) --")
    for i in range(n):
        for j in range(n):
            print(j + 1, end=" ")
        print()


# Variant 3: Continuous grid 1..N^2 (compare persistent counter vs formula `i * n + j + 1`)
def variant_3_continuous_counter(n):
    val = 1
    width = len(str(n * n))
    for i in range(n):
        for j in range(n):
            print(f"{val:>{width}}", end=" ")
            val += 1  # Equivalent formula: `i * n + j + 1`
        print()


def solve():
    n = int(input())
    print("=== Approach 1: nested for ==="); approach_1_nested_for(n)
    print("=== Approach 2: nested while ==="); approach_2_nested_while(n)
    print("=== Approach 3: single loop str ==="); approach_3_single_loop_str(n)
    print("=== Approach 4: flattened 1D ==="); approach_4_flattened_1d(n)
    print("=== Variant 1: coordinates ==="); variant_1_coordinates(n)
    print("=== Variant 2: row vs col ==="); variant_2_row_vs_col(n)
    print("=== Variant 3: continuous 1..N^2 ==="); variant_3_continuous_counter(n)


if __name__ == "__main__":
    solve()
