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
    st = list(input().strip())
    while st:
        if st[-1] == "1":
            st.pop()
        elif st[-2:] == ["1", "4"]:
            st.pop(); st.pop()
        elif st[-3:] == ["1", "4", "4"]:
            st.pop(); st.pop(); st.pop()
        else:
            print("NO")
            return
    print("YES")

def solve1():
    s = input().strip()
    ok = (
        s[0] == "1"
        and "444" not in s
        and all(ch in ("1", "4") for ch in s)
    )
    print("YES" if ok else "NO")

if __name__ == "__main__":
    solve()
    #solve1()