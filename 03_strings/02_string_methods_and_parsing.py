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
    CHAPTER 3.2: Essential String Methods (Search, Split, Join, Replace)
    GOAL: Search substrings, count occurrences, split text into parts,
          join lists back into strings, and clean messy input.
    PREREQUISITES: Chapter 3.1 (indexing and slicing).
    """

    # ---------------------------------------------------------
    # 1. SUBSTRING MEMBERSHIP & SEARCHING
    # ---------------------------------------------------------
    sentence = "competitive programming in python"

    # Check if a substring exists (`in` / `not in` -> returns True/False):
    print("'python' in sentence:", "python" in sentence)      # True
    print("'java' not in sentence:", "java" not in sentence)  # True

    # find(sub): returns FIRST index where `sub` starts, or -1 if not found
    print("find('pro'):", sentence.find("pro"))               # 12
    print("find('cpp'):", sentence.find("cpp"))               # -1

    # rfind(sub): searches from the RIGHT (returns last occurrence index, or -1)
    print("rfind('in'):", sentence.rfind("in"))               # 24

    # count(sub): counts non-overlapping occurrences
    print("count('p'):", sentence.count("p"))                 # 4

    # startswith() & endswith():
    filename = "solution_71A.py"
    print("Starts with 'sol':", filename.startswith("sol"))   # True
    print("Ends with '.py':", filename.endswith(".py"))       # True

    # ---------------------------------------------------------
    # 2. SPLITTING & JOINING STRINGS
    # ---------------------------------------------------------
    # split(sep): breaks a string into a list of strings
    # - With no argument, .split() splits on ANY whitespace and ignores extras:
    messy = "   10    20   30  \n"
    print("Whitespace split():", messy.split())               # ['10', '20', '30']

    # - With a specific delimiter (e.g., comma or colon):
    csv_line = "apple,banana,cherry"
    fruits = csv_line.split(",")
    print("Comma split(','):", fruits)                        # ['apple', 'banana', 'cherry']

    # separator.join(list_of_strings): glues strings together with `separator`
    joined = " -> ".join(fruits)
    print("Joined:", joined)                                  # 'apple -> banana -> cherry'

    # ---------------------------------------------------------
    # 3. REPLACING & TRIMMING CHARACTERS
    # ---------------------------------------------------------
    # replace(old, new): returns a NEW string with all occurrences replaced
    code = "a-b-c-d"
    print("replace('-', '_'):", code.replace("-", "_"))       # 'a_b_c_d'

    # Replace only the first k occurrences:
    print("replace('-', '_', 2):", code.replace("-", "_", 2)) # 'a_b_c-d'

    # strip(chars), lstrip(chars), rstrip(chars):
    # Removes matching characters from BOTH ends, LEFT end, or RIGHT end:
    padded = "###hello###"
    print("strip('#'):", padded.strip("#"))                   # 'hello'
    print("lstrip('#'):", padded.lstrip("#"))                 # 'hello###'
    print("rstrip('#'):", padded.rstrip("#"))                 # '###hello'

    # ---------------------------------------------------------
    # 4. CHECKING STRING CONTENT & CASE FORMATTING
    # ---------------------------------------------------------
    print("'12345'.isdigit():", "12345".isdigit())            # True
    print("'abcXYZ'.isalpha():", "abcXYZ".isalpha())          # True
    print("'user123'.isalnum():", "user123".isalnum())        # True
    print("'hello world'.title():", "hello world".title())    # 'Hello World'
    print("'AbC'.swapcase():", "AbC".swapcase())              # 'aBc'

    # =========================================================
    # DEEP DIVE (Optional — C++ Comparison & Mutable Buffers)
    # =========================================================
    # 1. `find()` vs `index()`: Both return the first matching index, EXCEPT
    #    `find()` returns -1 when missing (like C++ `std::string::npos`), whereas
    #    `index()` raises a `ValueError` exception. Prefer `find()` in CP.
    # 2. Substring Search Algorithm: CPython's `in` / `find()` uses Crochemore-Perrin
    #    Two-Way string matching (O(N + M) time, O(1) extra space) for most inputs,
    #    avoiding naive O(N * M) slowdowns in standard test cases.
    # 3. In-Place Character Mutation (`list(s)` or `bytearray`):
    #    If an algorithm requires frequent O(1) character swaps/updates (like
    #    reverse-in-place or sieve on a char array), convert to `chars = list(s)`
    #    (or `bytearray(s, 'ascii')` for pure ASCII), mutate `chars[i] = 'x'`,
    #    and convert back once with `"".join(chars)`.


if __name__ == "__main__":
    solve()
