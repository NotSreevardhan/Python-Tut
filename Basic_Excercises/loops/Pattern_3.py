"""
PATTERN 3: Solid R x C Rectangle
Stage 1 — Loop Mechanics (Decoupled Bounds)

Sample Output (R = 3, C = 5):
*****
*****
*****

Mental Model:
- Outer loop controls HEIGHT (R rows).
- Inner loop controls WIDTH  (C columns).
- Mixing them up transposes the rectangle (5 x 3 instead of 3 x 5).

Why This Logic?
Most 2D grid / matrix problems (R x C) are NOT square.
Always map: `i` -> `0..R-1`, `j` -> `0..C-1`.

Expected Input.txt:
3 5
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


# Approach 1 (Easy): Nested `for` loops with independent bounds `r` and `c`
def approach_1_nested_for(r, c):
    for i in range(r):
        for j in range(c):
            print("*", end="")
        print()


# Approach 2 (Easy-Med): Nested `while` loops
def approach_2_nested_while(r, c):
    i = 0
    while i < r:
        j = 0
        while j < c:
            print("*", end="")
            j += 1
        print()
        i += 1


# Approach 3 (Medium): Flattened 1D loop over R*C cells
# Watch carefully: modulo uses `c` (row width), NOT `r`!
def approach_3_flattened_1d(r, c):
    for idx in range(r * c):
        print("*", end="")
        if (idx + 1) % c == 0:
            print()


# Approach 4 (Hard/Pythonic): Zero explicit loops — build row once, repeat `r` times
def approach_4_pythonic(r, c):
    row = "*" * c
    print("\n".join([row] * r))


# --- BONUS NUMBER VARIANTS ---

# Variant 1: R x C Multiplication Table (uses both `i` and `j` together)
def variant_1_multiplication_grid(r, c):
    width = len(str(r * c))
    for i in range(1, r + 1):
        for j in range(1, c + 1):
            print(f"{i * j:>{width}}", end=" ")
        print()


# Variant 2: Alternating row direction (1..C on even rows, C..1 on odd rows)
# Teaches conditional loop direction inside an outer loop.
def variant_2_alternating_direction(r, c):
    for i in range(r):
        if i % 2 == 0:
            for j in range(1, c + 1):
                print(j, end=" ")
        else:
            for j in range(c, 0, -1):
                print(j, end=" ")
        print()


# Variant 3: Column-major numbering (counts DOWN each column instead of across)
# Example (R=3, C=4):
# 1 4 7 10
# 2 5 8 11
# 3 6 9 12
def variant_3_column_major(r, c):
    width = len(str(r * c))
    for i in range(r):
        for j in range(c):
            print(f"{j * r + i + 1:>{width}}", end=" ")
        print()


def solve():
    r, c = map(int, input().split())
    print("=== Approach 1: nested for ==="); approach_1_nested_for(r, c)
    print("=== Approach 2: nested while ==="); approach_2_nested_while(r, c)
    print("=== Approach 3: flattened 1D ==="); approach_3_flattened_1d(r, c)
    print("=== Approach 4: pythonic ==="); approach_4_pythonic(r, c)
    print("=== Variant 1: multiplication grid ==="); variant_1_multiplication_grid(r, c)
    print("=== Variant 2: alternating direction ==="); variant_2_alternating_direction(r, c)
    print("=== Variant 3: column-major numbering ==="); variant_3_column_major(r, c)


if __name__ == "__main__":
    solve()
