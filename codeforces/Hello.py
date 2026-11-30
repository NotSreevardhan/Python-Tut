import os
import sys

# Automatically uses input.txt/output.txt locally, and standard stdin/stdout on Codeforces
if os.path.exists("Input.txt"):
    sys.stdin = open("Input.txt", "r")
    sys.stdout = open("Output.txt", "w")

def solve():
    s = input()
    x = s[0]
    lists = [4,5,56,9]
    print(s , x , lists , sep=" and ")

if __name__ == '__main__':
    solve()