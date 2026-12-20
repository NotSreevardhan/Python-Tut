"""
FUNCTION 6: Helper Functions (Functions Calling Functions)
Stage 3 — Modular Design (Bridge Before Recursion, No Data Structures Yet)

What This File Covers:
- Breaking a bigger problem into small, single-job helper functions
- Digit extraction loop: `n % 10` (last digit) and `n //= 10` (chop off last digit)
- Comparing the math loop (`%` / `//`) against the string loop (`str(n)` + `int(ch)`)
- Reusing one helper inside a loop (counting primes up to N)

Mental Model (The Harshad Number Example):
- A Harshad number is divisible by the sum of its digits (e.g., 18 -> 1 + 8 = 9, 18 % 9 == 0).
- Job 1: Given `n`, return the sum of its digits -> `digit_sum(n)`.
- Job 2: Given `n`, check if `n` is divisible by `digit_sum(n)` -> `is_harshad(n)`.
- When each function does ONE small job, you can test it alone and reuse it everywhere.

Common Traps:
1. Dividing by `n` after `while n > 0: n //= 10` destroys `n` (it becomes `0`!).
   Keep a copy `temp = n` if you still need the original value.
2. Forgetting `n = abs(n)` when extracting digits of negative numbers: `-12 % 10` is `8`,
   not `2`!
3. Division by zero on `n = 0` (`digit_sum(0)` is `0`, so `0 % 0` crashes).

Expected Input.txt:
18
"""

import sys
from pathlib import Path

for parent in Path(__file__).resolve().parents:
    if (parent / "Input.txt").exists():
        sys.stdin = open(parent / "Input.txt", "r")
        sys.stdout = open(parent / "Output.txt", "w")
        break

input = sys.stdin.readline


# Approach 1 (Easy / Monolithic): Everything stuffed inside one function
# Works, but the digit-sum logic is trapped here and cannot be reused elsewhere.
def is_harshad_monolithic(n):
    temp = abs(n)  # Keep original `n` safe because the loop shrinks `temp` to 0
    total = 0
    while temp > 0:
        last_digit = temp % 10  # Grabs the rightmost digit (e.g., 18 % 10 = 8)
        total += last_digit
        temp //= 10             # Drops the rightmost digit (e.g., 18 // 10 = 1)
    if total == 0:
        return False
    return n % total == 0


# Approach 2 (Better / Modular): Split into two focused functions
def digit_sum(n):
    n = abs(n)  # Safe to shrink `n` here because caller's variable is untouched
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


def is_harshad(n):
    s = digit_sum(n)
    if s == 0:
        return False
    return n % s == 0


# Approach 3 (Alternative): String-based digit sum (compare with `%` and `//`)
def digit_sum_str(n):
    total = 0
    for ch in str(abs(n)):  # Converts 18 -> "18", iterates '1', then '8'
        total += int(ch)    # Converts character '1' -> integer 1
    return total


def is_harshad_str(n):
    s = digit_sum_str(n)
    if s == 0:
        return False
    return n % s == 0


# --- BONUS VARIANTS ---

# Variant 1: Number palindrome using `reverse_num` helper (pure math, no slicing)
def reverse_num(n):
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit  # Shift existing digits left and append new digit
        n //= 10
    return rev


def is_palindrome(n):
    if n < 0:
        return False  # Negative sign prevents e.g. -121 from reading the same backwards
    return n == reverse_num(n)


def variant_1_palindrome(n):
    print(f"reverse({n}) =", reverse_num(abs(n)), "| palindrome?", is_palindrome(n))
    print("reverse(121) =", reverse_num(121), "| palindrome?", is_palindrome(121))


# Variant 2: Armstrong number (e.g., 153 = 1^3 + 5^3 + 3^3) using `count_digits` helper
def count_digits(n):
    if n == 0:
        return 1  # Special case: 0 has 1 digit, even though the while loop wouldn't run
    n = abs(n)
    count = 0
    while n > 0:
        count += 1
        n //= 10
    return count


def is_armstrong(n):
    if n < 0:
        return False
    k = count_digits(n)
    temp = n
    total = 0
    while temp > 0:
        digit = temp % 10
        total += digit ** k
        temp //= 10
    return total == n


def variant_2_armstrong(n):
    print(f"{n} is Armstrong?  ", is_armstrong(n))
    print("153 is Armstrong?", is_armstrong(153))
    print("9474 is Armstrong?", is_armstrong(9474))


# Variant 3: Count primes up to N by calling an `is_prime` helper inside a loop
def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def count_primes_upto(n):
    count = 0
    for num in range(1, n + 1):
        if is_prime(num):
            count += 1
    return count


def variant_3_count_primes(n):
    print(f"Primes from 1 to {n}:", count_primes_upto(n))


def solve():
    n = int(input())
    print("=== Approach 1: monolithic ===")
    print(f"{n} is Harshad?", is_harshad_monolithic(n))
    print("=== Approach 2: modular (digit_sum + is_harshad) ===")
    print(f"digit_sum({n}) =", digit_sum(n), "| Harshad?", is_harshad(n))
    print("=== Approach 3: string-based digit_sum ===")
    print(f"digit_sum_str({n}) =", digit_sum_str(n), "| Harshad?", is_harshad_str(n))
    print("=== Variant 1: palindrome ==="); variant_1_palindrome(n)
    print("=== Variant 2: armstrong ==="); variant_2_armstrong(n)
    print("=== Variant 3: count primes ==="); variant_3_count_primes(n)


if __name__ == "__main__":
    solve()
