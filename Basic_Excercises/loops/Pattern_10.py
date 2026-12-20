"""
PATTERN 10: Right Half-Diamond (Arrowhead)
Stage 3 — Multi-Phase Symmetry & Midpoint Switching

Sample Output (N = 4):
*
**
***
****
***
**
*

Row Table (1-indexed `i`, total rows = 2*N - 1 = 7):
  i | stars | Formula
  1 | 1     | i            (growing phase: i <= 4)
  2 | 2     | i
  3 | 3     | i
  4 | 4     | i  <-- PEAK (do NOT print twice!)
  5 | 3     | 2*n - i      (shrinking phase: i > 4)
  6 | 2     | 2*n - i
  7 | 1     | 2*n - i

Why This Logic?
This is the gateway to diamonds, hourglasses, and butterflies.
Notice the 4 distinct ways to handle a direction flip:
1. Two separate loops (Pattern 4 + Pattern 5).
2. One loop + `if / else` midpoint check.
3. One loop + a `step` (+1 / -1) state variable (mini state machine!).
4. One loop + a single math expression `n - abs(n - i)` (zero `if`s!).

Common Trap:
Duplicating the peak row (`****` printed twice) -> 2*N rows instead of 2*N - 1.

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


# Approach 1 (Easy): Two separate outer loops (1..n, then n-1..1)
def approach_1_two_phases(n):
    for i in range(1, n + 1):
        for _ in range(i):
            print("*", end="")
        print()
    for i in range(n - 1, 0, -1):  # Start at n - 1 to avoid duplicating peak
        for _ in range(i):
            print("*", end="")
        print()


# Approach 2 (Easy-Med): Single outer loop with `if / else` direction switch
def approach_2_single_loop_if(n):
    for i in range(1, 2 * n):
        stars = i if i <= n else 2 * n - i
        for _ in range(stars):
            print("*", end="")
        print()


# Approach 3 (Medium): State machine using `step` (+1 going up, -1 going down)
def approach_3_direction_state(n):
    stars = 1
    step = 1
    for _ in range(2 * n - 1):
        print("*" * stars)
        if stars == n:
            step = -1
        stars += step


# Approach 4 (Hard/Math): Zero `if` statements via `n - abs(n - i)` (or `min(i, 2*n - i)`)
def approach_4_abs_formula(n):
    for i in range(1, 2 * n):
        stars = n - abs(n - i)
        print("*" * stars)


# --- BONUS NUMBER & SHAPE VARIANTS ---

# Variant 1: Row-count numbers -> 1 / 22 / 333 / 4444 / 333 / 22 / 1
def variant_1_row_numbers(n):
    for i in range(1, 2 * n):
        stars = n - abs(n - i)
        print(str(stars) * stars)


# Variant 2: Ascending-per-row -> 1 / 12 / 123 / 1234 / 123 / 12 / 1
def variant_2_ascending(n):
    for i in range(1, 2 * n):
        stars = n - abs(n - i)
        for j in range(1, stars + 1):
            print(j, end="")
        print()


# Variant 3: Peak-downward -> 1 / 21 / 321 / 4321 / 321 / 21 / 1
def variant_3_descending(n):
    for i in range(1, 2 * n):
        stars = n - abs(n - i)
        for j in range(stars, 0, -1):
            print(j, end="")
        print()


# Variant 4 (Capstone): Left-pointing arrowhead (combines Patterns 6, 7, and 10)
def variant_4_left_arrowhead(n):
    for i in range(1, 2 * n):
        stars = n - abs(n - i)
        spaces = n - stars  # Also equals `abs(n - i)`
        print(" " * spaces + "*" * stars)


def solve():
    n = int(input())
    print("=== Approach 1: two phases ==="); approach_1_two_phases(n)
    print("=== Approach 2: single loop if ==="); approach_2_single_loop_if(n)
    print("=== Approach 3: direction state ==="); approach_3_direction_state(n)
    print("=== Approach 4: abs formula ==="); approach_4_abs_formula(n)
    print("=== Variant 1: row numbers ==="); variant_1_row_numbers(n)
    print("=== Variant 2: ascending ==="); variant_2_ascending(n)
    print("=== Variant 3: descending ==="); variant_3_descending(n)
    print("=== Variant 4: left arrowhead ==="); variant_4_left_arrowhead(n)


if __name__ == "__main__":
    solve()
