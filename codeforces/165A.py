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
    pts = []
    cols = defaultdict(list)  # x -> list of y's
    rows = defaultdict(list)  # y -> list of x's

    for _ in range(n):
        x, y = map(int, input().split())
        pts.append((x, y))
        cols[x].append(y)
        rows[y].append(x)

    # Replaces your custom struct {min_val, max_val} for each x and y
    y_bounds = {x: (min(ys), max(ys)) for x, ys in cols.items()}
    x_bounds = {y: (min(xs), max(xs)) for y, xs in rows.items()}

    ans = 0
    for x, y in pts:
        min_y, max_y = y_bounds[x]
        min_x, max_x = x_bounds[y]
        if min_y < y < max_y and min_x < x < max_x:
            ans += 1

    print(ans)

def solve1():
    n = int(input())
    pts = []
    inf = 10 ** 9
    y_bounds = defaultdict(lambda: [inf, -inf])
    x_bounds = defaultdict(lambda: [inf, -inf])

    for _ in range(n):
        x, y = map(int, input().split())
        pts.append((x, y))

        yb = y_bounds[x]
        if y < yb[0]:yb[0] = y
        if y > yb[1]:yb[1] = y

        xb = x_bounds[y]
        if x < xb[0]:xb[0] = x
        if x > xb[1]:xb[1] = x

    ans = sum(
        1
        for x, y in pts
        if y_bounds[x][0] < y < y_bounds[x][1] and x_bounds[y][0] < x < x_bounds[y][1]
    )
    print(ans)

if __name__ == "__main__":
    solve()
    #solve1()