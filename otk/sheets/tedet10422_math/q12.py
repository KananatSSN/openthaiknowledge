"""ข้อ 12 — 5595 − 1867 = 3728.

``check`` calculates digit by digit; g lists the tens digits that can be read below and in the result."""
from itertools import product

PARAMS = {'g': (6, 2)}
ANSWER = 30
VARIANTS = [{'g': (6, 3)}]


def solve(g=(6, 2)):
    good = [a + b + c + d for a, b, c, d in product(range(10), repeat=4) if 1000 * a + 505 + 10 * b - (1007 + 100 * c + 10 * g[0]) == 3700 + 10 * g[1] + d]
    assert len(good) == 1
    return good[0]


def check(g=(6, 2)):
    d = 15 - 7
    b = (g[0] + g[1] + 1) % 10
    lend = g[0] + g[1] + 1 > 9
    c = next(c for c in range(10) if (5 - lend - c) % 10 == 7)
    a = 3 + 1 + (5 - lend - c < 0)
    return a + b + c + d

