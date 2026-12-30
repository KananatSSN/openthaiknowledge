"""ข้อ 28 — Four first moves, then 14 places.

``check`` compares squares that share a square at one move; c is the column of the knight."""
from itertools import product

PARAMS = {'c': 2}
ANSWER = 14
VARIANTS = [{'c': 3}]


def solve(c=2):
    jumps = [(a, b) for a in (-2, -1, 1, 2) for b in (-2, -1, 1, 2) if abs(a) != abs(b)]
    places = {(c, 2)}
    for _ in range(2):
        places = {(x + a, y + b) for x, y in places for a, b in jumps if 1 <= x + a <= 8 and 1 <= y + b <= 8}
    return len(places - {(c, 2)})


def check(c=2):
    board = list(product(range(1, 9), repeat=2))


    def near(p, r):
        return (p[0] - r[0]) ** 2 + (p[1] - r[1]) ** 2 == 5


    return sum(any(near((c, 2), m) and near(m, p) for m in board) for p in board if p != (c, 2))

