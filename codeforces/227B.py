import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")

# Fast line-by-line input (keep this after the file redirection block)
input = sys.stdin.readline


def solve():
    n = int(input())
    arr = list(map(int, input().split()))

    # 1-based position lookup table
    pos = [0] * n
    for idx, val in enumerate(arr):
        pos[val-1] = idx+1

    m = int(input())
    queries = list(map(int, input().split()))

    vasya = 0
    petya = 0
    for q in queries:
        vasya += pos[q-1]
        petya += n - pos[q-1] + 1

    print(vasya, petya)


if __name__ == "__main__":
    solve()