"""ข้อ 2 — (−1) − (−2) − (−3) = 4, not −6. The answer is the option number.

``check`` works the values out with fractions; v is the value claimed in option 2."""
from fractions import Fraction

PARAMS = {'v': -6}
ANSWER = 2
VARIANTS = [{'v': 4}]


def solve(v=-6):
    claims = [(-1 - 2 - 3, -6), (-1 + 2 + 3, v), (-1 * 2 * 3, -6), (-0.5 / 3, -1 / 6)]
    return next((k for k, (a, b) in enumerate(claims, 1) if abs(a - b) > 1e-12), None)


def check(v=-6):
    a, b, c = Fraction(-1), Fraction(-2), Fraction(-3)
    bad = [k for k, ok in enumerate((a + b + c == -6, a - b - c == v, a * b * c == -6, a / b / c == Fraction(-1, 6)), 1) if not ok]
    return bad[0] if bad else None

