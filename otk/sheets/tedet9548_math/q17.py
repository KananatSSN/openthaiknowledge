"""ข้อ 17 — 110% of 36 kg. The answer is the option number.

``check`` works out the index of every option; o is in tenths of a kilogram."""
from fractions import Fraction

PARAMS = {'o': [396, 298, 400, 402, 404]}
ANSWER = 1
VARIANTS = [{'o': [298, 400, 402, 404, 396]}]


def solve(o=[396, 298, 400, 402, 404]):
    normal = 40 / Fraction(10, 9)
    return o.index(normal * 110 / 100 * 10) + 1


def check(o=[396, 298, 400, 402, 404]):
    index = [Fraction(w, 10) / Fraction(36, 100) for w in o]
    return index.index(max(x for x in index if 90 < x <= 110)) + 1

