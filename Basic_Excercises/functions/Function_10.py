"""
FUNCTION 10: Value-Returning Linear Recursion — Part 3
Stage 4 — Recursion Basics (No Data Structures Yet)

What This File Covers:
- Pure `return` recursion: ZERO `print()` inside the recursive function
- Every call asks a smaller version of itself for an answer, combines it, and returns upward
- Classic problems: sum 1..N, factorial, linear power vs fast power O(log N)
- String recursion with index pointers (and why slicing `s[1:]` is a hidden O(N^2) copy trap)

Mental Model (The Substitution Chain):
- To compute `sum_to(4)`, don't trace everything in your head — trust the "leap of faith":
  "If `sum_to(3)` magically gives me `6`, then `sum_to(4)` is just `4 + sum_to(3)`."
- Expansion on the way down, collapsing on the way back up:
  sum_to(3)
  = 3 + sum_to(2)
  = 3 + (2 + sum_to(1))
  = 3 + (2 + (1 + sum_to(0)))
  = 3 + (2 + (1 + 0))
  = 6

Common Traps:
1. Forgetting the `return` keyword in front of the recursive call:
   `factorial(n - 1)` instead of `return n * factorial(n - 1)` -> returns `None` -> `TypeError`!
2. Wrong base-case return value:
   - For addition (`sum_to`), base case returns `0` (adding 0 changes nothing).
   - For multiplication (`factorial`, `power`), base case returns `1` (multiplying by 0 wipes out everything!).
   - For strings (`reverse_str`), base case returns `""` (empty string).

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


# Approach 1 (Baseline): Sum 1..N using a loop
def sum_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


# Approach 2 (Easy): Sum 1..N using pure `return` recursion (no prints inside)
def sum_rec(n):
    if n <= 0:
        return 0             # Additive identity
    return n + sum_rec(n - 1)


# Approach 3 (Visual): Traced version showing the exact value handed back at each step
def sum_traced(n, depth=0):
    indent = "  " * depth
    if n <= 0:
        print(f"{indent}sum(0) -> returns 0")
        return 0
    print(f"{indent}sum({n}) needs {n} + sum({n - 1})")
    sub = sum_traced(n - 1, depth + 1)
    ans = n + sub
    print(f"{indent}sum({n}) = {n} + {sub} -> returns {ans}")
    return ans


# Approach 4 (Easy-Med): Factorial (0! = 1, 1! = 1, n! = n * (n - 1)!)
def factorial(n):
    if n <= 1:
        return 1             # Multiplicative identity (NOT 0!)
    return n * factorial(n - 1)


# Approach 5 (Hard / Fast): Power — compare O(exp) linear vs O(log exp) binary exponentiation
def power_linear(base, exp):
    if exp == 0:
        return 1
    return base * power_linear(base, exp - 1)


def power_fast(base, exp):
    if exp == 0:
        return 1
    # Split the exponent in half: 2^10 = (2^5) * (2^5); 2^5 = (2^2) * (2^2) * 2.
    # CRITICAL: save `half` in a variable so we only compute `power_fast` ONCE per level!
    half = power_fast(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    return half * half * base


# --- BONUS VARIANTS ---

# Variant 1: Sum of digits & count of digits (recursively)
def digit_sum(n):
    n = abs(n)
    if n == 0:
        return 0
    return (n % 10) + digit_sum(n // 10)


def count_digits(n):
    n = abs(n)
    if n < 10:
        return 1  # Handles n = 0 cleanly (0 has 1 digit) and stops at any single digit
    return 1 + count_digits(n // 10)


# Variant 2: Palindrome check using two index pointers (O(N), zero string slicing!)
# Passing `s` does NOT copy the string — only `left` and `right` integers change.
# Compare with `is_pal(s[1:-1])`, which copies the entire string at every step -> O(N^2)!
def is_palindrome_helper(s, left, right):
    if left >= right:
        return True   # Pointers met or crossed without any mismatch
    if s[left] != s[right]:
        return False  # Mismatch found -> exit immediately
    return is_palindrome_helper(s, left + 1, right - 1)


def is_palindrome(s):
    return is_palindrome_helper(s, 0, len(s) - 1)


# Variant 3: Reverse a string recursively (compare slicing vs index pointer)
def reverse_str_slice(s):
    if s == "":
        return ""
    return reverse_str_slice(s[1:]) + s[0]  # Simple to read, but `s[1:]` copies each call


def reverse_str_index(s, i=0):
    if i == len(s):
        return ""
    # Avoids slicing on the way down (note: `... + s[i]` still builds a new string because
    # strings are immutable; with lists later, we can make this fully O(N)).
    return reverse_str_index(s, i + 1) + s[i]


# Variant 4: Count how many times a character appears in a string
def count_char(s, target, i=0):
    if i == len(s):
        return 0
    match = 1 if s[i] == target else 0
    return match + count_char(s, target, i + 1)


def solve():
    n = int(input())
    print("=== Approach 1: sum loop ==="); print(sum_loop(n))
    print("=== Approach 2: sum rec ==="); print(sum_rec(n))
    print("=== Approach 3: sum traced ==="); print("Final:", sum_traced(n))
    print("=== Approach 4: factorial ==="); print(f"{n}! =", factorial(n))
    print("=== Approach 5: power (linear vs fast) ===")
    print(f"2^{n} linear =", power_linear(2, n))
    print(f"2^{n} fast   =", power_fast(2, n))
    print("=== Variant 1: digit_sum & count_digits (1234) ===")
    print("sum =", digit_sum(1234), "| count =", count_digits(1234))
    print("=== Variant 2: palindrome (no slicing) ===")
    print("racecar ->", is_palindrome("racecar"))
    print("python  ->", is_palindrome("python"))
    print("=== Variant 3: reverse string ===")
    print("slice:", reverse_str_slice("python"), "| index:", reverse_str_index("python"))
    print("=== Variant 4: count_char ('a' in 'banana') ===")
    print(count_char("banana", "a"))


if __name__ == "__main__":
    solve()
