"""ข้อ 6 — a truck bed 1.25 × 2 × 0.4 wa = 1 cubic wa = 8 m³ (1 wa = 2 m); 27 kwian = 54 m³ needs 54/8 = 6.75, so 7 trucks (option 3).

The answer is the number of trucks. ``check`` loads trucks one by one in whole litres.
"""

import math
from fractions import Fraction

PARAMS = {"dims": (Fraction(5, 4), Fraction(2), Fraction(2, 5)), "kwian": 27}
ANSWER = 7
VARIANTS = [{"kwian": 16}, {"kwian": 100}, {"dims": (Fraction(1), Fraction(2), Fraction(1, 2))}]


def solve(dims=(Fraction(5, 4), Fraction(2), Fraction(2, 5)), kwian=27):
    truck = dims[0] * dims[1] * dims[2] * 8
    return math.ceil(Fraction(2 * kwian) / truck)


def check(dims=(Fraction(5, 4), Fraction(2), Fraction(2, 5)), kwian=27):
    truck = int(dims[0] * 20 * dims[1] * 20 * dims[2] * 20)      # litres (1 wa = 20 dm)
    left, n = 2 * kwian * 1000, 0
    while left > 0:
        left -= truck
        n += 1
    return n
