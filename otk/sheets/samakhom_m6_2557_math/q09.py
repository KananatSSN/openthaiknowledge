"""ข้อ 9 — the mean of X is 85/17 = 5, and the line goes through the means: Y = 153/17 = 9.

``sx`` and ``sy`` are the sums and ``x`` the 5; at another x the data would not be enough. ``check`` fits lines with different slopes."""
from fractions import Fraction

PARAMS = {'sx': 85, 'sy': 153, 'x': 5}
ANSWER = 9
VARIANTS = [{'sy': 34}, {'sx': 34, 'x': 2}, {'x': 6}]


def solve(sx, sy, x):
    return Fraction(sy, 17) if 17 * x == sx else 'ข้อมูลไม่เพียงพอ'


def check(sx, sy, x):
    seen = set()
    for slope in (-1, 0, 3):
        X = [Fraction(sx, 17) + k for k in range(-8, 9)]
        Y = [Fraction(sy, 17) + slope * k + (k * k - 24) for k in range(-8, 9)]
        assert sum(X) == sx and sum(Y) == sy
        sxx, sxy = sum(u * u for u in X), sum(u * v for u, v in zip(X, Y))
        b = (17 * sxy - sx * sy) / (17 * sxx - sx * sx)
        seen.add((sy - b * sx) / 17 + b * x)
    return seen.pop() if len(seen) == 1 else 'ข้อมูลไม่เพียงพอ'
