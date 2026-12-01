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
    CHAPTER 3.1: String Indexing, Slicing & Immutability
    GOAL: Access individual characters, extract substrings with slices,
          reverse strings, and avoid slow string concatenation traps.
    PREREQUISITES: Chapters 1 & 2 (strings, len(), loops, functions).
    """

    # ---------------------------------------------------------
    # 1. INDEXING (Positive & Negative)
    # ---------------------------------------------------------
    # Every character has a 0-based index from the left AND a negative index
    # from the right:
    #   Text:           P   Y   T   H   O   N
    #   Positive index: 0   1   2   3   4   5
    #   Negative index:-6  -5  -4  -3  -2  -1

    s = "PYTHON"
    print("First char s[0]:", s[0])      # 'P'
    print("Third char s[2]:", s[2])      # 'T'
    print("Last char s[-1]:", s[-1])     # 'N'
    print("Second last s[-2]:", s[-2])   # 'O'

    # Note: Accessing an index >= len(s) or < -len(s) raises `IndexError`.

    # ---------------------------------------------------------
    # 2. SLICING: s[start:stop:step]
    # ---------------------------------------------------------
    # Extracts a substring from `start` up to `stop - 1` (`stop` is EXCLUDED).
    # Omitting `start` defaults to 0; omitting `stop` defaults to len(s).

    text = "ALGORITHMS"
    print("text[0:4]:", text[0:4])       # 'ALGO' (indices 0, 1, 2, 3)
    print("text[:4]:", text[:4])         # 'ALGO' (same thing)
    print("text[4:]:", text[4:])         # 'RITHMS' (from index 4 to the end)
    print("text[2:6]:", text[2:6])       # 'GORI' (length is always 6 - 2 = 4)
    print("text[-4:]:", text[-4:])       # 'THMS' (last 4 characters)
    print("text[:-2]:", text[:-2])       # 'ALGORITH' (everything except last 2)

    # Using `step` (every k-th character):
    print("Every 2nd char text[::2]:", text[::2])    # 'AGRTMS'

    # Reversing a string in one clean expression (step = -1):
    rev = text[::-1]
    print("Reversed text[::-1]:", rev)               # 'SMHTIROGLA'

    # Palindrome check in 1 line:
    word = "racecar"
    print(f"Is '{word}' a palindrome?:", word == word[::-1])  # True

    # Note: Unlike single indexing, out-of-range slice bounds never crash;
    # Python safely clamps them (e.g., text[:100] returns 'ALGORITHMS').

    # ---------------------------------------------------------
    # 3. STRINGS ARE IMMUTABLE (Cannot Be Edited In-Place)
    # ---------------------------------------------------------
    # You CANNOT do `s[0] = "J"` — Python raises `TypeError`.
    # Instead, build a new string using slices or concatenation:
    name = "bat"
    new_name = "c" + name[1:]            # 'c' + 'at' -> 'cat'
    print("Changed first letter:", new_name)

    # ---------------------------------------------------------
    # 4. BUILDING STRINGS IN A LOOP ("".join vs +=)
    # ---------------------------------------------------------
    # When building a string character-by-character inside a loop, collect
    # pieces in a list and combine them once at the end with "".join():
    letters = []
    for ch in "hello":
        letters.append(ch.upper())
    built = "".join(letters)
    print("Built with join:", built)     # 'HELLO'

    # =========================================================
    # DEEP DIVE (Optional — C++ Comparison & Complexity)
    # =========================================================
    # 1. Slicing Complexity: `s[a:b]` allocates a new string and copies
    #    `k = b - a` characters -> O(k) time and O(k) memory. (Unlike C++20
    #    `std::string_view`, Python string slices are copies, not zero-copy views.)
    # 2. Concatenation Complexity (`+=` vs `"".join()`):
    #    - In C++, `std::string` is a mutable dynamic buffer, so `s += ch` in a
    #      loop is amortized O(1) per char -> O(N) total.
    #    - In Python, strings are immutable. Although CPython has a reference-count
    #      in-place resize optimization for simple `s += ch` cases, it breaks
    #      whenever another reference to `s` exists (degrading to O(N^2)).
    #    - Using `parts.append(ch)` + `"".join(parts)` is ALWAYS guaranteed O(N).


if __name__ == "__main__":
    solve()
