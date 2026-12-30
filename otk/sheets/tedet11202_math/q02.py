"""ข้อ 2 — 0.456, 4.065, 4.6, 4.56 and 4.056. The answer is the option number.

``check`` compares pairs; o is in thousandths."""
from fractions import Fraction

PARAMS = {'o': [456, 4065, 4600, 4560, 4056]}
ANSWER = 3
VARIANTS = [{'o': [4065, 4600, 4560, 4056, 456]}]


def solve(o=[456, 4065, 4600, 4560, 4056]):
    return o.index(max(o)) + 1


def check(o=[456, 4065, 4600, 4560, 4056]):
    best = 0
    for k in range(1, len(o)):
        if Fraction(o[k], 1000) > Fraction(o[best], 1000):
            best = k
    return best + 1

