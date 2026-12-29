"""ข้อ 9 — (x − 3)(x − 5) > 0 with x ≠ 0, inside (−2, 6).

``check`` tests quarters."""
from fractions import Fraction as F

PARAMS = {'power': 2}                           # 15x⁻² − 8x⁻¹ + 1, or 15 − 8x + x² for 0
ANSWER = '4'
VARIANTS = [{'power': 0}]


def solve(power=2):
    return '4' if power else '1'


def check(power=2):
    xs = [F(k, 4) for k in range(-40, 41)]
    got = [x for x in xs if abs(x - 2) < 4 and (x or not power) and (15 - 8 * x + x * x) / x ** power > 0]

    def within(*parts):
        return [x for x in xs if any(a < x < b for a, b in parts)]
    said = (within((-2, 3), (5, 6)), within((0, 3), (5, 6)), within((0, 3), (3, 5), (5, 6)), within((-2, 0), (0, 3), (5, 6)))
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == got)
