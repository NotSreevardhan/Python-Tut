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
    n, m = map(int, input().split())
    ar = list(map(int, input().split()))

    max_rounds = -1
    ans_idx = 1
    for i, x in enumerate(ar, start=1):
        rounds = (x + m - 1) // m
        if rounds >= max_rounds:
            max_rounds = rounds
            ans_idx = i
    print(ans_idx)

if __name__ == "__main__":
    solve()