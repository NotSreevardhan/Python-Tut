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
    mini = int(1e9+7)
    a,b = -1,-1
    for ind , val in enumerate(arr , start = 1):
        if ind == n:
            if (mini > abs(val - arr[0])):
                a = ind
                b = 1
                mini = abs(val - arr[0])
                break
            break
        if(mini > abs(val - arr[ind])):
            a = ind + 1
            b = ind
            mini = abs(val - arr[ind])
    print(a,b)

def solve1():
    n = int(input())
    arr = list(map(int, input().split()))
    _, a, b = min((abs(arr[i] - arr[i - 1]), i + 1, (i - 1) % n + 1) for i in range(n))
    print(a, b)
if __name__ == "__main__":
    solve1()
    #solve()