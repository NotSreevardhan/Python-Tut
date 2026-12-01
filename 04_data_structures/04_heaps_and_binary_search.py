import os
import sys
import heapq
import bisect

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")


def solve():
    """
    CHAPTER 4.4: Priority Queues (heapq) & Binary Search (bisect)
    GOAL: Retrieve min/max in O(log N) and binary search sorted lists in O(log N).
    """

    # 1. MIN-HEAP WITH heapq (operates directly on a Python list)
    min_heap = []
    heapq.heappush(min_heap, 30)
    heapq.heappush(min_heap, 10)
    heapq.heappush(min_heap, 20)
    heapq.heappush(min_heap, 5)

    print("Smallest (min_heap[0]):", min_heap[0])           # 5
    smallest = heapq.heappop(min_heap)
    print("Popped:", smallest, "| Next:", min_heap[0])      # 5 | 10

    raw_nums = [40, 15, 25, 5, 35]
    heapq.heapify(raw_nums)                                 # O(N) in-place
    print("Heapified:", raw_nums, "| Min:", raw_nums[0])

    # 2. MAX-HEAP TRICK (negate numbers on push & pop)
    max_heap = []
    for val in [12, 45, 7, 30]:
        heapq.heappush(max_heap, -val)
    print("Max-heap pop:", -heapq.heappop(max_heap))        # 45

    # 3. TUPLES IN A HEAP (Priority + Data, e.g., Dijkstra)
    pq = []
    heapq.heappush(pq, (10, "Node_B"))
    heapq.heappush(pq, (4, "Node_A"))
    while pq:
        dist, node = heapq.heappop(pq)
        print(f"Popped: dist={dist}, node={node}")

    # 4. BINARY SEARCH ON SORTED LISTS (bisect)
    sorted_arr = [10, 20, 20, 20, 35, 50]
    left_idx = bisect.bisect_left(sorted_arr, 20)           # lower_bound -> 1
    right_idx = bisect.bisect_right(sorted_arr, 20)         # upper_bound -> 4
    print("bisect_left(20):", left_idx, "| bisect_right(20):", right_idx)
    print("Count of 20:", right_idx - left_idx)             # 3

    target = 35
    pos = bisect.bisect_left(sorted_arr, target)
    exists = (pos < len(sorted_arr)) and (sorted_arr[pos] == target)
    print(f"Does {target} exist?:", exists)                 # True

    # DEEP DIVE (C++ STL Comparison & Complexities):
    # - heapify: O(N); heappush / heappop: O(log N); min_heap[0]: O(1).
    # - If tuple priorities can tie and payload is not comparable, push
    #   (priority, tie_breaker_id, payload) to avoid TypeError.
    # - bisect_left / bisect_right are O(log N) comparisons (like lower_bound /
    #   upper_bound). Avoid bisect.insort() in loops as list shifting is O(N).


if __name__ == "__main__":
    solve()
