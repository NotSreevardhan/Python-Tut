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
    m = int(input())
    brr = list(map(int, input().split()))
    gr = -1
    mini = -1
    cnt = 0
    maxi = -1
    for it in arr:
        for it1 in brr:
            if(it1%it == 0):
                gr = it1/it
                if(gr > mini):
                    mini = gr
                    cnt = 1
                    maxi = 1
                elif(gr == mini):
                    cnt += 1
                    maxi = max(maxi, cnt)
    print(maxi)

def solve1():
    n = int(input())
    arr = list(map(int, input().split()))
    m = int(input())
    brr = list(map(int, input().split()))

    # Generator versus List Compression
    ratios = [b // a for a in arr for b in brr if b % a == 0]
    print(ratios.count(max(ratios)))


if __name__ == "__main__":
    solve()
    #solve1()