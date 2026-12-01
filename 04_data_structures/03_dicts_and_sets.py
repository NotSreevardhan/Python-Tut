import os
import sys
import random
from collections import defaultdict, Counter

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")


def solve():
    """
    CHAPTER 4.3: Dictionaries (Hash Maps) & Sets (Hash Sets)
    GOAL: Store key-value pairs for O(1) lookup, track unique elements,
          count frequencies cleanly, and prevent hash-collision TLEs.
    PREREQUISITES: Chapters 4.1 & 4.2 (lists and tuples).
    """

    # ---------------------------------------------------------
    # 1. DICTIONARIES (Key -> Value Mapping)
    # ---------------------------------------------------------
    # Think of a dictionary like a real dictionary: look up a unique KEY
    # to get its VALUE in O(1) average time.
    scores = {
        "Alice": 95,
        "Bob": 82,
        "Charlie": 90
    }

    # Reading & updating values:
    print("Alice's score:", scores["Alice"])      # 95
    scores["Bob"] = 88                            # Update existing key
    scores["Diana"] = 91                          # Insert new key-value pair

    # Safe lookup with .get(key, default):
    # `scores["Unknown"]` crashes with KeyError, whereas `.get()` returns None
    # (or your chosen default value) safely:
    print("Eve's score:", scores.get("Eve", 0))   # 0

    # Checking if a key exists (`in` checks KEYS, not values):
    if "Alice" in scores:
        print("Alice is in the map!")

    # Removing a key:
    removed = scores.pop("Charlie")               # Deletes "Charlie" and returns 90
    print(f"Removed {removed}; remaining:", scores)

    # ---------------------------------------------------------
    # 2. LOOPING OVER A DICTIONARY
    # ---------------------------------------------------------
    # Loop over keys only:
    for name in scores:
        print("Key:", name)

    # Loop over both key and value together using .items():
    for name, val in scores.items():
        print(f"{name} -> {val}")

    # ---------------------------------------------------------
    # 3. FREQUENCY COUNTING (Manual vs. defaultdict vs. Counter)
    # ---------------------------------------------------------
    nums = [10, 20, 10, 30, 10, 20]

    # Way 1: Standard dict with .get()
    freq = {}
    for x in nums:
        freq[x] = freq.get(x, 0) + 1
    print("Frequency map:", freq)                 # {10: 3, 20: 2, 30: 1}

    # Way 2: defaultdict(int) — automatically defaults missing keys to 0
    dd = defaultdict(int)
    for x in nums:
        dd[x] += 1
    print("defaultdict counts:", dict(dd))

    # Way 3: Counter — built-in frequency table in 1 line
    cnt = Counter(nums)
    print("Counter:", cnt, "| Count of 10:", cnt[10])
    print("Top 2 most common:", cnt.most_common(2))  # [(10, 3), (20, 2)]

    # ---------------------------------------------------------
    # 4. SETS (Unique Elements Only, Unordered)
    # ---------------------------------------------------------
    # A set stores unique items with O(1) average lookup/insert/delete.
    # Note: Use `set()` for an empty set (`{}` creates an empty DICT!).
    seen = set()
    seen.add(5)
    seen.add(10)
    seen.add(5)                                   # Duplicate ignored
    print("Set:", seen, "| Size:", len(seen))     # {10, 5} | Size: 2

    # Remove an element:
    # - `seen.discard(99)` does nothing if 99 is missing (safe).
    # - `seen.remove(99)` raises KeyError if 99 is missing.
    seen.discard(99)
    seen.discard(5)
    print("After discarding 5:", seen)

    # Set math operations (Union, Intersection, Difference):
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    print("Union (a | b):", a | b)                # {1, 2, 3, 4, 5, 6}
    print("Intersection (a & b):", a & b)         # {3, 4}
    print("Difference (a - b):", a - b)           # {1, 2}

    # =========================================================
    # DEEP DIVE (Optional — C++ STL Comparison & Anti-Hash Trap)
    # =========================================================
    # 1. C++ Equivalent:
    #    - `dict` == `std::unordered_map` (hash table, O(1) avg, O(N) worst).
    #    - `set`  == `std::unordered_set` (hash table, O(1) avg, O(N) worst).
    #    - Unlike C++ `std::unordered_map`, Python `dict` preserves insertion
    #      order (guaranteed since Python 3.7).
    # 2. Hashable Keys Only: Keys in a `dict` or elements in a `set` MUST be
    #    immutable (`int`, `str`, `tuple`). Putting a `list` inside a `set`
    #    raises `TypeError: unhashable type: 'list'`.
    # 3. CRITICAL CODEFORCES TRAP — Anti-Hash Test Cases:
    #    In CPython, `hash(x) == x` for integers! On Codeforces, problem setters
    #    and hackers craft inputs with multiples of CPython's internal hash table
    #    mask to force O(N) collisions per insert, turning O(N) into O(N^2) TLE.
    #    FIX: XOR integer keys with a random 64-bit seed generated at runtime:
    #      RAND = random.getrandbits(64)
    #      safe_dict[x ^ RAND] += 1
    #      safe_set.add(x ^ RAND)


if __name__ == "__main__":
    solve()
