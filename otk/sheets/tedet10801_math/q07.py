"""ข้อ 7 — 22 m a second. The answer is the option number.

``check`` compares crosswise; o lists metres and seconds."""
from fractions import Fraction

PARAMS = {'o': [(60, 4), (126, 7), (66, 3), (26, 2), (85, 5)]}
ANSWER = 3
VARIANTS = [{'o': [(126, 7), (66, 3), (26, 2), (85, 5), (60, 4)]}]


def solve(o=[(60, 4), (126, 7), (66, 3), (26, 2), (85, 5)]):
    v = [Fraction(*t) for t in o]
    return v.index(max(v)) + 1


def check(o=[(60, 4), (126, 7), (66, 3), (26, 2), (85, 5)]):
    return next(k for k, (a, s) in enumerate(o, 1) if all(a * t >= b * s for b, t in o))

