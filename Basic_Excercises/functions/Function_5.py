"""
FUNCTION 5: Scope, Shadowing & How Values Are Passed (`id()`)
Stage 2 — Function Basics (No Data Structures Yet)

What This File Covers:
- Local scope (variables born inside a function) vs Global scope (top-level variables)
- Shadowing: assigning to a variable with the same name as a global creates a NEW local one
- `id(obj)`: inspecting Python's memory address to prove NO copy is made on function call
- Why `x = x + 1` inside a function does NOT change the caller's variable (`int` is immutable)
- The `global` keyword — and why returning the new value is cleaner

Mental Model (Sticky Notes on Objects):
- Variables in Python are sticky notes pointing to objects in memory, NOT C++ memory slots.
- Calling `f(num)` puts a second sticky note `x` on the SAME object (O(1), no copy!).
- Doing `x = x + 1` cannot alter the number `5` inside its sealed box, so Python makes a
  brand-new `6` and moves only the local `x` sticky note onto `6`.
- NOTE FOR LATER: Once we cover `list` and `dict` (open boxes that CAN be modified inside),
  we will compare in-place edits against reassignment.

Common Traps:
1. Expecting `inc(num)` (without `return`) to update `num` like C++ `void inc(int& x)`.
2. `UnboundLocalError`: writing `tax = tax + 1` inside a function without `global tax`
   (seeing `tax =` anywhere in the function makes Python treat `tax` as local everywhere in it).

Expected Input.txt:
5
"""

import sys
from pathlib import Path

for parent in Path(__file__).resolve().parents:
    if (parent / "Input.txt").exists():
        sys.stdin = open(parent / "Input.txt", "r")
        sys.stdout = open(parent / "Output.txt", "w")
        break

input = sys.stdin.readline

# Global variables live outside every function
tax = 10
counter = 0


# Approach 1 (Easy): Local scope & shadowing
def demo_shadowing():
    tax = 50  # Creates a brand-new LOCAL `tax`; global `tax` stays untouched
    print("Inside demo_shadowing, tax =", tax)


def approach_1_shadowing():
    print("Before call, global tax    =", tax)
    demo_shadowing()
    print("After call, global tax     =", tax)


# Approach 2 (Medium): Proving no copy is made using `id()`
# In CPython, `id(obj)` returns the object's actual memory address.
def try_to_bump(x):
    print("Inside (start) : x =", x, "| id =", id(x))
    x = x + 1  # `int` is immutable -> creates a new object with a NEW id
    print("Inside (end)   : x =", x, "| id =", id(x))


def approach_2_id_proof(n):
    print("Outside (start): n =", n, "| id =", id(n))
    try_to_bump(n)  # Notice `id(x)` at start MATCHES `id(n)` — no copy was made!
    print("Outside (end)  : n =", n, "| id =", id(n))


# Approach 3 (Best Practice): Return the updated value and reassign in the caller
def inc(x):
    return x + 1


def approach_3_return_update(n):
    val = n
    val = inc(val)
    print("After val = inc(val):", val)


# Approach 4 (Know It, Rarely Use It): Modifying a global with the `global` keyword
def bump_global_counter():
    global counter  # Tells Python: edit the top-level `counter`, do NOT make a local one
    counter += 1


# Uncommenting `broken_counter()` and calling it raises `UnboundLocalError`:
# def broken_counter():
#     counter = counter + 1  # Python marks `counter` local, so reading it first fails!


def approach_4_global_keyword():
    global counter
    counter = 0  # Reset for a clean run
    bump_global_counter()
    bump_global_counter()
    print("Global counter after 2 calls:", counter)


# --- BONUS VARIANTS ---

# Variant 1: Strings are also immutable — concatenation moves `text` to a new `id()`
def shout(text):
    print("Inside before:", text, "| id =", id(text))
    text = text + "!"
    print("Inside after :", text, "| id =", id(text))
    return text


def variant_1_string_id():
    word = "hello"
    print("Outside before:", word, "| id =", id(word))
    loud = shout(word)
    print("Outside after :", word, "| id =", id(word), "| returned:", loud)


# Variant 2: Same local variable name `x` in two functions never collides
def func_a():
    x = 100
    print("func_a x =", x)


def func_b():
    x = 200
    print("func_b x =", x)


def variant_2_isolated_locals():
    func_a()
    func_b()


# Variant 3: Tracking a count across a loop WITHOUT using `global`
def next_count(current, value):
    if value % 2 == 0:
        return current + 1
    return current


def variant_3_no_global_counter(n):
    evens = 0
    for i in range(1, n + 1):
        evens = next_count(evens, i)  # Pass current state in, get updated state back
    print(f"Even numbers from 1 to {n}:", evens)


def solve():
    n = int(input())
    print("=== Approach 1: shadowing ==="); approach_1_shadowing()
    print("=== Approach 2: id() proof ==="); approach_2_id_proof(n)
    print("=== Approach 3: return update ==="); approach_3_return_update(n)
    print("=== Approach 4: global keyword ==="); approach_4_global_keyword()
    print("=== Variant 1: string id() ==="); variant_1_string_id()
    print("=== Variant 2: isolated locals ==="); variant_2_isolated_locals()
    print("=== Variant 3: counter without global ==="); variant_3_no_global_counter(n)


if __name__ == "__main__":
    solve()
