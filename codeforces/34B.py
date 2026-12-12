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
    n , m = map(int ,input().split())
    arr = list(map(int ,input().split()))
    arr.sort()
    res = 0
    for ind, val in enumerate(arr,start=1):
        if ind > m or val >= 0:
            break
        else:
            res += val
    print(res*-1)


if __name__ == "__main__":
    solve()