"""ข้อ 28 — y(1) = 8/3 and y′(1) = −3 + 1 = −2.

The retyped copy prints x⁻³ in the last denominator; the original has x³.
``check`` tests each option as a line that meets the curve twice at 1."""
from math import isclose

PARAMS = {'n': 3}                               # the power of x under the last bar
ANSWER = '3'
VARIANTS = [{'n': 15}, {'n': -3}]
_O = ((8, 2), (10, 2), (8, -2), (10, -2))


def solve(n=3):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (8, -3 + n / 3)) or 'ไม่มี'


def check(n=3):
    def y(x):
        return 3 / x - 1 / (3 * x ** n)
    out = []
    for i, (h, m) in enumerate(_O, 1):
        gaps = [y(1 + e) - h / 3 - m * e for e in (1e-4, -1e-4)]
        if isclose(y(1), h / 3) and all(abs(g) < 1e-5 for g in gaps):
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
