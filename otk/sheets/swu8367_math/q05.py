"""ข้อ 5 — 2(k − 3) = 3(k − 7) birds gives k = 15 buffaloes and 24 birds: 9 apart.

The answer is the difference. ``check`` tries herd sizes."""

from fractions import Fraction

PARAMS = {'a': (2, 3), 'b': (3, 7)}
ANSWER = 9
VARIANTS = [{'b': (3, 9)}, {'a': (2, 4)}, {'a': (1, 2), 'b': (2, 7)}]


def solve(a=(2, 3), b=(3, 7)):
    k = Fraction(b[0] * b[1] - a[0] * a[1], b[0] - a[0])
    birds = a[0] * (k - a[1])
    v = abs(birds - k)
    return int(v) if v.denominator == 1 else float(v)


def check(a=(2, 3), b=(3, 7)):
    return next((abs(a[0] * (k - a[1]) - k) for k in range(1, 10 ** 4) if a[0] * (k - a[1]) == b[0] * (k - b[1])), None)
