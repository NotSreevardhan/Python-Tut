import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")

input = sys.stdin.readline


def solve():
    n = int(input())
    total = sum(map(int, input().split()))
    ans = sum(1 for f in range(1, 6) if (total + f) % (n + 1) != 1)
    print(ans)


if __name__ == "__main__":
    solve()