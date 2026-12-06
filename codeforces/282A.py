import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")


def solve():
    res = 0
    for _ in range(int(input().strip())):
        st = input().strip()
        if st[1] == '+':
            res += 1
        else:
            res -= 1
    print(res)

if __name__ == "__main__":
    solve()
