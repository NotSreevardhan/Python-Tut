"""
FUNCTION 11: The Mix-Up / Boss Fight (`print` + `return` + Evaluation Order)
Stage 4 — Putting Everything Together (No Data Structures Yet)

What This File Covers:
- Mixing `print()` AND `return` inside the same recursive function (only teach AFTER Functions 7-10!)
- Boss 1: The 3-line puzzle (why `1` and `2` print TWICE in a row for n = 2)
- Boss 2: The 1-line puzzle `print(a, f(a - 1), a)` (eager argument evaluation from Function 7!)
- Boss 3: A twisted version where the returned value is DIFFERENT from `a`
- Boss 4: Combining a `for` loop + recursion + unwinding in one function
- Boss 5: Euclidean GCD (modulo + value-returning recursion)
- Boss 6: Sneak peek at branching recursion (2 calls) using an immutable string (no lists yet!)

HOW TO TEACH THIS FILE:
1. Keep Input.txt = 2 first (then try 3).
2. Show ONLY the raw snippet, ask the student to predict every line on paper, then run it.
3. Immediately compare the raw output against the labeled trace right underneath it.

Quick Cheat Sheet for n = 2:
  Boss 1 raw -> 2, 1, 0, 1, 1, 2, 2
  Boss 2 raw -> "1 0 1", "2 1 2", "2"
  Boss 3 raw -> "1 0 1", "2 20 2", "3"

Expected Input.txt:
2
"""

import sys
from pathlib import Path

for parent in Path(__file__).resolve().parents:
    if (parent / "Input.txt").exists():
        sys.stdin = open(parent / "Input.txt", "r")
        sys.stdout = open(parent / "Output.txt", "w")
        break

input = sys.stdin.readline


# ==============================================================================
# BOSS 1: 3-line mix of `print` and `return`
# Why do `1` and `2` appear twice? Because `f(1)` prints `1` at the end of its
# body, then RETURNS `1` to `f(2)`, which IMMEDIATELY prints that same `1` via
# `print(f(a - 1))`!
# ==============================================================================
def boss_1_raw(a):
    if a == 0:
        return a
    print(a)
    print(boss_1_raw(a - 1))
    print(a)
    return a


def boss_1_labeled(a, depth=0):
    indent = "  " * depth
    if a == 0:
        print(f"{indent}f(0) returns 0")
        return a
    print(f"{indent}f({a}) before  :", a)
    returned = boss_1_labeled(a - 1, depth + 1)
    print(f"{indent}f({a}) got back:", returned)
    print(f"{indent}f({a}) after   :", a)
    return a


# ==============================================================================
# BOSS 2: 1-line `print(a, f(a - 1), a)` — Eager Argument Evaluation
# Why does `1 0 1` print BEFORE `2 1 2` even though `a` is on the left?
# Because `print` cannot run until ALL 3 arguments finish evaluating!
# `f(2)` grabs `2`, then freezes to wait for `f(1)`, which freezes for `f(0)`.
# ==============================================================================
def boss_2_raw(a):
    if a == 0:
        return a
    print(a, boss_2_raw(a - 1), a)
    return a


def boss_2_labeled(a, depth=0):
    indent = "  " * depth
    if a == 0:
        print(f"{indent}f(0) returns 0")
        return a
    print(f"{indent}f({a}) wants to print ({a}, f({a - 1}), {a}) -> pausing...")
    mid = boss_2_labeled(a - 1, depth + 1)
    print(f"{indent}f({a}) prints -> {a} {mid} {a}  (and returns {a})")
    return a


# ==============================================================================
# BOSS 3: Twisted evaluation (separates "what `a` is" from "what was returned")
# For n = 2:
#   f(0) -> returns 0
#   f(1) -> prints `1 (0 * 10) 1` = `1 0 1`, returns 1 + 1 = 2
#   f(2) -> prints `2 (2 * 10) 2` = `2 20 2`, returns 2 + 1 = 3
#   caller -> prints 3
# ==============================================================================
def boss_3_twisted(a):
    if a == 0:
        return 0
    print(a, boss_3_twisted(a - 1) * 10, a)
    return a + 1


# ==============================================================================
# BOSS 4: Mixing a `for` loop + recursion + unwinding (hourglass-style output)
# Going down: prints a row of `n` stars using a loop.
# Coming back: prints a row of numbers `1..n` using a loop.
# ==============================================================================
def boss_4_loop_and_rec(n):
    if n <= 0:
        return
    for _ in range(n):
        print("*", end="")
    print()

    boss_4_loop_and_rec(n - 1)

    for j in range(1, n + 1):
        print(j, end="")
    print()


# ==============================================================================
# BOSS 5: Euclidean GCD (classic CP blend of `%` and recursion)
# Property: gcd(a, b) == gcd(b, a % b), stopping when b == 0.
# ==============================================================================
def gcd_loop(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def gcd_rec(a, b):
    if b == 0:
        return a
    return gcd_rec(b, a % b)


# ==============================================================================
# BOSS 6 (Sneak Peek): Branching recursion (2 calls) using ONLY a string
# Generates every binary string of length `n` (e.g., n = 2 -> 00, 01, 10, 11).
# Because strings are immutable, `path + "0"` makes a brand-new string for that
# branch — so `path` in the current frame is untouched and needs NO `.pop()`.
# Later, when we learn lists, we'll switch to `append` / `pop` (true backtracking).
# ==============================================================================
def gen_binary(n, path=""):
    if len(path) == n:
        print(path)
        return
    gen_binary(n, path + "0")  # Branch 1: pick '0'
    gen_binary(n, path + "1")  # Branch 2: pick '1'


def solve():
    n = int(input())

    print("=== Boss 1: 3-line mix (raw) ===")
    print(boss_1_raw(n))
    print("=== Boss 1: 3-line mix (labeled trace) ===")
    print("caller got back:", boss_1_labeled(n))

    print("=== Boss 2: 1-line print(a, f(a-1), a) (raw) ===")
    print(boss_2_raw(n))
    print("=== Boss 2: 1-line (labeled trace) ===")
    print("caller got back:", boss_2_labeled(n))

    print("=== Boss 3: twisted return (a + 1) & (* 10) ===")
    print(boss_3_twisted(n))

    print("=== Boss 4: loop + recursion + unwinding ===")
    boss_4_loop_and_rec(n)

    print("=== Boss 5: GCD (48, 18) ===")
    print("loop:", gcd_loop(48, 18), "| rec:", gcd_rec(48, 18))

    print("=== Boss 6: branching sneak peek (binary strings, capped at n <= 6) ===")
    if n <= 6:
        gen_binary(n)
    else:
        print("Skipped: use n <= 6 to keep output small (2^n lines).")


if __name__ == "__main__":
    solve()
