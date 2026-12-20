"""
FUNCTION 8: Linear Recursion — Part 1 (Going Down)
Stage 4 — Recursion Basics (No Data Structures Yet)

What This File Covers:
- What recursion is: a function calling ITSELF with a smaller/simpler input
- Why "linear" recursion: each call makes AT MOST ONE recursive call (a straight chain, not a tree)
- The two mandatory parts of every recursive function:
  1. Base case (the stop sign)
  2. Recursive step (moving strictly closer to the base case)
- Printing BEFORE the recursive call (work happens on the way DOWN; no return values mixed in yet)

Mental Model (Russian Nesting Dolls):
- Recursion is literally the exact same call stack from Function 7 — except instead of
  `level_3 -> level_2 -> level_1`, all the plates have the same name `f` with different
  local values: `f(3) -> f(2) -> f(1) -> f(0)`.
- Each call has its OWN private copy of `n`. Changing `n` in `f(2)` does NOT touch `f(3)`'s `n`.

Trace for countdown(3):
  countdown(3) -> prints 3 -> calls countdown(2)
  countdown(2) -> prints 2 -> calls countdown(1)
  countdown(1) -> prints 1 -> calls countdown(0)
  countdown(0) -> hits base case (n == 0) -> returns!

Common Traps:
1. Forgetting the base case (or moving AWAY from it, e.g., `countdown(n + 1)`):
   Python crashes with `RecursionError: maximum recursion depth exceeded` (~1000 calls).
2. Using `if n == 0:` when someone passes a negative number like `-1` (`-1, -2, -3, ...`).
   Writing `if n <= 0:` is safer.

Expected Input.txt:
4
"""

import sys
from pathlib import Path

for parent in Path(__file__).resolve().parents:
    if (parent / "Input.txt").exists():
        sys.stdin = open(parent / "Input.txt", "r")
        sys.stdout = open(parent / "Output.txt", "w")
        break

input = sys.stdin.readline


# Approach 1 (Baseline): Standard `while` loop — notice the exact 3 parts: init, stop, update
def countdown_loop(n):
    while n > 0:          # Stop condition
        print(n, end=" ") # Work
        n -= 1            # Move closer to stop
    print()


# Approach 2 (Easy): Linear recursion — identical 3 parts, NO loop keyword!
def countdown_rec(n):
    if n <= 0:            # 1. Base case (stop sign)
        print()
        return            # Bare return exits this frame and returns `None`
    print(n, end=" ")     # Work happens BEFORE the recursive call (going down)
    countdown_rec(n - 1)  # 2. Recursive call (moves closer to 0)


# Approach 3 (Visual): Indented trace using a `depth` parameter so students can SEE the stack
def countdown_traced(n, depth=0):
    indent = "  " * depth  # Each deeper call adds 2 spaces of indentation
    if n <= 0:
        print(f"{indent}f({n}) -> BASE CASE, stop!")
        return
    print(f"{indent}f({n}) prints {n}, now calling f({n - 1})")
    countdown_traced(n - 1, depth + 1)


# Approach 4 (Medium): Counting UP (1..N) while still going DOWN (pass 2 parameters)
# Notice: here `curr` climbs toward `n` instead of shrinking toward `0`.
def count_up_forward(curr, n):
    if curr > n:          # Base case: passed the target `n`
        print()
        return
    print(curr, end=" ")  # Prints BEFORE calling -> 1 2 3 4
    count_up_forward(curr + 1, n)


# --- BONUS VARIANTS ---

# Variant 1: Print N stars on one line recursively (revisits Pattern_1.py without a loop!)
def print_stars(n):
    if n <= 0:
        print()
        return
    print("*", end="")
    print_stars(n - 1)


# Variant 2: Print only even numbers from N down to 2
def print_evens_down(n):
    if n <= 0:
        print()
        return
    if n % 2 == 0:
        print(n, end=" ")
    print_evens_down(n - 1)


# Variant 3: Repeat a word `times` times with a line number
def repeat_word(word, times):
    if times <= 0:
        return
    print(f"{times}: {word}")
    repeat_word(word, times - 1)


# Variant 4: Print digits of a number RIGHT-to-LEFT (e.g., 1234 -> 4 3 2 1)
# Compare this with Function 9's left-to-right variant!
def print_digits_rtl_helper(n):
    if n == 0:
        return
    print(n % 10, end=" ")        # Last digit first
    print_digits_rtl_helper(n // 10)


def print_digits_rtl(n):
    n = abs(n)
    if n == 0:
        print(0)
        return
    print_digits_rtl_helper(n)
    print()


def solve():
    n = int(input())
    print("=== Approach 1: while loop (baseline) ==="); countdown_loop(n)
    print("=== Approach 2: countdown recursion ==="); countdown_rec(n)
    print("=== Approach 3: indented stack trace ==="); countdown_traced(n)
    print("=== Approach 4: count up (2 params, going down) ==="); count_up_forward(1, n)
    print("=== Variant 1: print N stars ==="); print_stars(n)
    print("=== Variant 2: evens down ==="); print_evens_down(n * 2)
    print("=== Variant 3: repeat word ==="); repeat_word("hi", n)
    print("=== Variant 4: digits right-to-left (1234) ==="); print_digits_rtl(1234)


if __name__ == "__main__":
    solve()
