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
    CHAPTER 4.1: Lists (Dynamic Arrays) & List Comprehensions
    GOAL: Store ordered collections, modify elements, iterate cleanly,
          and avoid shallow-copy traps in 2D arrays.
    PREREQUISITES: Chapters 2 & 3 (loops, functions, indexing, slicing).
    """

    # ---------------------------------------------------------
    # 1. CREATING & ACCESSING LISTS
    # ---------------------------------------------------------
    # A list is an ordered, mutable (editable) sequence of items in [ ].
    nums = [10, 20, 30, 40, 50]
    empty = []

    print("List:", nums, "| Length:", len(nums))
    print("First nums[0]:", nums[0])         # 10
    print("Last nums[-1]:", nums[-1])        # 50
    print("Slice nums[1:4]:", nums[1:4])     # [20, 30, 40]

    # Unlike strings, lists ARE mutable — you can update elements in-place:
    nums[1] = 25
    print("After nums[1] = 25:", nums)       # [10, 25, 30, 40, 50]

    # ---------------------------------------------------------
    # 2. ADDING & REMOVING ELEMENTS
    # ---------------------------------------------------------
    arr = [1, 2, 3]

    arr.append(4)            # Adds 4 to the END -> [1, 2, 3, 4]
    arr.extend([5, 6])       # Appends multiple items -> [1, 2, 3, 4, 5, 6]
    arr.insert(1, 99)        # Inserts 99 at index 1 -> [1, 99, 2, 3, 4, 5, 6]
    print("After additions:", arr)

    last_item = arr.pop()    # Removes & returns the LAST item (6)
    idx_item = arr.pop(1)    # Removes & returns item at index 1 (99)
    arr.remove(3)            # Removes the FIRST occurrence of value 3
    print(f"Popped {last_item} and {idx_item}; remaining:", arr)

    # ---------------------------------------------------------
    # 3. USEFUL BUILT-IN FUNCTIONS & SEARCHING
    # ---------------------------------------------------------
    scores = [15, 42, 8, 42, 23]

    print("min:", min(scores), "| max:", max(scores), "| sum:", sum(scores))
    print("Is 42 in scores?:", 42 in scores)         # True
    print("Count of 42:", scores.count(42))          # 2
    print("First index of 42:", scores.index(42))    # 1 (raises ValueError if missing)

    # Reversing in-place vs creating a reversed copy:
    scores.reverse()                                 # Modifies `scores` directly
    print("Reversed in-place:", scores)

    # ---------------------------------------------------------
    # 4. LIST COMPREHENSIONS (Concise List Creation)
    # ---------------------------------------------------------
    # Syntax: [expression for item in iterable if condition]
    squares = [x * x for x in range(1, 6)]
    print("Squares 1..5:", squares)                  # [1, 4, 9, 16, 25]

    evens = [x for x in range(10) if x % 2 == 0]
    print("Evens < 10:", evens)                      # [0, 2, 4, 6, 8]

    # Reading a space-separated line of integers into a list (CP standard):
    # arr = list(map(int, input().split()))
    sample_arr = list(map(int, "7 2 9 4 1".split()))
    print("Parsed CP array:", sample_arr)

    # ---------------------------------------------------------
    # 5. THE 2D LIST INITIALIZATION TRAP (CRITICAL!)
    # ---------------------------------------------------------
    rows, cols = 3, 4

    # WRONG WAY: `[[0] * cols] * rows` creates 3 references to the SAME inner list!
    bad_grid = [[0] * cols] * rows
    bad_grid[0][0] = 99
    print("BAD 2D grid (all rows mutated!):", bad_grid)

    # RIGHT WAY: Use a list comprehension so each row is an independent list:
    good_grid = [[0] * cols for _ in range(rows)]
    good_grid[0][0] = 99
    print("GOOD 2D grid (only row 0 mutated):", good_grid)

    # =========================================================
    # DEEP DIVE (Optional — C++ `std::vector` Comparison & Big-O)
    # =========================================================
    # 1. CPython `list` is an array of pointers (`PyObject**`), NOT contiguous
    #    raw ints like C++ `std::vector<int>`. Over-allocation grows capacity
    #    by ~1.125x, giving the exact same Big-O guarantees:
    #      - `arr[i]` (random access):    O(1)
    #      - `arr.append(x)` (push_back): amortized O(1)
    #      - `arr.pop()` (pop_back):      O(1)
    #      - `arr.pop(0)` / `insert(0)`:  O(N) — shifts all pointers! Use `deque` instead.
    #      - `x in arr` / `remove(x)`:    O(N) linear scan.
    # 2. Copying Lists: `b = a` copies the reference, NOT the list. Use
    #    `b = a.copy()` or `b = a[:]` for a shallow copy (or `copy.deepcopy(a)`
    #    for nested 2D lists).


if __name__ == "__main__":
    solve()
