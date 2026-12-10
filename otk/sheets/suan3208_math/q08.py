"""ข้อ 8 — day 1 3/7, day 2 2/7, day 3 1/5 of 5/7 = 1/7, leaving 1/7 = 123 km: 861 km.

The answer is the distance. ``check`` tries distances."""

from fractions import Fraction

PARAMS = {'d1': (3, 7), 'd2': (1, 2), 'd3': (1, 5), 'left': 123}
ANSWER = 861
VARIANTS = [{'left': 100}, {'d3': (1, 10)}, {'d1': (1, 3), 'left': 50}]


def solve(d1=(3, 7), d2=(1, 2), d3=(1, 5), left=123):
    a = Fraction(*d1)
    b = (1 - a) * Fraction(*d2)
    c = (a + b) * Fraction(*d3)
    v = left / (1 - a - b - c)
    return int(v) if v.denominator == 1 else float(v)


def check(d1=(3, 7), d2=(1, 2), d3=(1, 5), left=123):
    for D in range(1, 10 ** 5):
        a = D * d1[0] / d1[1]
        b = (D - a) * d2[0] / d2[1]
        c = (a + b) * d3[0] / d3[1]
        if abs(D - a - b - c - left) < 1e-9:
            return D
    return None
