"""ข้อ 19 — Each picture has 3, 6, 9, … triangles more: 1 + 3 · 190.

``check`` lets the picture grow on every open side; n is the number of the picture."""
PARAMS = {'n': 20}
ANSWER = 571
VARIANTS = [{'n': 10}]


def solve(n=20):
    return 1 + 3 * n * (n - 1) // 2


def check(n=20):
    now = {(0, 0, 0)}                         # place on the slanted grid, 0 points up and 1 down
    for _ in range(n - 1):
        new = set()
        for x, y, d in now:
            new |= {(x, y, 1), (x - 1, y, 1), (x, y - 1, 1)} if d == 0 else {(x, y, 0), (x + 1, y, 0), (x, y + 1, 0)}
        now |= new
    return len(now)

