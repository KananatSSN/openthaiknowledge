"""ข้อ 5 — Half of 3 · 10⁸ · 4 · 10⁻⁷ m.

``check`` follows the pulse there and back; t is the 4 of the time."""
from fractions import Fraction

PARAMS = {'t': 4}
ANSWER = 60
VARIANTS = [{'t': 6}]


def solve(t=4):
    return 3 * 10 ** 8 * t // 10 ** 7 // 2


def check(t=4):
    metre = Fraction(1, 3 * 10 ** 8)
    return next(x for x in range(1, 1000) if x * metre + x * metre == Fraction(t, 10 ** 7))

