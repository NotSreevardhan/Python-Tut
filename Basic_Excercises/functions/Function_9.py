"""
FUNCTION 9: Linear Backtracking — Part 2 (Unwinding / Coming Back Up)
Stage 4 — Recursion Basics (No Data Structures Yet)

What This File Covers:
- Moving ONE single line (`print`) from BEFORE the recursive call to AFTER it
- Why that flips `4 3 2 1` into `1 2 3 4` without changing the loop/counter logic
- Linear backtracking (call-stack unwinding): doing work as paused frames resume on the way back
- Printing on BOTH sides (`enter` going down, `exit` coming back up)
- NOTE FOR LATER: In recursion, "linear backtracking" means unwinding along a single chain.
  Once we learn lists, full backtracking adds 2+ branches and undoing shared state (`pop()`).

Mental Model (Walking Into Nested Rooms):
- Imagine walking through Room 3 -> Room 2 -> Room 1 -> dead end (Room 0).
- Function 8: You write the room number on the wall as you ENTER -> `3 2 1`.
- Function 9: You walk all the way to the dead end silently, then write the room number as
  you WALK BACK OUT -> `1 2 3`.
- Nothing is printed until `f(0)` returns!

Trace for count_up_backtrack(3):
  f(3) -> pauses to call f(2)          [still owes: print(3)]
    f(2) -> pauses to call f(1)        [still owes: print(2)]
      f(1) -> pauses to call f(0)      [still owes: print(1)]
        f(0) -> BASE CASE, returns
      f(1) resumes -> prints 1, ends
    f(2) resumes -> prints 2, ends
  f(3) resumes -> prints 3, ends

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


# Approach 1 (Easy): Count UP (1..N) using ONLY `f(n - 1)` — print AFTER the call!
def count_up_backtrack(n):
    if n <= 0:
        return
    count_up_backtrack(n - 1)  # Go all the way down first
    print(n, end=" ")          # Runs on the way BACK UP (unwinding)


# Approach 2 (Easy): Count DOWN (N..1) using ONLY `curr + 1` — mirror image of Approach 1
def count_down_backtrack(curr, n):
    if curr > n:
        return
    count_down_backtrack(curr + 1, n)  # Climb to `n + 1` first
    print(curr, end=" ")               # Prints N, N-1, ..., 1 on the way back


# Approach 3 (Visual): BOTH sides labeled (`enter` vs `exit`) with indentation
def enter_exit(n, depth=0):
    indent = "  " * depth
    if n <= 0:
        print(f"{indent}-- hit base case f(0), turning around --")
        return
    print(f"{indent}enter {n}")      # Before call (going down)
    enter_exit(n - 1, depth + 1)
    print(f"{indent}exit  {n}")      # After call (coming back up)


# Approach 4 (Medium): Drop the labels -> symmetric mirror patterns
def mirror_repeat_mid(n):
    if n <= 0:
        return
    print(n, end=" ")
    mirror_repeat_mid(n - 1)
    print(n, end=" ")  # Output for 3: 3 2 1 1 2 3


def mirror_single_mid(n):
    if n <= 0:
        return
    if n == 1:
        print(1, end=" ")  # Print the center `1` only ONCE, then turn around
        return
    print(n, end=" ")
    mirror_single_mid(n - 1)
    print(n, end=" ")      # Output for 3: 3 2 1 2 3


# --- BONUS VARIANTS ---

# Variant 1: Print digits LEFT-to-RIGHT (1234 -> 1 2 3 4) with pure math (no str()!)
# Compare with Function 8 Variant 4: ONLY these two lines are swapped!
def print_digits_ltr_helper(n):
    if n == 0:
        return
    print_digits_ltr_helper(n // 10)  # Peel off remaining digits FIRST
    print(n % 10, end=" ")            # Print rightmost digit on the way back up


def print_digits_ltr(n):
    if n < 0:
        print("-", end=" ")
        n = -n
    if n == 0:
        print(0)
        return
    print_digits_ltr_helper(n)
    print()


# Variant 2: Pattern_4 & Pattern_5 triangles — same code, one line swapped!
def triangle_growing(n):
    if n <= 0:
        return
    triangle_growing(n - 1)  # Smaller rows print first -> *, **, ***, ****
    print("*" * n)


def triangle_shrinking(n):
    if n <= 0:
        return
    print("*" * n)           # Bigger rows print first -> ****, ***, **, *
    triangle_shrinking(n - 1)


# Variant 3: Print a string backwards WITHOUT slicing or lists (using index + unwinding)
def print_str_reverse(s, i=0):
    if i == len(s):
        return
    print_str_reverse(s, i + 1)  # Walk to the end of the string first
    print(s[i], end="")          # Print each character on the way back


def solve():
    n = int(input())
    print("=== Approach 1: 1..N via unwinding (f(n-1)) ===")
    count_up_backtrack(n); print()
    print("=== Approach 2: N..1 via unwinding (f(curr+1)) ===")
    count_down_backtrack(1, n); print()
    print("=== Approach 3: enter / exit trace ===")
    enter_exit(n)
    print("=== Approach 4: mirror (repeated mid vs single mid) ===")
    mirror_repeat_mid(n); print()
    mirror_single_mid(n); print()
    print("=== Variant 1: digits left-to-right (1234) ===")
    print_digits_ltr(1234)
    print("=== Variant 2: growing vs shrinking triangle ===")
    print("-- growing (unwinding) --"); triangle_growing(n)
    print("-- shrinking (going down) --"); triangle_shrinking(n)
    print("=== Variant 3: reverse string via unwinding ===")
    print_str_reverse("python"); print()


if __name__ == "__main__":
    solve()
