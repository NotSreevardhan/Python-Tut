import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")


def solve():
    """
    CHAPTER 2.4: Bitwise Operators & Binary Manipulation
    GOAL: Understand binary representation and master bit-level operations.
    PREREQUISITES: Chapters 1.1 (bin/int base-2) & 2.3 (functions).
    """

    # ---------------------------------------------------------
    # 1. BINARY REFRESHER (Base-2)
    # ---------------------------------------------------------
    # Every integer is stored in binary (0s and 1s). Bit positions are numbered
    # from RIGHT to LEFT starting at 0 (least significant bit):
    #   Decimal 13 = 8 + 4 + 0 + 1 = 1101 in binary
    #   Bit positions:  [3] [2] [1] [0]
    #   Bit values:      1   1   0   1
    a = 13  # 1101 in binary
    b = 10  # 1010 in binary
    print(f"a = {a} ({bin(a)}), b = {b} ({bin(b)})")

    # ---------------------------------------------------------
    # 2. THE 6 BITWISE OPERATORS
    # ---------------------------------------------------------
    # &  (AND):        1 only if BOTH bits are 1
    # |  (OR):         1 if AT LEAST ONE bit is 1
    # ^  (XOR):        1 if bits are DIFFERENT (0^1 = 1, 1^1 = 0)
    # ~  (NOT):        flips every bit (in Python, ~x equals -(x + 1))
    # << (Left Shift): shifts bits left by k places (multiplies by 2^k)
    # >> (Right Shift):shifts bits right by k places (floor-divides by 2^k)

    print("a & b (1101 & 1010 = 1000):", a & b)     # 8
    print("a | b (1101 | 1010 = 1111):", a | b)     # 15
    print("a ^ b (1101 ^ 1010 = 0111):", a ^ b)     # 7
    print("~a (~13):", ~a)                          # -14
    print("1 << 4 (2^4):", 1 << 4)                  # 16
    print("13 >> 1 (13 // 2):", a >> 1)             # 6

    # ---------------------------------------------------------
    # 3. ESSENTIAL BIT TRICKS FOR DSA & CP
    # ---------------------------------------------------------
    x = 13  # 1101 (bits 0, 2, 3 are 1; bit 1 is 0)
    k = 2

    # 1) Check if a number is odd or even (check bit 0):
    print("Is 13 odd?:", (x & 1) == 1)              # True

    # 2) Check if the k-th bit (0-indexed from right) is set (1):
    is_kth_set = (x >> k) & 1
    print(f"Bit {k} of {x}:", is_kth_set)           # 1

    # 3) Set the k-th bit to 1:
    set_bit_1 = x | (1 << 1)                        # 1101 | 0010 = 1111 (15)
    print("Set bit 1:", set_bit_1, bin(set_bit_1))

    # 4) Clear the k-th bit to 0:
    clear_bit_2 = x & ~(1 << 2)                     # 1101 & ~0100 = 1001 (9)
    print("Clear bit 2:", clear_bit_2, bin(clear_bit_2))

    # 5) Toggle (flip) the k-th bit:
    toggle_bit_0 = x ^ (1 << 0)                     # 1101 ^ 0001 = 1100 (12)
    print("Toggle bit 0:", toggle_bit_0, bin(toggle_bit_0))

    # 6) Check if n > 0 is an exact power of 2 (only one bit is 1):
    n = 16
    is_pow2 = (n > 0) and ((n & (n - 1)) == 0)
    print(f"Is {n} a power of 2?:", is_pow2)        # True

    # 7) XOR properties: x ^ x == 0, x ^ 0 == x (finds the unique element in pairs):
    print("5 ^ 9 ^ 5 =", 5 ^ 9 ^ 5)                 # 9

    # =========================================================
    # DEEP DIVE (Optional — C++ Comparison & CP Built-ins)
    # =========================================================
    # 1. Why `~x == -(x + 1)` in Python:
    #    Because Python integers have infinite bit width (no fixed 32-bit or
    #    64-bit sign boundary), flipping all infinite leading 0s produces an
    #    infinite stream of leading 1s, which in two's complement is `-(x + 1)`.
    #    To mask to 32 unsigned bits like C++ `uint32_t`, use `(~x) & 0xFFFFFFFF`.
    # 2. No Overflow on Left Shift: In C++, `1 << 40` overflows a 32-bit `int`
    #    (undefined behavior; requires `1LL << 40`). In Python, `1 << 100` works
    #    cleanly with exact precision.
    # 3. Built-in Bit Methods (Python 3.10+):
    #    - `x.bit_count()`  -> number of set bits (replaces C++ `__builtin_popcountll(x)`).
    #    - `x.bit_length()` -> position of highest set bit + 1 (e.g., `(13).bit_length() == 4`).
    # 4. Lowest Set Bit (`x & -x`): Isolates the rightmost 1-bit (e.g., `12 & -12 == 4`),
    #    which is the core operation behind Fenwick Trees (Binary Indexed Trees).


if __name__ == "__main__":
    solve()
