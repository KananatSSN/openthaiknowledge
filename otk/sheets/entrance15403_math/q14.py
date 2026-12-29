"""ข้อ 14 — b = 0 gives x = ½ and x = −1, two lines parallel to the Y axis. 2(x + ¼)² − by² = 9/8 is a circle for b = −2, a hyperbola for b > 0 and closed for b < 0.

``check`` tests points of the curves."""
from math import sqrt

PARAMS = {'axis': 'X'}                          # the axis in statement 4
ANSWER = '4'
VARIANTS = [{'axis': 'Y'}]


def solve(axis='X'):
    return '4' if axis == 'X' else '5'


def check(axis='X'):
    def ys(b, x):                               # by² = 2x² + x − 1
        v = (2 * x * x + x - 1) / b
        return [sqrt(v), -sqrt(v)] if v >= 0 else []
    X = [k / 8 for k in range(-80, 81)]
    r = {round((x + 0.25) ** 2 + y * y, 9) for x in X for y in ys(-2, x)}
    one = len(r) == 1
    two = all(ys(b, 10) and ys(b, -10) and not ys(b, 0) for b in (0.5, 1, 7))
    three = all(ys(b, 0) and not ys(b, 10) and not ys(b, -10) for b in (-0.5, -2, -7))
    roots = [x for x in X if 2 * x * x + x - 1 == 0]         # b = 0: any y goes with these x
    four = len(roots) == 2 and axis == 'Y'
    t = (one, two, three, four)
    return '5' if all(t) else ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
