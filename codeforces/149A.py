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
    if k == 0:
        print(0)
        return
    for val in arr:
        count += val
        months += 1
        if count >= k:
            print(months)
            flag = False
            break
    if flag:
        print(-1)
if __name__ == "__main__":
    solve()