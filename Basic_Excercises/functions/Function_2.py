"""
FUNCTION 2: Parameters, Arguments & Multiple Returns
Stage 1 — Function Basics (No Data Structures Yet)

What This File Covers:
- Parameter (slot in `def`) vs Argument (actual value passed during the call)
- Returning multiple values separated by commas and unpacking them cleanly
- Ignoring an unwanted returned value using `_`
- Operator precedence, `=` vs `==`, `//` (floor division), and `%` (modulo)

Mental Model:
- Technically a Python function returns ONE bundled package (called a `tuple` — we will
  study it properly later in Data Structures).
- Putting commas after `return` packs values together; writing matching variable names
  on the left side of `=` unpacks them right back out in the exact same order.

Common Traps:
1. Unpacking mismatch: `a, p = rect_stats(4, 3)` crashes if the function returns 3 values
   (`ValueError: too many values to unpack`).
2. Forgetting parentheses in `2 * (length + width)`: `*` runs before `+`, so
   `2 * length + width` gives the wrong answer.
3. Writing `if length == width: is_square = True else: is_square = False` instead of
   just `is_square = (length == width)`.

Expected Input.txt:
4 3
"""

import sys
from pathlib import Path

for parent in Path(__file__).resolve().parents:
    if (parent / "Input.txt").exists():
        sys.stdin = open(parent / "Input.txt", "r")
        sys.stdout = open(parent / "Output.txt", "w")
        break

input = sys.stdin.readline


# --- APPROACH 1 (Easy): Separate single-return functions ---
# Simple, but the caller has to call 3 functions when they want all 3 facts.
def rect_area(length, width):
    return length * width


def rect_perimeter(length, width):
    return 2 * (length + width)  # Parentheses force addition before multiplication


def rect_is_square(length, width):
    return length == width  # `==` compares and directly evaluates to True or False


def approach_1_separate(length, width):
    a = rect_area(length, width)
    p = rect_perimeter(length, width)
    sq = rect_is_square(length, width)
    print(f"Area={a}, Perimeter={p}, Square={sq}")


# --- APPROACH 2 (Better): One function returning multiple values ---
# `length` and `width` are PARAMETERS (placeholders waiting for values).
def rect_stats(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    is_square = (length == width)
    return area, perimeter, is_square  # Commas pack all 3 values together


def approach_2_multiple_return(length, width):
    # `length` and `width` passed here are ARGUMENTS (actual values).
    # Unpacking assigns 1st -> `a`, 2nd -> `p`, 3rd -> `sq`.
    a, p, sq = rect_stats(length, width)
    print(f"Area={a}, Perimeter={p}, Square={sq}")


# --- APPROACH 3 (Clean): Ignoring values you don't need with `_` ---
# `_` is a normal variable name by Python's rules, used by convention to mean "skip this".
def approach_3_ignore_unused(length, width):
    only_area, _, is_sq = rect_stats(length, width)
    print(f"Only area={only_area}, Square={is_sq}")


# --- BONUS VARIANTS ---

# Variant 1: Division info (floor quotient + remainder), including negative numbers
def div_info(a, b):
    if b == 0:
        return None, None  # Guard against ZeroDivisionError
    quotient = a // b  # Floor division: always rounds DOWN toward -infinity
    remainder = a % b  # Modulo: satisfies `a == (a // b) * b + (a % b)`
    return quotient, remainder


def variant_1_div_info(a, b):
    q1, r1 = div_info(a, b)
    print(f"{a} // {b} = {q1}, {a} % {b} = {r1}")

    # Negative dividend check: e.g. -4 // 3 = -2 (not -1!), -4 % 3 = 2
    q2, r2 = div_info(-a, b)
    print(f"{-a} // {b} = {q2}, {-a} % {b} = {r2}")


# Variant 2: Swapping two values cleanly via return
def swap_values(a, b):
    return b, a


def variant_2_swap(a, b):
    x, y = swap_values(a, b)
    print(f"Before: ({a}, {b}) -> After: ({x}, {y})")


# Variant 3: Circle stats with floating-point rounding
def circle_stats(radius):
    pi = 3.14159
    area = round(pi * radius * radius, 2)  # `round(val, 2)` keeps 2 decimal places
    circumference = round(2 * pi * radius, 2)
    return area, circumference


def variant_3_circle(radius):
    area, circ = circle_stats(radius)
    print(f"Radius={radius} -> Area={area}, Circumference={circ}")


def solve():
    # `input().split()` splits "4 3" on whitespace; `map(int, ...)` converts each to `int`.
    length, width = map(int, input().split())
    print("=== Approach 1: separate functions ==="); approach_1_separate(length, width)
    print("=== Approach 2: multiple return ==="); approach_2_multiple_return(length, width)
    print("=== Approach 3: ignore unused with _ ==="); approach_3_ignore_unused(length, width)
    print("=== Variant 1: div_info (pos & neg) ==="); variant_1_div_info(length, width)
    print("=== Variant 2: swap values ==="); variant_2_swap(length, width)
    print("=== Variant 3: circle stats ==="); variant_3_circle(length)


if __name__ == "__main__":
    solve()
