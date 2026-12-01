import os
import sys
from collections import deque

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")


def solve():
    """
    CHAPTER 4.2: Tuples & Double-Ended Queues (collections.deque)
    GOAL: Use immutable tuples for fixed records/pairs and `deque` for O(1)
          queues, stacks, and BFS traversals.
    PREREQUISITES: Chapter 4.1 (lists).
    """

    # ---------------------------------------------------------
    # 1. TUPLES: IMMUTABLE LISTS
    # ---------------------------------------------------------
    # A tuple uses parentheses `( )` instead of `[ ]`.
    # Once created, you CANNOT add, remove, or change its elements.
    point = (3, 7)
    rgb = (255, 128, 0)

    print("Point:", point, "| x:", point[0], "| y:", point[1])

    # Single-element tuple gotcha: MUST include a trailing comma!
    not_a_tuple = (5)      # Just the integer 5
    real_tuple = (5,)      # A tuple of length 1
    print("Type of (5):", type(not_a_tuple), "| Type of (5,):", type(real_tuple))

    # ---------------------------------------------------------
    # 2. PACKING, UNPACKING & SWAPPING
    # ---------------------------------------------------------
    # Unpack tuple (or list) elements directly into separate variables:
    x, y = point
    print(f"Unpacked x={x}, y={y}")

    # Extended unpacking with `*` (collects remaining items into a list):
    nums = (10, 20, 30, 40, 50)
    first, *middle, last = nums
    print(f"first={first}, middle={middle}, last={last}")

    # Looping over a list of pairs (very common for graph edges or coordinates):
    edges = [(1, 2), (2, 3), (3, 4)]
    for u, v in edges:
        print(f"Edge from {u} to {v}")

    # ---------------------------------------------------------
    # 3. WHY USE TUPLES INSTEAD OF LISTS?
    # ---------------------------------------------------------
    # 1) Safety: Protects fixed data (like coordinates) from accidental edits.
    # 2) Hashability: Because tuples are immutable, they CAN be stored inside
    #    a `set` or used as keys in a `dict` (e.g., visited grid cells `(r, c)`).
    #    Lists CANNOT be put in a set!

    # ---------------------------------------------------------
    # 4. collections.deque (Fast Queue & Double-Ended Queue)
    # ---------------------------------------------------------
    # Remember: `list.pop(0)` is slow O(N) because every item shifts left.
    # `deque` ("deck") lets you add and remove from BOTH ends in O(1) time!
    dq = deque([10, 20, 30])

    dq.append(40)           # Add to RIGHT end -> deque([10, 20, 30, 40])
    dq.appendleft(5)        # Add to LEFT end  -> deque([5, 10, 20, 30, 40])
    print("Deque after appends:", dq)

    right_val = dq.pop()        # Remove from RIGHT -> 40
    left_val = dq.popleft()     # Remove from LEFT  -> 5
    print(f"Popped right={right_val}, left={left_val} -> {dq}")

    # Standard FIFO Queue pattern (used in BFS):
    queue = deque()
    queue.append("Node A")      # Enqueue
    queue.append("Node B")
    while queue:
        current = queue.popleft()  # Dequeue in O(1)
        print("Processing:", current)

    # =========================================================
    # DEEP DIVE (Optional — C++ Comparison & Complexity)
    # =========================================================
    # 1. `tuple` vs C++ `std::pair` / `std::tuple`:
    #    - Tuples compare lexicographically element-by-element (`(1, 5) < (2, 0)`
    #      is True), making them ideal for sorting multi-key records or pushing
    #      `(distance, node)` into a `heapq` priority queue.
    #    - Tuples have lower memory overhead than lists (no over-allocated buffer).
    # 2. `collections.deque` vs C++ `std::deque` / `std::queue`:
    #    - Implemented internally as a doubly-linked list of fixed-size blocks
    #      (64 pointers per block in CPython).
    #    - `append`, `appendleft`, `pop`, `popleft`: O(1) worst-case.
    #    - Random access `dq[i]` in the middle: O(N) (slower than `list[i]`,
    #      unlike C++ `std::deque` which offers O(1) indexed access).
    #    - `deque(maxlen=k)` automatically evicts the oldest element when full—
    #      useful for fixed-size sliding history buffers.


if __name__ == "__main__":
    solve()
