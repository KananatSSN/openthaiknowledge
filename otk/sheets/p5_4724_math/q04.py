"""ข้อ 4 — 8 3/4 m of string at 7/12 m a box ties 15 boxes (option 3).

x and y are (whole, numerator, denominator). The answer is how many whole pieces of y fit in x. ``check`` cuts piece by piece."""

from fractions import Fraction

PARAMS = {'x': (8, 3, 4), 'y': (0, 7, 12)}
ANSWER = 15
VARIANTS = [{'y': (0, 5, 12)}, {'x': (10, 1, 2)}, {'x': (6, 0, 1), 'y': (0, 3, 8)}]


def solve(x=(8, 3, 4), y=(0, 7, 12)):
    v = (x[0] + Fraction(x[1], x[2])) / (y[0] + Fraction(y[1], y[2]))
    return int(v // 1)


def check(x=(8, 3, 4), y=(0, 7, 12)):
    left = x[0] + Fraction(x[1], x[2])
    p = y[0] + Fraction(y[1], y[2])
    k = 0
    while left >= p:
        left -= p
        k += 1
    return k
