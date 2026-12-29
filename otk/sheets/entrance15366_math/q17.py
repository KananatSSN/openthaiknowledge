"""ข้อ 17 — x² + y² = 2 + 2 cos 40° = 4 cos² 20°.

``check`` evaluates the angles and compares with the options."""
from math import cos, pi, sin

PARAMS = {'a': 15, 'b': 55}
ANSWER = '1'
VARIANTS = [{'b': 95}]
_O = ((4, 20), (2, 20), (4, 40), (2, 40))


def solve(a=15, b=55):
    half = (b - a) / 2
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (4, half)) or 'ไม่มี'


def check(a=15, b=55):
    d = pi / 180
    x, y = sin(a * d) + sin(b * d), cos(a * d) + cos(b * d)
    value = (x + y) ** 2 - 2 * x * y
    return ', '.join(str(i) for i, (k, t) in enumerate(_O, 1) if abs(k * cos(t * d) ** 2 - value) < 1e-9) or 'ไม่มี'
