import sys
from pathlib import Path

for parent in Path(__file__).resolve().parents:
    if (parent / "Input.txt").exists():
        sys.stdin = open(parent / "Input.txt", "r")
        sys.stdout = open(parent / "Output.txt", "w")
        break

input = sys.stdin.readline


def solve():
    n = int(input())

    for i in range(0 , n):
        for j in range(0 , n):
            print(f"({i},{j})" , end = " ")
        print()
    print()



if __name__ == "__main__":
    solve()
