"""ข้อ 29 — the cup's paper is πrl = (22/7)(3.5)(10) = 110 (option 2), with no base.

The answer is πr·sl for radius r and slant sl. ``check`` unrolls the cone into a sector."""

from fractions import Fraction

PARAMS = {'r': '7/2', 'sl': 10, 'pi': '22/7'}
ANSWER = 110
VARIANTS = [{'sl': 14}, {'r': '7'}, {'r': '21/2', 'sl': 4}]
TOL = 1e-9


def solve(r='7/2', sl=10, pi='22/7'):
    v = Fraction(pi) * Fraction(r) * sl
    return int(v) if v.denominator == 1 else float(v)


def check(r='7/2', sl=10, pi='22/7'):
    import math
    r_ = float(Fraction(r))
    angle = 2 * math.pi * r_ / sl          # sector angle of the unrolled cone
    v = angle / 2 * sl * sl * float(Fraction(pi)) / math.pi
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
