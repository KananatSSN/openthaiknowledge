"""ข้อ 33 — 10(−5 + 2i)/(−17 + i) = (87 − 29i)/29 = 3 − i.

``check`` multiplies the options back."""
from fractions import Fraction as F

PARAMS = {'q': (F(-17, 10), F(1, 10))}
ANSWER = '4'
VARIANTS = [{'q': (F(-13, 10), F(-11, 10))}]
_O = ((1, -3), (3, 1), (-3, 1), (3, -1))


def solve(q=(F(-17, 10), F(1, 10))):
    a, b = q
    n = a * a + b * b
    z = ((-5 * a + 2 * b) / n, (2 * a + 5 * b) / n)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == z) or '5'


def check(q=(F(-17, 10), F(1, 10))):
    a, b = q
    return ', '.join(str(i) for i, (x, y) in enumerate(_O, 1) if (a * x - b * y, a * y + b * x) == (-5, 2)) or '5'
