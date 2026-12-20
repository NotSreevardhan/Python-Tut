"""
FUNCTION 4: Default & Keyword Arguments
Stage 2 — Function Basics (No Data Structures Yet)

What This File Covers:
- Giving parameters default values so callers can omit them
- Passing arguments by name (keyword arguments) to skip middle args or reorder them
- Clamping negative values with `if` vs `max(0, ...)`
- Mixing `int` and `float` arithmetic, plus `round()`

Mental Model:
- Required parameters (no `=`) MUST come first; optional parameters (with `=`) come after.
- When calling a function, positional arguments MUST come before keyword arguments.
- Using a keyword like `discount=20` lets you skip `tax_rate` without rewriting `0.18`.

Common Traps:
1. Writing `def f(tax_rate=0.18, price):` -> `SyntaxError` (default before required).
2. Writing `final_price(discount=20, 100)` -> `SyntaxError` (keyword before positional).
3. NOTE FOR LATER: Once we learn lists/dicts in Data Structures, never write `cart=[]`
   as a default value (we will cover the mutable default trap there).

Expected Input.txt:
100
"""

import sys
from pathlib import Path

for parent in Path(__file__).resolve().parents:
    if (parent / "Input.txt").exists():
        sys.stdin = open(parent / "Input.txt", "r")
        sys.stdout = open(parent / "Output.txt", "w")
        break

input = sys.stdin.readline


# Approach 1 (Easy / Rigid): No defaults — caller must ALWAYS pass all 3 values
def price_rigid(price, tax_rate, discount):
    after_discount = price - discount
    if after_discount < 0:
        after_discount = 0  # Clamp: a huge coupon shouldn't make the bill negative
    total = after_discount + (after_discount * tax_rate)  # int * float -> float
    return round(total, 2)


# Approach 2 (Better): Add defaults so `tax_rate` and `discount` become optional
def final_price(price, tax_rate=0.18, discount=0):
    after_discount = price - discount
    if after_discount < 0:
        after_discount = 0
    total = after_discount + (after_discount * tax_rate)
    return round(total, 2)


# Approach 3 (Compact): Same logic, replacing the 2-line `if` clamp with `max(0, ...)`
def final_price_compact(price, tax_rate=0.18, discount=0):
    after_discount = max(0, price - discount)
    return round(after_discount * (1 + tax_rate), 2)


# --- BONUS VARIANTS ---

# Variant 1: `power(base, exp=2)` built using a `for` loop (no `**`)
def power(base, exp=2):
    result = 1  # Multiplication identity is 1 (NOT 0, otherwise 0 * base = 0 forever)
    for _ in range(exp):
        result *= base
    return result


def variant_1_power():
    print("power(5)    =", power(5))      # Uses default exp=2 -> 25
    print("power(2, 4) =", power(2, 4))   # 16
    print("power(7, 0) =", power(7, 0))   # Loop runs 0 times -> 1


# Variant 2: Framed text banner with optional border char and padding
def banner(text, char="*", padding=2):
    inner_width = len(text) + (2 * padding)
    border = char * (inner_width + 2)
    spaces = " " * padding
    print(border)
    print(f"{char}{spaces}{text}{spaces}{char}")
    print(border)


def variant_2_banner():
    banner("HELLO")
    banner("PYTHON", char="#", padding=3)
    banner("HI", padding=1)  # Skips `char`, keeping default "*"


# Variant 3: Format seconds into MM:SS or HH:MM:SS using a boolean flag parameter
def format_time(total_seconds, show_hours=False):
    if show_hours:
        hours = total_seconds // 3600
        rem = total_seconds % 3600
        mins = rem // 60
        secs = rem % 60
        # `:02d` formats an integer with a leading zero so it is always at least 2 digits
        return f"{hours:02d}:{mins:02d}:{secs:02d}"
    mins = total_seconds // 60
    secs = total_seconds % 60
    return f"{mins:02d}:{secs:02d}"


def variant_3_time():
    print("125s (default) :", format_time(125))
    print("3665s (default):", format_time(3665))
    print("3665s (hours)  :", format_time(3665, show_hours=True))


def solve():
    price = float(input())
    print("=== Approach 1: rigid (all 3 required) ===")
    print(price_rigid(price, 0.18, 0))

    print("=== Approach 2: defaults & keyword args ===")
    print("Default tax & discount :", final_price(price))
    print("Custom tax (positional):", final_price(price, 0.05))
    print("Skip tax (keyword)     :", final_price(price, discount=20))
    print("Reordered (both named) :", final_price(discount=150, price=price))

    print("=== Approach 3: compact with max() ===")
    print(final_price_compact(price, discount=20))

    print("=== Variant 1: power ==="); variant_1_power()
    print("=== Variant 2: banner ==="); variant_2_banner()
    print("=== Variant 3: format_time ==="); variant_3_time()


if __name__ == "__main__":
    solve()
