"""ข้อ 17 — 24 tiles in the last part.

``check`` tries the sides; b is the number of tiles upper right."""
from fractions import Fraction

PARAMS = {'b': 16}
ANSWER = 55
VARIANTS = [{'b': 18}]


def solve(b=16):
    return 6 + b + 9 + Fraction(9 * b, 6)


def check(b=16):
    fits = {(h + k) * (v + w) for h in range(1, 7) for v in range(1, 7) for k in range(1, 10) for w in range(1, 99) if h * v == 6 and k * v == 9 and h * w == b}
    return fits.pop() if len(fits) == 1 else None

