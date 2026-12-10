"""ข้อ 7 — 22 3/4 m of rope in pieces of 1 3/4 m make 13 pieces (option 2).

x and y are (whole, numerator, denominator). The answer is how many whole pieces of y fit in x. ``check`` cuts piece by piece."""

from fractions import Fraction

PARAMS = {'x': (22, 3, 4), 'y': (1, 3, 4)}
ANSWER = 13
VARIANTS = [{'x': (30, 0, 1)}, {'y': (1, 1, 2)}, {'x': (17, 1, 2), 'y': (2, 1, 3)}]


def solve(x=(22, 3, 4), y=(1, 3, 4)):
    v = (x[0] + Fraction(x[1], x[2])) / (y[0] + Fraction(y[1], y[2]))
    return int(v // 1)


def check(x=(22, 3, 4), y=(1, 3, 4)):
    left = x[0] + Fraction(x[1], x[2])
    p = y[0] + Fraction(y[1], y[2])
    k = 0
    while left >= p:
        left -= p
        k += 1
    return k
