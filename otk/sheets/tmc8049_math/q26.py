"""ข้อ 26 — The zeros are √28, √45, √75, √98 in order, and the set is [√28, √45] ∪ [√75, √98]: −28 + 45 − 75 + 98 = 40.

``check`` finds the ends by sign changes; n is the 7."""
from math import sqrt

PARAMS = {'n': 7}
ANSWER = 40
VARIANTS = [{'n': 11}]


def solve(n=7):
    # zeros 2√n and n√2 with 3√5 and 5√3
    a, b, c, d = sorted((4 * n, 2 * n * n, 45, 75))
    return -a + b - c + d


def check(n=7):
    def f(x):
        return ((x * x - (2 * sqrt(n) + n * sqrt(2)) * x + 2 * n * sqrt(2 * n))
                * (x * x - (3 * sqrt(5) + 5 * sqrt(3)) * x + 15 * sqrt(15)))
    ends, xs = [], [j / 50 + 0.0003 for j in range(0, 1200)]
    for a, b in zip(xs, xs[1:]):
        if f(a) * f(b) < 0:
            up = f(b) > 0
            for _ in range(60):
                x = (a + b) / 2
                a, b = (a, x) if (f(x) > 0) == up else (x, b)
            ends.append(a)
    assert len(ends) == 4 and f((ends[0] + ends[1]) / 2) < 0
    return round(-ends[0] ** 2 + ends[1] ** 2 - ends[2] ** 2 + ends[3] ** 2, 6)
