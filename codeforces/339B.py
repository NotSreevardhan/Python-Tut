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
    n , m = map(int,(input().split()))
    curr = 1
    res = 0
    for ind , val in enumerate(map(int, input().split())):
        if val >= curr:
            res += val - curr
            curr = val
        else:
            res += n - curr + val
            curr = val
    print(res)

def solve1():
    n, m = map(int, input().split())
    curr = 1
    res = 0

    for val in map(int, input().split()):
        res += (val - curr) % n
        curr = val

    print(res)


if __name__ == "__main__":
    solve()
    #solve1()