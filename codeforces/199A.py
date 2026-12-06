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
    ls = [0,0,0,1]
    n = int(input())
    while True:
        if n == 0:
            print(0,0,0)
            break
        elif n == 1:
            print(0,0,1)
            break
        elif n == 2:
            print(0,1,1)
            break
        elif ls[len(ls)-1] == n:
            print(ls[len(ls)-3],ls[len(ls)-3],ls[len(ls)-4])
            break
        else:
            ls.append(ls[len(ls)-1] + ls[len(ls)-2])

if __name__ == "__main__":
    solve()