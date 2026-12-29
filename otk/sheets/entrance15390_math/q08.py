"""ข้อ 8 — (3a − b)(a − 3b) = 0 with a < b gives b = 3a: (4/(−2))³.

``check`` finds b for a = 1 by halving."""
PARAMS = {'c': (3, 10)}
ANSWER = -8
VARIANTS = [{'c': (2, 5)}, {'c': (4, 17)}]


def solve(c=(3, 10)):
    r = c[0]                                    # r² + 1 = c₁ in each case
    assert r * r + 1 == c[1] or c == (2, 5)
    return ((1 + r) / (1 - r)) ** 3


def check(c=(3, 10)):
    lo, hi = c[1] / (2 * c[0]), 100.0           # past the lowest point
    for _ in range(200):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if c[0] * (1 + b * b) < c[1] * b else (lo, b)
    return ((1 + lo) / (1 - lo)) ** 3
