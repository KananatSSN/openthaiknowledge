"""ข้อ 26 — 9 groups of three with 9 · 3 + 8 · 2 = 43 shared sides.

``check`` counts the free sides one by one; n is the number of hexagons."""
PARAMS = {'n': 27}
ANSWER = 76
VARIANTS = [{'n': 21}]


def solve(n=27):
    # a group of three touches itself 3 times and the next group twice
    assert n % 3 == 0
    groups = n // 3
    return 6 * n - 2 * (3 * groups + 2 * (groups - 1))


def check(n=27):
    cells, x = set(), 0
    while len(cells) < n:
        cells |= {(x, 0)} if x % 2 == 0 else {(x, 1), (x, -1)}
        x += 1
    return sum((x + a, y + b) not in cells for x, y in cells for a, b in ((0, 2), (0, -2), (1, 1), (1, -1), (-1, 1), (-1, -1)))

