"""ข้อ 45 — x̄² = 2 − 1.75, x̄ = 0.5 (an amount is not negative). b = 75/175 = 3/7, a = 2/7, and x = 4 gives 14/7 = 2.

``x`` and ``sxy`` are the 4 and 100. ``check`` solves the normal equations."""
from fractions import Fraction

PARAMS = {'x': 4, 'sxy': 100}
ANSWER = 2
VARIANTS = [{'x': 1}, {'x': 0}, {'sxy': 60}]


def solve(x, sxy):
    half = Fraction(1, 2)
    b = (Fraction(sxy, 100) - half * half) / Fraction(7, 4)
    return half + b * (x - half)


def check(x, sxy):
    sx = next(s for s in range(200) if Fraction(200, 100) - Fraction(s, 100) ** 2 == Fraction(7, 4))
    sy = 50
    # 100a + sx·b = sy and sx·a + 200b = sxy
    d = 100 * 200 - sx * sx
    return Fraction(sy * 200 - sx * sxy, d) + Fraction(100 * sxy - sx * sy, d) * x
