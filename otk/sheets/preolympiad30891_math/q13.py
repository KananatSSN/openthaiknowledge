"""ข้อ 13 — 30/45 = 2/3 while the other three equal 3/4.

``check`` cross-multiplies."""
from fractions import Fraction

PARAMS = {'options': ((30, 45), (36, 48), (54, 72), (132, 176))}
ANSWER = 'ก'
VARIANTS = [{'options': ((2, 3), (4, 6), (9, 12), (10, 15))}, {'options': ((5, 10), (7, 14), (8, 16), (9, 20))},
            {'options': ((6, 10), (4, 10), (9, 15), (12, 20))}]


def solve(options=PARAMS['options']):
    values = [Fraction(*o) for o in options]
    return next(k for k, v in zip('กขคง', values) if values.count(v) == 1)


def check(options=PARAMS['options']):
    return next(k for k, (a, b) in zip('กขคง', options)
                if sum(a * d == b * c for c, d in options) == 1)
