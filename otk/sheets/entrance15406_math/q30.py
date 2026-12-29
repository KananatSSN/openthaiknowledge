"""ข้อ 30 — (20 + 15i)(3 − 4i)/25 = 4.8 − 1.4i, which is not listed.

``check`` multiplies the options back."""
from fractions import Fraction as F

PARAMS = {'w': (3, 4)}
ANSWER = '5'
VARIANTS = [{'w': (7, 0)}, {'w': (25, 0)}]
_O = ((F(20, 25), F(15, 25)), (F(20, 4), F(15, 3)), (F(20, 3), F(15, 4)), (F(20, 7), F(15, 7)))


def solve(w=(3, 4)):
    a, b = w
    n = a * a + b * b
    z = (F(20 * a + 15 * b, n), F(15 * a - 20 * b, n))
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == z) or '5'


def check(w=(3, 4)):
    a, b = w
    return ', '.join(str(i) for i, (x, y) in enumerate(_O, 1) if (x * a - y * b, x * b + y * a) == (20, 15)) or '5'
