"""ข้อ 12 — 940 + 3,200 + 3,320 + 2,200 = 9,660. The answer is the option number.

``check`` works with the mean price; o lists the options."""
from fractions import Fraction

PARAMS = {'o': (4680, 4830, 6900, 9660, 11700)}
ANSWER = 4
VARIANTS = [{'o': (9660, 4830, 6900, 4680, 11700)}]


def solve(o=(4680, 4830, 6900, 9660, 11700)):
    total = sum(Fraction(200 * p, 1000) * v for p, v in ((235, 20), (250, 64), (415, 40), (100, 110)))
    return o.index(total) + 1


def check(o=(4680, 4830, 6900, 9660, 11700)):
    mean = (235 * 20 + 250 * 64 + 415 * 40 + 100 * 110) / 1000
    return next(k for k, v in enumerate(o, 1) if abs(v / 200 - mean) < 1e-9)

