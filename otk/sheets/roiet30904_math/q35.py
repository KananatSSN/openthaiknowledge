"""ข้อ 35 — x + 1/(y + z/3) = 2 3/13 in positive integers: x = 2 and y + z/3 = 13/3, so (y, z) = (4, 1), (3, 4), (2, 7), (1, 10) and x + y + z
is 7, 9, 11 or 13; only 7 is among the options 4, 5, 6, 7.

The answer is the option. ``solve`` splits off the whole part; ``check`` searches x, y, z ≤ 40.
"""

from fractions import Fraction

PARAMS = {"v": Fraction(29, 13), "options": (4, 5, 6, 7)}
ANSWER = 7
VARIANTS = [{"options": (9, 10, 12, 14)}, {"options": (3, 11, 15, 16)}, {"v": Fraction(17, 7), "options": (4, 5, 6, 7)}]


def solve(v=Fraction(29, 13), options=(4, 5, 6, 7)):
    x = v.numerator // v.denominator
    rest = 1 / (v - x)                            # y + z/3
    sums = {x + y + int(3 * (rest - y)) for y in range(1, int(rest) + 1) if (3 * (rest - y)).denominator == 1 and 3 * (rest - y) > 0}
    hits = [o for o in options if o in sums]
    return hits[0] if len(hits) == 1 else None


def check(v=Fraction(29, 13), options=(4, 5, 6, 7)):
    sums = {x + y + z for x in range(1, 41) for y in range(1, 41) for z in range(1, 41) if x + 1 / (y + Fraction(z, 3)) == v}
    hits = [o for o in options if o in sums]
    return hits[0] if len(hits) == 1 else None
