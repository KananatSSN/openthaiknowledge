"""ข้อ 8 — squaring gives sin x cos x = −2/5 and cos x − sin x = 3/√5, so tan x − cot x = (sin² x − cos² x)/(sin x cos x) = 3/2.

``sq`` is the square of cos x + sin x, 1/5. ``check`` bisects for x between −π/4 and 0, where the sum is positive."""
import math
from fractions import Fraction

PARAMS = {'sq': Fraction(1, 5)}
ANSWER = 1.5
VARIANTS = [{'sq': Fraction(1, 2)}, {'sq': Fraction(49, 169)}, {'sq': Fraction(1, 25)}]


def solve(sq):
    product = (sq - 1) / 2
    return -math.sqrt((2 - sq) * sq) / product


def check(sq):
    lo, hi = -math.pi / 4, 0.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (math.cos(x) + math.sin(x)) ** 2 < sq else (lo, x)
    return math.tan(lo) - 1 / math.tan(lo)
