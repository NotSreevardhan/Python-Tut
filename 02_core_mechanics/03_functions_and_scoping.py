import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")


# Helper functions are usually defined ABOVE solve() so solve() can call them.
def greet_user(name):
    x = 5
    print(f"Hello, {name}! Welcome to functions.")


def addx(a, b):
    return a + b


def min_and_max(a, b):
    if a < b:
        return a, b
    return b, a


def powerx(base, exponent=2):
    return base ** exponent


def solve():
    """
    CHAPTER 2.3: Functions, Return Values, Scope & Our Template Wrapper
    GOAL: Break code into reusable blocks, understand variable visibility,
          and finally understand how our `solve()` + `__name__` template works.
    PREREQUISITES: Chapters 2.1 & 2.2 (conditionals and loops).
    """

    # ---------------------------------------------------------
    # 1. DEFINING AND CALLING A FUNCTION (`def`)
    # ---------------------------------------------------------
    # A function is a named block of code that runs only when you call it.
    # It helps you avoid repeating the same logic in multiple places.
    greet_user("Sreevardhan")
    greet_user("NotSreevardhan")

    # ---------------------------------------------------------
    # 2. PARAMETERS vs. RETURN VALUES
    # ---------------------------------------------------------
    # - Parameters: inputs passed inside parentheses, e.g., `add(3, 5)`.
    # - `return`: sends a result back to the caller and immediately exits
    #   the function.
    # - A function without `return` automatically returns `None`.
    result = addx(10, 25)
    print("10 + 25 =", result)

    # Returning multiple values (Python packs them as a tuple and unpacks them):
    smaller, larger = min_and_max(42, 17)
    print(f"Smaller: {smaller}, Larger: {larger}")

    # ---------------------------------------------------------
    # 3. DEFAULT PARAMETER VALUES
    # ---------------------------------------------------------
    # In `def power(base, exponent=2):`, `exponent` defaults to 2 if omitted:
    print("5 squared (default):", powerx(5))       # 25
    print("5 cubed (explicit):", powerx(5, 3))     # 125

    # ---------------------------------------------------------
    # 4. VARIABLE SCOPE (Local vs. Global)
    # ---------------------------------------------------------
    # - Local variable: created INSIDE a function; exists only while that
    #   function runs and cannot be accessed outside it.
    # - Global variable: created at the top level outside any function.
    # - Inside a function, you can READ global variables, but assigning to a
    #   variable creates a new local variable unless you declare `global x`.
    local_msg = "I only exist inside solve()"
    print(local_msg)

    # ---------------------------------------------------------
    # 5. DEMYSTIFYING OUR FILE TEMPLATE (`solve()` & `__name__`)
    # ---------------------------------------------------------
    # Look at the top and bottom of every file in this repo:
    #   1. `def solve():` wraps your main logic inside a function instead of
    #      leaving variables at the top level.
    #   2. `if __name__ == "__main__":` checks whether THIS file is being run
    #      directly (in which case `__name__` equals `"__main__"`), rather than
    #      being imported as a helper module by another file.
    #   3. In competitive programming, putting code inside `solve()` also makes
    #      CPython run faster because local variable lookups inside functions
    #      use fast array slots instead of global dictionary lookups!

    # =========================================================
    # DEEP DIVE (Optional — C++ Comparison & Gotchas)
    # =========================================================
    # 1. Pass-by-Object-Reference:
    #    - For immutable arguments (`int`, `float`, `str`, `tuple`), reassigning
    #      a parameter inside a function (`x = x + 1`) never changes the caller's
    #      variable (behaves like C++ pass-by-value).
    #    - For mutable arguments (`list`, `dict`, `set`), mutating methods like
    #      `arr.append(5)` DO modify the caller's original container in-place
    #      (behaves like passing a pointer/reference in C++).
    # 2. Classic Python Trap — Mutable Default Arguments:
    #    NEVER write `def f(arr=[]):` because the default list is created ONCE
    #    when the function is defined and shared across every call! Always write
    #    `def f(arr=None):` and initialize `if arr is None: arr = []` inside.
    # 3. `nonlocal` keyword: When defining a nested helper function inside
    #    `solve()` (e.g., `def dfs(u):`), use `nonlocal count` if `dfs` needs
    #    to reassign an integer/boolean variable declared in `solve()`.


if __name__ == "__main__":
    solve()
