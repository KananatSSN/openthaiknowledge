"""ข้อ 29 — The long hand gains 45°, 135° and then 405° at 5.5° a minute.

``check`` follows the hands in steps of 1/11 minute; a is the 45°."""
from fractions import Fraction

PARAMS = {'a': 45}
ANSWER = 810
VARIANTS = [{'a': 60}]


def solve(a=45):
    return 2 * (90 + 360 - a)


def check(a=45):
    found = 0
    for k in range(1, 3000):                     # k elevenths of a minute
        gap = (90 + Fraction(k, 22) - Fraction(6 * k, 11)) % 360
        if min(gap, 360 - gap) == a:
            found += 1
            if found == 3:
                return k
    return None

