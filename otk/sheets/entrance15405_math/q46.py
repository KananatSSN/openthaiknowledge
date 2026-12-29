"""ข้อ 46 — 2x − 3 = 1 at x = 2, y = −6.

``check`` tests the options with a double root."""
from fractions import Fraction as F

PARAMS = {'m': 1}
ANSWER = '4'
VARIANTS = [{'m': 0}]
_O = ((F(3, 2), 0), (2, 0), (F(3, 2), F(-25, 4)), (2, -6))


def solve(m=1):
    x = F(m + 3, 2)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (x, x * x - 3 * x - 4)) or '5'


def check(m=1):
    ok = []
    for i, (x, y) in enumerate(_O, 1):          # x² − 3x − 4 = y + m(X − x) has only the root x
        b, c = -3 - m, -4 - y + m * x
        if x * x - 3 * x - 4 == y and b * b - 4 * c == 0:
            ok.append(str(i))
    return ', '.join(ok) or '5'
