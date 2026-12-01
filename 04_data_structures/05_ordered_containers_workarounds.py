import os
import sys
import heapq
import bisect
from collections import defaultdict

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")


def solve():
    """
    CHAPTER 4.5: Handling Missing C++ std::set / std::map (Ordered Trees)
    GOAL: Simulate ordered multiset operations via Lazy Deletion & Coordinate Compression.
    """

    # 1. LAZY DELETION HEAP (Simulates std::multiset min/max with arbitrary erase)
    min_heap = []
    alive_count = defaultdict(int)

    def add_val(x):
        heapq.heappush(min_heap, x)
        alive_count[x] += 1

    def remove_val(x):
        if alive_count[x] > 0:
            alive_count[x] -= 1

    def get_min():
        while min_heap and alive_count[min_heap[0]] == 0:
            heapq.heappop(min_heap)
        return min_heap[0] if min_heap else None

    add_val(10)
    add_val(5)
    add_val(20)
    print("Current min:", get_min())                        # 5
    remove_val(5)
    print("Min after removing 5:", get_min())               # 10

    # 2. COORDINATE COMPRESSION (Map large values up to 10^9 -> ranks 0..k-1)
    raw_values = [1000000000, 42, 999999, 42, -500]
    unique_sorted = sorted(set(raw_values))

    rank_of = {}
    for idx, val in enumerate(unique_sorted):
        rank_of[val] = idx

    compressed = [rank_of[val] for val in raw_values]
    print("Compressed ranks:", compressed)                  # [3, 1, 2, 1, 0]

    q = 500
    print(f"Count of unique elements < {q}:", bisect.bisect_left(unique_sorted, q))

    # DEEP DIVE:
    # - Standard Python lacks a balanced BST (Red-Black Tree).
    # - Third-party `sortedcontainers.SortedList` is available on LeetCode/OAs,
    #   but NOT on Codeforces/AtCoder—making Lazy Deletion & Coordinate
    #   Compression (or Fenwick/Segment Trees) essential for CP.


if __name__ == "__main__":
    solve()
