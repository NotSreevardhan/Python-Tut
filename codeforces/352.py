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
    zeros , fives = 0, 0
    for val in map(int, input().split()):
        if val == 0:
            zeros += 1
        else:
            fives += 1
    if zeros == 0:
        print("-1")
    elif fives < 9:
        print("0")
    else:
        s = ""
        while (fives >= 9):
            s += '555555555'
            fives -= 9
        while(zeros):
            s+= '0'
            zeros -= 1

        reversed(s)
        print(s)


if __name__ == "__main__":
    solve()