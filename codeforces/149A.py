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
    k = int(input())
    arr = list(map(int, input().split()))
    arr.sort(reverse=True)
    count = 0
    months = 0
    flag = True
    for val in arr:
        if count >= k:
            print(months)
            flag = False
            break
        count += val
        months += 1
    if flag:
        print(-1)
if __name__ == "__main__":
    solve()