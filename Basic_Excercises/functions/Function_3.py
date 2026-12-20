"""
FUNCTION 3: Early Return & Guard Clauses (With Loops & Conditionals)
Stage 1 — Function Basics (No Data Structures Yet)

What This File Covers:
- `return` as an instant exit door (stops the ENTIRE function, even inside a loop)
- Guard clauses: rejecting invalid/edge inputs at the top to avoid deep `if/else` nesting
- Combining functions with `for`, `while`, `range`, `%`, `**`, and `int()` truncation
- Optimizing primality checking from O(N) down to O(sqrt(N))

Mental Model:
- `break` only exits the CURRENT loop.
- `return` exits the ENTIRE function right away (even if buried inside nested loops).
- Once a guard clause says `if n < 2: return False`, every line below it is 100%
  guaranteed to have `n >= 2` — no `else:` needed!

Common Traps:
1. The #1 beginner prime bug: putting `else: return True` INSIDE the loop. On n = 9,
   d = 2 has remainder 1, so it falsely returns True before ever checking d = 3!
2. Writing `range(2, limit)` instead of `range(2, limit + 1)`: `range` excludes the stop
   value, so perfect squares like 4 and 9 falsely report True.
3. Passing `n ** 0.5` directly to `range()`: `** 0.5` returns a `float`, and `range()`
   only accepts `int`.

Expected Input.txt:
10
"""

import sys
from pathlib import Path

for parent in Path(__file__).resolve().parents:
    if (parent / "Input.txt").exists():
        sys.stdin = open(parent / "Input.txt", "r")
        sys.stdout = open(parent / "Output.txt", "w")
        break

input = sys.stdin.readline


# Approach 1 (Easy / Verbose): Using a boolean `flag` + `break`
# Works, but requires an extra variable and nested `if/else`.
def is_prime_flag(n):
    if n < 2:
        return False
    flag = True
    for d in range(2, n):
        if n % d == 0:
            flag = False
            break
    return flag


# Approach 2 (Cleaner): Early return inside O(N) loop — no `flag` or `break` needed
def is_prime_early(n):
    if n < 2:
        return False  # Guard clause
    for d in range(2, n):
        if n % d == 0:
            return False  # Found a divisor -> immediately exit the entire function
    return True  # Reached ONLY if every divisor failed


# Approach 3 (Medium / Faster): Stop at sqrt(n) -> O(sqrt(N))
# Why? Divisors come in pairs (e.g., 36 = 4 * 9). If no divisor is <= 6, none is > 6.
def is_prime_sqrt(n):
    if n < 2:
        return False
    # `n ** 0.5` is a float (e.g. 15 ** 0.5 = 3.872...); `int()` truncates it to 3.
    limit = int(n ** 0.5)
    # Note: for n = 2, `limit` is 1, so `range(2, 2)` is empty -> loop runs 0 times -> True.
    for d in range(2, limit + 1):
        if n % d == 0:
            return False
    return True


# Approach 4 (Hard / Best): Skip even numbers + avoid floats using `d * d <= n`
# `d * d <= n` is exact integer math (immune to tiny float rounding errors on huge n).
def is_prime_fast(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False  # Reject every even number > 2 in one step
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2  # Check only odd divisors: 3, 5, 7, 9, ...
    return True


def print_primes_upto(n, label, fn):
    print(f"=== {label} ===")
    for num in range(1, n + 1):
        if fn(num):
            print(num, end=" ")
    print()


# --- BONUS VARIANTS ---

# Variant 1: Grade calculator using guard clauses (no `elif` or `else` needed)
def letter_grade(score):
    if score < 0 or score > 100:
        return "Invalid"
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 50:
        return "C"
    return "F"


def variant_1_grades():
    print("95 ->", letter_grade(95))
    print("80 ->", letter_grade(80))
    print("42 ->", letter_grade(42))
    print("120 ->", letter_grade(120))


# Variant 2: Password validator using guard clauses + string loop
def is_valid_password(pw):
    if len(pw) < 8:
        return False  # Too short
    if " " in pw:
        return False  # Spaces not allowed (`in` checks substring membership)
    for ch in pw:  # Walks one character at a time through the string
        if ch.isdigit():  # True if `ch` is '0'..'9'
            return True  # Met all rules -> exit immediately
    return False  # Loop finished without seeing a single digit


def variant_2_password():
    print("abc        ->", is_valid_password("abc"))
    print("my pass12  ->", is_valid_password("my pass12"))
    print("mypassword ->", is_valid_password("mypassword"))
    print("mypass12   ->", is_valid_password("mypass12"))


# Variant 3: Smallest divisor greater than 1 (returns `n` itself if prime)
def smallest_divisor(n):
    if n < 2:
        return None
    d = 2
    while d * d <= n:
        if n % d == 0:
            return d
        d += 1
    return n


def variant_3_smallest_divisor(n):
    for num in range(1, n + 1):
        print(f"{num}->{smallest_divisor(num)}", end="  ")
    print()


def solve():
    n = int(input())
    print_primes_upto(n, "Approach 1: flag + break", is_prime_flag)
    print_primes_upto(n, "Approach 2: early return O(N)", is_prime_early)
    print_primes_upto(n, "Approach 3: sqrt(N) with range", is_prime_sqrt)
    print_primes_upto(n, "Approach 4: odd-only while d*d<=n", is_prime_fast)
    print("=== Variant 1: grades ==="); variant_1_grades()
    print("=== Variant 2: password check ==="); variant_2_password()
    print("=== Variant 3: smallest divisor ==="); variant_3_smallest_divisor(n)


if __name__ == "__main__":
    solve()
