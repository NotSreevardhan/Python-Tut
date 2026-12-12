import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")

def solve():
    n, m = map(int, sys.stdin.readline().split())

    count = 0
    a = 0
    while a * a <= n:
        b = n - a * a
        if a + b * b == m:
            count += 1
        a += 1

    print(count)

if __name__ == "__main__":
    solve()