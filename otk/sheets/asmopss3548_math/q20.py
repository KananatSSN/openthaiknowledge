"""ข้อ 20 — Snow on Wednesday: ½·½ + ½·¾ = 5/8; then snow on Thursday as well: 5/16 = 0.3125, 0.31 to two decimals.

``check`` adds the paths Tuesday–Thursday."""
from fractions import Fraction
from itertools import product

PARAMS = {'dry': Fraction(3, 4)}                # snow after a day without snow
ANSWER = 0.31
VARIANTS = [{'dry': Fraction(1, 2)}]


def solve(dry=Fraction(3, 4)):
    half = Fraction(1, 2)
    return round(float((half * half + half * dry) * half), 2)


def check(dry=Fraction(3, 4)):
    total = Fraction(0)
    for days in product((True, False), repeat=3):
        p, before = Fraction(1), True
        for snow in days:
            q = Fraction(1, 2) if before else dry
            p *= q if snow else 1 - q
            before = snow
        total += p if days[1] and days[2] else 0
    return round(float(total), 2)
