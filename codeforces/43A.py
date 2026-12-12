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
    dic = defaultdict(lambda: 0)
    maxi = -1
    res = ""
    for i in range(n):
        lis = input().strip()
        dic[lis] += 1
        if(maxi < dic[lis]):
            maxi = dic[lis]
            res = lis
    print(res)

if __name__ == "__main__":
    solve()