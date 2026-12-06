import os
import sys
from math import isqrt

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")

input = sys.stdin.readline


def solve():
    a, b, c = map(int, input().split())
    x = isqrt(a * b // c)
    y = isqrt(a * c // b)
    z = isqrt(b * c // a)
    print(4 * (x + y + z))


if __name__ == "__main__":
    solve()