import os
import sys
from collections import defaultdict

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_PATH = os.path.join(ROOT_DIR, "Input.txt")
OUTPUT_PATH = os.path.join(ROOT_DIR, "Output.txt")

if os.path.exists(INPUT_PATH):
    sys.stdin = open(INPUT_PATH, "r")
    sys.stdout = open(OUTPUT_PATH, "w")

input = sys.stdin.readline

def solve():
    n = int(input())
    st = input().strip()
    mp = defaultdict(int)
    for ch in st:
        mp[ch] += 1
    res = ""
    for ch , val in mp.items():
        if val%n != 0:
            print(-1)
            return 0
    for i in range(n):
        print(x for x in mp.keys(), sep="" , end="")
    print(res)
    return 0
if __name__ == "__main__":
    solve()