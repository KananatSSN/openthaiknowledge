"""ข้อ 3 — by the sine rule b/a = sin 2A/sin A = 2cos A = 3/2, so cos A = 3/4.

``ratio`` = b/a with B = 2A (the triangle needs 3A < 180°, i.e. 1 < ratio < 2). ``check`` bisects sin 2A/sin A = ratio
for A, builds the triangle's sides from the sine rule, and confirms b/a."""
import math
from fractions import Fraction

PARAMS = {'ratio': Fraction(3, 2)}
ANSWER = Fraction(3, 4)
TOL = 1e-9
VARIANTS = [{'ratio': Fraction(5, 4)}, {'ratio': Fraction(7, 4)}, {'ratio': Fraction(6, 5)}]


def solve(ratio=Fraction(3, 2)):
    return ratio / 2 if 1 < ratio < 2 else None


def check(ratio=Fraction(3, 2)):
    g = lambda A: math.sin(2 * A) / math.sin(A) - float(ratio)
    lo, hi = 1e-9, math.pi / 3 - 1e-9
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
    A = (lo + hi) / 2
    B, C = 2 * A, math.pi - 3 * A
    a, b = math.sin(A), math.sin(B)
    assert C > 0 and abs(b / a - float(ratio)) < 1e-9
    return math.cos(A)
