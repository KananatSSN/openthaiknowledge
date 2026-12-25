"""ข้อ 6 — sin B = 12/13 > sin A, so A is acute with cos A = 4/5, and cos C = sin A sin B − cos A cos B = 36/65 − 20/65 = 16/65.

``cB`` is cos B. ``check`` tries both angles A with the given sine."""
import math
from fractions import Fraction

PARAMS = {'cB': Fraction(5, 13)}
ANSWER = Fraction(16, 65)
VARIANTS = [{'cB': Fraction(-5, 13)}, {'cB': Fraction(3, 5)}, {'cB': 0}]


def solve(cB):
    return 3 / 5 * math.sqrt(1 - cB * cB) - 4 / 5 * cB


def check(cB):
    B, t = math.acos(cB), math.asin(0.6)
    out = [math.cos(math.pi - A - B) for A in (t, math.pi - t) if A + B < math.pi - 1e-9]
    return out[0] if len(out) == 1 else None
