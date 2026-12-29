"""ข้อ 25 — (4x − 1)(x + 1) < 0 on (−1, 1/4), but 0 is not allowed.

``check`` tests eighths."""
from fractions import Fraction as F

PARAMS = {'power': 2}                           # of x below
ANSWER = '4'
VARIANTS = [{'power': 0}]


def solve(power=2):
    return '4' if power else '3'


def check(power=2):
    xs = [F(k, 8) for k in range(-40, 41)]
    good = [x for x in xs if (x or not power) and (4 * x - 1) * (x + 1) / x ** power < 0]
    said = ([x for x in xs if x < -1], [x for x in xs if x > F(1, 4)], [x for x in xs if -1 < x < F(1, 4)],
            [x for x in xs if -1 < x < 0 or 0 < x < F(1, 4)])
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == good)
