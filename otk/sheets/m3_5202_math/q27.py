"""ข้อ 27 — πr(r + l) = (22/7)·7·22 = 484 (option 4).

The answer is the total area for radius r and slant sl. ``check`` adds the unrolled sector and the base."""

from fractions import Fraction

PARAMS = {'r': 7, 'sl': 15, 'pi': '22/7'}
ANSWER = 484
VARIANTS = [{'sl': 8}, {'r': 14}, {'r': 21, 'sl': 29}]
TOL = 1e-9


def solve(r=7, sl=15, pi='22/7'):
    v = Fraction(pi) * r * (r + sl)
    return int(v) if v.denominator == 1 else float(v)


def check(r=7, sl=15, pi='22/7'):
    import math
    sector = (2 * math.pi * r / sl) / 2 * sl * sl
    v = (sector + math.pi * r * r) * float(Fraction(pi)) / math.pi
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
