"""
CHAPTER 0.1: Your First Python Program, Comments & Indentation
GOAL: Understand how Python reads a file and displays text on the screen.
PREREQUISITES: None (Absolute Ground Zero).
"""

# ---------------------------------------------------------
# 1. DISPLAYING OUTPUT WITH print()
# ---------------------------------------------------------
# A program is just a list of instructions executed from top to bottom.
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
# Python completely ignores comments when running your code.
# Use them to explain WHY you wrote something.

print("This line runs.")  # You can also put a comment at the end of a line.
# print("This line will NOT run because it is commented out.")


# ---------------------------------------------------------
# 3. MULTI-LINE TEXT (Triple Quotes)
# ---------------------------------------------------------
# If you want to print multiple lines without writing print() over and over,
# wrap your text in triple quotes: """ ... """

print("""
Line A
Line B
Line C
""")


# =========================================================
# DEEP DIVE (Optional — For C++ Developers & Future Review)
# =========================================================
# - Unlike C++, Python does NOT require a `main()` function or `#include` headers
#   to run a simple script, nor does it use semicolons `;` at the end of lines.
# - Python uses indentation (spaces at the start of a line) to group code blocks
#   instead of `{ }` curly braces. Never add random spaces at the start of a
#   top-level line, or Python will raise an `IndentationError`.
