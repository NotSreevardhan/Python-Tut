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
    arr = list(map(int, input().split()))
    tot = sum(arr)
    n = tot if n%tot == 0 else n%tot
    for i , it in enumerate(arr,start=1):
        n -= it
        if n <= 0:
            print(i)
            break

if __name__ == "__main__":
    solve()