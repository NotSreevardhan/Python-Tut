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
    CHAPTER 2.2: Loops (while, for, range, break & continue)
    GOAL: Repeat actions cleanly, iterate over number ranges and strings,
          and process T test cases.
    PREREQUISITES: Chapter 2.1 (conditionals).
    """

    # ---------------------------------------------------------
    # 1. THE `while` LOOP (Repeats while a condition stays True)
    # ---------------------------------------------------------
    count = 1
    while count <= 5:
        print("while count:", count)
        count += 1  # Crucial: update the variable so the loop eventually stops!

    # ---------------------------------------------------------
    # 2. THE `for` LOOP WITH range()
    # ---------------------------------------------------------
    # range(stop) generates numbers from 0 up to stop - 1 (stop is EXCLUDED):
    print("\n--- range(5) -> 0, 1, 2, 3, 4 ---")
    for i in range(5):
        print(i, end=" ")
    print()

    # range(start, stop) generates numbers from start up to stop - 1:
    print("\n--- range(2, 6) -> 2, 3, 4, 5 ---")
    for i in range(2, 6):
        print(i, end=" ")
    print()

    # range(start, stop, step) jumps by `step` each iteration:
    print("\n--- Even numbers 0..10 using step=2 ---")
    for i in range(0, 11, 2):
        print(i, end=" ")
    print()

    # Counting backwards using a negative step:
    print("\n--- Countdown 5..1 ---")
    for i in range(5, 0, -1):
        print(i, end=" ")
    print()

    # ---------------------------------------------------------
    # 3. LOOPING DIRECTLY OVER CHARACTERS IN A STRING
    # ---------------------------------------------------------
    # In Python, a `for` loop can step through each character of a string directly:
    word = "CODE"
    print(word[0])

    for i in range(len(word)):
        print(word[i], end=" ")
        print(i , word[i])

    for i , ch in enumerate(word):
        print("Char:", i , ch)

    # ---------------------------------------------------------
    # 4. `break`, `continue`, AND `pass`
    # ---------------------------------------------------------
    # - break:    Immediately exits the entire loop.
    # - continue: Skips the rest of the current iteration and jumps to the next one.
    # - pass:     Does nothing (a placeholder when syntax requires a body).

    print("\n--- break & continue demo ---")
    for num in range(1, 10):
        if num == 3:
            continue   # Skip printing 3
        if num == 7:
            break      # Stop the loop completely when num reaches 7
        print(num, end=" ")
    print()
    print()

    for i in range (0, 10):
        if i%2 == 0:
            continue
            print("World", end=" ")
        print(i, end=" ")


    print()
    print()

    for i in range (0, 10):
        if i%2 == 0:
            pass
            print("World", end=" ")
        if i%3 == 0:
            continue
        print(i, end=" ")

    print()

    for i in range(10):
        x = 4
        x += 1
    print(x)


    # ---------------------------------------------------------
    # 5. PRACTICAL PATTERN: SUMMING NUMBERS & TEST CASE LOOPS
    # ---------------------------------------------------------
    # Example: Sum of numbers from 1 to 10
    total = 0
    for i in range(1, 11):
        total += i
    print("Sum 1..10:", total)

    for i in range(1, 5):
        for j in range(1, 5):
            print(i,end="")
        print()


    # Competitive Programming Standard Test-Case Loop:
    # Use `_` as the loop variable name when you don't need the counter value:
    # t = int(input())
    # for _ in range(t):
    #     a, b = map(int, input().split())
    #     print(a + b)

    # =========================================================
    # DEEP DIVE (Optional — C++ Comparison & Internals)
    # =========================================================
    # 1. C++ `for (int i = 0; i < n; i++)` == Python `for i in range(n):`.
    #    C++ `for (int i = n - 1; i >= 0; i--)` == Python `for i in range(n - 1, -1, -1):`.
    # 2. `range()` is LAZY (O(1) memory): `range(10**12)` does NOT allocate a
    #    trillion integers in RAM—it computes each next integer on demand.
    # 3. `for ... else`: Python loops have an optional `else:` block that runs
    #    ONLY if the loop finished naturally WITHOUT hitting a `break` statement
    #    (handy for prime checks or search flags without an extra boolean variable).
    # 4. Performance Note: A pure Python `for` loop executes ~10^7 iterations/sec
    #    in CPython (vs ~10^9 in C++). Always select PyPy3 on Codeforces for
    #    loop-heavy O(N log N) or O(N^2) solutions.


if __name__ == "__main__":
    solve()
