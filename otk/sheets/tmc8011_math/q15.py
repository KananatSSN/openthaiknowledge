"""ข้อ 15 — P(x) = (x² − 1)(x² − 4x − 1) has the roots ±1 and 2 ± √5, so the largest difference is 2 + √5 + 1 = 3 + √5.

``check`` finds the outer roots by bisection; k is the 4 of the coefficients −4 and 4."""
from math import sqrt

PARAMS = {'k': 4}
ANSWER = 3 + 5 ** 0.5
VARIANTS = [{'k': 2}]


def solve(k=4):
    roots = [1, -1, (k + sqrt(k * k + 4)) / 2, (k - sqrt(k * k + 4)) / 2]
    return max(roots) - min(roots)


def check(k=4):
    def p(x):
        return x ** 4 - k * x ** 3 - 2 * x * x + k * x + 1
    found, xs = [], [j / 40 + 0.0007 for j in range(-400, 401)]
    for a, b in zip(xs, xs[1:]):
        if p(a) * p(b) < 0:
            up = p(b) > 0
            for _ in range(80):
                x = (a + b) / 2
                a, b = (a, x) if (p(x) > 0) == up else (x, b)
            found.append(a)
    assert len(found) == 4
    return found[-1] - found[0]
