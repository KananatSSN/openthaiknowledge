"""ข้อ 36 — the index in 2543 is 104 · 1.25 = 130, so 20,000 baht of real income is 26,000 baht in money.

``check`` tries every hundred baht."""
from fractions import Fraction as F

PARAMS = {'cpi': 104, 'rise': 25, 'real': 20000}
ANSWER = 26000
VARIANTS = [{'rise': 50}, {'real': 15000}]


def solve(cpi=104, rise=25, real=20000):
    return real * F(cpi, 100) * F(100 + rise, 100)


def check(cpi=104, rise=25, real=20000):
    index = cpi + F(cpi * rise, 100)
    return next(m for m in range(100, 10 ** 6, 100) if F(100 * m) / index == real)
