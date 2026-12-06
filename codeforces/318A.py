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
    n , k = map(int,(input().split()))
    mid = (n + 1) // 2
    if k <= mid:
        print(2*k - 1)
    else:
        print(2*(k-mid))

def solve1():
    n, k = map(int, input().split())
    mid = (n + 1) // 2
    print(2 * k - 1 if k <= mid else 2 * (k - mid))

if __name__ == "__main__":
    solve()
    #solve1()