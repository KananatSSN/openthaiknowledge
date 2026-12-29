"""ข้อ 40 — The shares are 30, 20, 10, 20, 20%: −1.2 − 0.6 + 0.1 + 0.4 + 0.6 = −0.7.

``check`` writes out ten observations."""
PARAMS = {'first': -4}
ANSWER = -0.7
VARIANTS = [{'first': -5}]


def solve(first=-4):
    return 0.3 * first - 0.6 + 0.1 + 0.4 + 0.6


def check(first=-4):
    X, C = (first, -3, 1, 2, 3), (30, 50, 60, 80, 100)
    v = [next(x for x, c in zip(X, C) if 10 * k < c) for k in range(10)]
    return sum(v) / 10
