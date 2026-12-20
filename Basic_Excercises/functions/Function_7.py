"""
FUNCTION 7: The Call Stack & Evaluation Order (Bridge Before Recursion)
Stage 3 — Modular Design (No Recursion, No Data Structures Yet)

What This File Covers:
- How Python pauses a function, jumps into another function, and resumes right where it left off
- The Call Stack mental model (a stack of plates / bookmarks)
- Chained nested calls: `square(double(add_one(n)))`
- Eager argument evaluation: `print(a, helper(a), a)` MUST finish `helper(a)` BEFORE printing!
  (Teach this HERE so recursive `print(a, f(a - 1), a)` in Function 11 won't feel like magic.)

Mental Model (The Stack of Plates):
- Imagine putting a plate on a table every time a function starts, and taking the TOP plate
  off when it returns.
- `level_1` starts (plate 1) -> pauses to call `level_2` (plate 2) -> pauses to call `level_3` (plate 3).
- `level_3` MUST finish first before `level_2` can continue, and `level_2` MUST finish before
  `level_1` can continue. Last In, First Out (LIFO).

Common Traps:
1. Thinking `print("Left:", helper(3), "Right:")` prints `"Left:"` first, then runs `helper(3)`.
   Wrong! `print` is just a function — Python evaluates ALL arguments first, then calls `print`.
2. Reading `square(double(add_one(3)))` left-to-right instead of inside-out.

Expected Input.txt:
3
"""

import sys
from pathlib import Path

for parent in Path(__file__).resolve().parents:
    if (parent / "Input.txt").exists():
        sys.stdin = open(parent / "Input.txt", "r")
        sys.stdout = open(parent / "Output.txt", "w")
        break

input = sys.stdin.readline


# --- APPROACH 1 (Easy): Three separate functions pausing and resuming ---
def level_3():
    print("    -> Inside level_3 (top of the stack)")


def level_2():
    print("  -> Start level_2 (pausing to call level_3)")
    level_3()
    print("  <- Resume level_2 (level_3 finished!)")


def level_1():
    print("-> Start level_1 (pausing to call level_2)")
    level_2()
    print("<- Resume level_1 (level_2 finished!)")


# --- APPROACH 2 (Easy-Med): Chained calls with `return` (inside-out evaluation) ---
def add_one(x):
    return x + 1


def double(x):
    return x * 2


def square(x):
    return x * x


def approach_2_chained(n):
    # Step-by-step version (easier for beginners to read):
    s1 = add_one(n)   # 3 + 1 = 4
    s2 = double(s1)   # 4 * 2 = 8
    s3 = square(s2)   # 8 * 8 = 64
    print("Step-by-step:", s3)

    # Nested version — Python evaluates the INNERMOST parentheses first:
    # add_one(3) -> 4, then double(4) -> 8, then square(8) -> 64.
    print("Nested call :", square(double(add_one(n))))


# --- APPROACH 3 (Crucial!): Eager argument evaluation inside `print()` ---
def helper(x):
    print(f"  [helper({x}) is running right now]")
    return x * 10


def approach_3_eager_eval(n):
    # Python CANNOT print "Left:" until `helper(n)` finishes and returns a value!
    # So `[helper(3) is running right now]` prints ABOVE the final line.
    print("Left:", n, "| Middle:", helper(n), "| Right:", n)


# --- APPROACH 4 (Medium): Proving arguments are evaluated LEFT to RIGHT ---
def grab(label, value):
    print(f"  evaluating {label} -> {value}")
    return value


def approach_4_left_to_right():
    # Every argument finishes left-to-right BEFORE `print` outputs the combined line.
    print("Result:", grab("first", 10) + grab("second", 20), grab("third", 30))


# --- BONUS VARIANTS ---

# Variant 1: Reusing a tiny `max_of_two` helper to build `max_of_three`
def max_of_two(a, b):
    return a if a >= b else b


def max_of_three(a, b, c):
    # First finds max of `a` and `b`, then compares that winner with `c`.
    return max_of_two(max_of_two(a, b), c)


def variant_1_max_of_three(n):
    print(f"max({n}, {n + 5}, {n + 2}) =", max_of_three(n, n + 5, n + 2))


# Variant 2: A tiny string-cleaning pipeline (function A -> function B -> function C)
def trim_edges(text):
    return text.strip()


def normalize_case(text):
    return text.lower()


def add_greeting(text):
    return f"welcome, {text}!"


def variant_2_pipeline():
    raw = "   SREE   "
    cleaned = add_greeting(normalize_case(trim_edges(raw)))
    print(f"Raw: '{raw}' -> Cleaned: '{cleaned}'")


# Variant 3: Tracing a `return` value climbing back down the stack
def inner_step(x):
    print(f"  inner_step got {x}, returning {x * 2}")
    return x * 2


def middle_step(x):
    print(f" middle_step got {x}, calling inner_step({x + 1})")
    res = inner_step(x + 1)
    print(f" middle_step received {res}, returning {res + 5}")
    return res + 5


def variant_3_return_climb(n):
    final = middle_step(n)
    print("caller received:", final)


def solve():
    n = int(input())
    print("=== Approach 1: call stack (level 1 -> 2 -> 3) ==="); level_1()
    print("=== Approach 2: chained calls ==="); approach_2_chained(n)
    print("=== Approach 3: eager eval in print ==="); approach_3_eager_eval(n)
    print("=== Approach 4: left-to-right eval ==="); approach_4_left_to_right()
    print("=== Variant 1: max_of_three ==="); variant_1_max_of_three(n)
    print("=== Variant 2: string pipeline ==="); variant_2_pipeline()
    print("=== Variant 3: return value climbing back ==="); variant_3_return_climb(n)


if __name__ == "__main__":
    solve()
