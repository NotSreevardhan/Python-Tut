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
    CHAPTER 0.1: Your First Python Program, Comments & Indentation
    GOAL: Understand how Python reads code and displays text on the screen.
    PREREQUISITES: None (Absolute Ground Zero).
    """

    # ---------------------------------------------------------
    # 1. DISPLAYING OUTPUT WITH print()
    # ---------------------------------------------------------
    # A program is a list of instructions executed from top to bottom.
    # print() tells Python to display whatever is inside the parentheses.

    print("Hello, World!")
    print("Welcome to Python.")

    # Python runs one line at a time, in order:
    print("Step 1: Wake up")
    print("Step 2: Write code")
    print("Step 3: Test it")

    # ---------------------------------------------------------
    # 2. COMMENTS (Notes for Humans)
    # ---------------------------------------------------------
    # Any line starting with '#' is a comment.
    # Python ignores comments when running your code.
    # Use them to explain WHY you wrote something.

    print("This line runs.")  # You can also put a comment at the end of a line.
    # print("This line will NOT run because it is commented out.")

    # ---------------------------------------------------------
    # 3. MULTI-LINE TEXT (Triple Quotes)
    # ---------------------------------------------------------
    # To print multiple lines without calling print() repeatedly,
    # wrap your text in triple quotes: """ ... """

    print("""
Line A
Line B
Line C
""")
    print("Line D")
    print("Line D" , end="\n" , sep=" ")
    print("Line X", "Line Z" , end="xxx\n" , sep=" Hello ")
    print("Line Y")

    # =========================================================
    # DEEP DIVE (Optional — For C++ Developers & Future Review)
    # =========================================================
    # - Unlike C++, Python does NOT require a `main()` function or `#include`
    #   headers to run a script, nor does it use semicolons `;` at line ends.
    # - Python uses indentation (4 spaces by convention) to group code blocks
    #   instead of `{ }` curly braces. Adding unexpected leading spaces causes
    #   an `IndentationError`.
    # - Source (.py) is compiled into bytecode (.pyc) and executed by the
    #   CPython virtual machine (or JIT-compiled at runtime under PyPy3).


if __name__ == "__main__":
    solve()
