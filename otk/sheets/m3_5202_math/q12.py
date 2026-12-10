"""ข้อ 12 — 3p + 5q = 25 and 2p + 7q = 24 give p = 5, q = 2, so 4 pens and 2 pencils cost 24 (option 2).

The answer is the cost of the asked basket. ``check`` tries prices."""

from fractions import Fraction

PARAMS = {'eqs': ((3, 5, 25), (2, 7, 24)), 'ask': (4, 2)}
ANSWER = 24
VARIANTS = [{'ask': (1, 10)}, {'eqs': ((3, 5, 29), (2, 7, 34))}, {'eqs': ((1, 1, 7), (2, 7, 24)), 'ask': (3, 3)}]


def solve(eqs=((3, 5, 25), (2, 7, 24)), ask=(4, 2)):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return num(ask[0] * x + ask[1] * y)


def check(eqs=((3, 5, 25), (2, 7, 24)), ask=(4, 2)):
    for p in range(0, 200):
        for q in range(0, 200):
            if all(a * p + b * q == c for a, b, c in eqs):
                return ask[0] * p + ask[1] * q
    return None
