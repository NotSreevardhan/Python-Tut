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
    CHAPTER 1.2: Strings Basics, Escape Characters & f-Strings
    GOAL: Build, format, measure, and clean text cleanly.
    PREREQUISITES: Chapter 1.1 (variables and type casting).
    """

    # ---------------------------------------------------------
    # 1. CREATING STRINGS & ESCAPE CHARACTERS
    # ---------------------------------------------------------
    single = 'Hello'
    double = "World"

    # Use backslash `\` for special characters inside strings:
    # \n = new line, \t = tab, \" = literal double quote, \\ = literal backslash
    print("Line 1\nLine 2")
    print("Col1\tCol2")
    print("He said, \"Python \\is\\ clean.\"\"")

    # Raw strings (prefix `r`) ignore backslashes — useful for file paths or regex:
    print(r"C:\new_folder\\test.txt")

    # ---------------------------------------------------------
    # 2. JOINING, REPEATING & MEASURING LENGTH
    # ---------------------------------------------------------
    greeting = single + " " + double      # Concatenation with `+`
    separator = "-" * 15                  # Repetition with `*`
    print(separator)
    print(greeting)
    print("Length of greeting:", len(greeting))  # len() counts characters (11)
    print(separator)

    # ---------------------------------------------------------
    # 3. f-STRINGS (Formatted String Literals — Best Way to Format)
    # ---------------------------------------------------------
    # Put `f` before the opening quote, and place variables or expressions inside { }.
    # No str() conversion needed!
    name = "X"
    solved = 14
    total = 100
    print(f"{name} has solved {solved}/{total} problems")

    print(name       , "h sd" , solved ,"/",total, "problems." , sep="" , end="XXXX")

    # Number formatting inside f-strings: (Rounds off)
    pi = 3.1415925535
    print(f"2 decimal places: {pi:.2f}")        # 3.14
    print(f"6 decimal places: {pi:.6f}")        # 3.141593

    num = 17
    print(f"Zero-padded to 4 digits: {num:04d}")  # 0007
    print(f"In binary: {num:b} | In hex: {num:x}")  # 111 | 7

    # ---------------------------------------------------------
    # 4. ESSENTIAL STRING CLEANUP & CASE METHODS
    # ---------------------------------------------------------
    raw_input = "   P   yThOn PrOgRaMmInG   \n  xx   \n"

    # strip() removes leading & trailing whitespace (spaces, tabs, \n):
    clean = raw_input.strip()
    print(f"Stripped: '{clean}'")
    print("Lowercase:", clean.lower())          # python programming
    print("Uppercase:", clean.upper())          # PYTHON PROGRAMMING

    # =========================================================
    # DEEP DIVE (Optional — C++ & Performance Notes)
    # =========================================================
    # 1. Strings are IMMUTABLE: Unlike C++ `std::string` where `s[0] = 'X'` mutates
    #    the buffer in-place, Python strings cannot be modified after creation.
    #    Every `+` concatenation allocates a brand-new string object.
    # 2. `len(s)` is O(1): CPython stores the character count inside the string
    #    object header, just like `std::string::size()`.
    # 3. CP Precision Tip: When a problem asks for "6 decimal places" (e.g., geometry
    #    or probability), always use `print(f"{ans:.6f}")` rather than `round(ans, 6)`,
    #    because `round(1.500000, 6)` prints `1.5` instead of `1.500000`.


if __name__ == "__main__":
    solve()
