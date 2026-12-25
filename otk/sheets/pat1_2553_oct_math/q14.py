"""ข้อ 14 — u⃗·v⃗ = 0 gives 4x = 3y, and x + y = 21/5: x = 9/5, y = 12/5. u⃗·w⃗ = 2x + y = 6.

21 is ``s``. ``check`` tries x in steps of 1/35."""
from fractions import Fraction

PARAMS = {'s': 21}
ANSWER = 6
VARIANTS = [{'s': 7}, {'s': 0}, {'s': -14}]


def solve(s):
    t = Fraction(s, 35)
    return 2 * 3 * t + 4 * t


def check(s):
    out = []
    for k in range(-300, 301):
        x = Fraction(k, 35)
        y = Fraction(s, 5) - x
        if (x - 4) ** 2 + (y + 3) ** 2 == x * x + y * y + 25:
            out.append(2 * x + y)
    return out[0] if len(out) == 1 else None
