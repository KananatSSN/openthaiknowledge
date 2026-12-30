"""ข้อ 12 — 18 bottles would cost 2160 baht: 240 + 120 + 60.

``check`` tries the prices; t is the 1920."""
from fractions import Fraction

PARAMS = {'t': 1920}
ANSWER = 420
VARIANTS = [{'t': 2100}]


def solve(t=1920):
    g = Fraction(t + 240, 18)
    return 3 * g + 60


def check(t=1920):
    m = next(m for m in range(1, 2000) if 3 * (m + 180) + 5 * (m + 60) + 10 * m == t)
    return 3 * m + 240

