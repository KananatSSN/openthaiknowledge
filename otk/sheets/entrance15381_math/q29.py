"""ข้อ 29 — f = x³ + x − 2, so F = x⁴ + 2x² − 8x + c.

``check`` compares each option's rise with the area under 4f."""
from fractions import Fraction as F

PARAMS = {'f1': 0}
ANSWER = '3'
VARIANTS = [{'f1': 4}]
_K = (-2, 2, -8, 8)


def solve(f1=0):
    return ', '.join(str(i) for i, k in enumerate(_K, 1) if k == 4 * (f1 - 2)) or 'ไม่มี'


def check(f1=0):
    def f(x):                                   # f(1) plus the area under 3t² + 1 from 1 to x
        return f1 + (x - 1) / 6 * sum(w * (3 * t * t + 1) for w, t in ((1, F(1)), (4, (1 + x) / 2), (1, x)))

    def rise(a):
        return a / 6 * 4 * (f(F(0)) + 4 * f(a / 2) + f(a))
    return ', '.join(str(i) for i, k in enumerate(_K, 1) if all(rise(a) == a ** 4 + 2 * a * a + k * a for a in (F(1), F(2), F(-3)))) or 'ไม่มี'
