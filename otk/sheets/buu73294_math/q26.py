"""ข้อ 22 — profit for x rai is x(800 − 3x − (0.3x + 4 + 200/x) − 70) = 726x − 3.3x² − 200, maximised where 726 − 6.6x = 0: 110 rai.

The answer is the number of rai. Money is per rai, as the transcript reads it. ``check`` tries whole numbers of rai."""

from fractions import Fraction

PARAMS = {'sell': 800, 'a': 3, 'b': (3, 10), 'c': 4, 'ship': 70}
ANSWER = 110
VARIANTS = [{'sell': 866}, {'ship': 4}, {'a': 2, 'b': (1, 2), 'c': 5}]


def solve(sell=800, a=3, b=(3, 10), c=4, ship=70):
    margin = sell - c - ship
    k = a + Fraction(*b)
    v = margin / (2 * k)
    return int(v) if v.denominator == 1 else float(v)


def check(sell=800, a=3, b=(3, 10), c=4, ship=70):
    bb = b[0] / b[1]
    P = lambda x: x * (sell - a * x - (bb * x + c + 200 / x) - ship)
    return max(range(1, 2000), key=P)
