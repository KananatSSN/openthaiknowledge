"""ข้อ 1 — 4 litres in boxes of 2/5 litre fill 10 boxes (option 3).

x and y are (whole, numerator, denominator). The answer is how many whole pieces of y fit in x. ``check`` cuts piece by piece."""

from fractions import Fraction

PARAMS = {'x': (4, 0, 1), 'y': (0, 2, 5)}
ANSWER = 10
VARIANTS = [{'y': (0, 1, 4)}, {'x': (6, 0, 1)}, {'x': (3, 0, 1), 'y': (0, 3, 8)}]


def solve(x=(4, 0, 1), y=(0, 2, 5)):
    v = (x[0] + Fraction(x[1], x[2])) / (y[0] + Fraction(y[1], y[2]))
    return int(v // 1)


def check(x=(4, 0, 1), y=(0, 2, 5)):
    left = x[0] + Fraction(x[1], x[2])
    p = y[0] + Fraction(y[1], y[2])
    k = 0
    while left >= p:
        left -= p
        k += 1
    return k
