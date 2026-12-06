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
    mini =  int(1e9+7)
    ind = -1
    count = 0
    for i , val in enumerate(map(int, input().split()) , start=1):
        if mini == val:count += 1
        elif mini > val:
            count = 1
            mini = val
            ind = i
    print(ind if count == 1 else "Still Rozdil")

if __name__ == "__main__":
    solve()