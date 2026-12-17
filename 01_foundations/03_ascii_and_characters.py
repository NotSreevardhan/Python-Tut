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
    CHAPTER 1.3: ASCII, Unicode & Character Arithmetic
    GOAL: Convert between characters and integer codes, and inspect character types.
    PREREQUISITES: Chapter 1.2 (strings).
    """

    # ---------------------------------------------------------
    # 1. HOW CHARACTERS ARE STORED (ASCII & UNICODE)
    # ---------------------------------------------------------
    # Computers only store numbers. Every character has an official integer code:
    #   '0' to '9'  ->  48 to 57
    #   'A' to 'Z'  ->  65 to 90
    #   'a' to 'z'  ->  97 to 122
    #   ' ' (space) ->  32
    #
    # Note: Python has NO separate `char` type—a single character is just a `str`
    # of length 1.

    # ---------------------------------------------------------
    # 2. ord() AND chr() — CONVERTING CHAR <-> INTEGER
    # ---------------------------------------------------------
    # ord(ch): Character -> Integer code (think: "ordinal")

    print(ord('a') , ord('A'))
    print(chr(ord('q') - (ord('a') - ord('A'))))
    print(chr((ord('q') - ord('a')) + ord('A')))

    #print(int(ord(chr(ord(input())))))
    #print(type(ord(chr(ord(input())))))
    #print(input())
    #print(ord(input()))
    #print(chr(ord(input())))
    #print(type(chr(ord(input()))))

    print("ord('A'):", ord("A"))        # 65
    print("ord('a'):", ord("a"))        # 97
    print("ord('0'):", ord("0"))        # 48

    # chr(num): Integer code -> Character
    print("chr(65):", chr(65))          # 'A'
    print("chr(97):", chr(97))          # 'a'
    print("chr(48):", chr(48))          # '0'

    # ---------------------------------------------------------
    # 3. CHARACTER MATH (Crucial for DSA & CP)
    # ---------------------------------------------------------
    # Because letters are consecutive numbers, you can do arithmetic with ord():

    # Map 'a'..'z' to 0..25 (used for frequency arrays of size 26):
    ch = "d"
    alphabet_index = ord(ch) - ord("a")
    print(f"Index of '{ch}' (0-based):", alphabet_index)  # 3

    # Convert 0..25 back to 'a'..'z':
    back_to_char = chr(ord("m") + 3)
    print("Index 3 back to char:", back_to_char)          # 'd'

    # Convert digit character '7' to integer 7 without int():
    digit_ch = "7"
    digit_val = ord(digit_ch) - ord("0")
    print("Digit value:", digit_val)                      # 7

    # Uppercase <-> Lowercase via ASCII offset (97 - 65 = 32):
    upper_g = "G"
    lower_g = chr(ord(upper_g) + 32)
    print(f"'{upper_g}' -> '{lower_g}'")                  # 'G' -> 'g'

    # ---------------------------------------------------------
    # 4. CHECKING CHARACTER CATEGORIES
    # ---------------------------------------------------------
    print("'a'.isalpha():", "a".isalpha())      # True  (letter)
    print("'7'.isdigit():", "7".isdigit())      # True  (digit 0-9)
    print("'a7'.isalnum():", "a7".isalnum())    # True  (letters or digits only)
    print("'A'.isupper():", "A".isupper())      # True
    print("'z'.islower():", "z".islower())      # True
    print("' '.isspace():", " ".isspace())      # True

    # =========================================================
    # DEEP DIVE (Optional — C++ & Unicode Details)
    # =========================================================
    # 1. In C++, `'d' - 'a'` works directly because `char` is an 8-bit integer type.
    #    In Python, `'d' - 'a'` raises `TypeError` because both are `str`. You must
    #    explicitly call `ord('d') - ord('a')`.
    # 2. Python 3 strings are full Unicode (UTF-8 / flexible internal representation),
    #    so `ord()` and `chr()` work up to code point 1,114,111 (including emojis,
    #    e.g., `ord('🚀') == 128640`).
    # 3. String comparisons like `'a' < 'b'` compare character-by-character using
    #    their `ord()` values (lexicographical order). Note that `'Z' < 'a'` is True
    #    because 90 < 97!


if __name__ == "__main__":
    solve()
