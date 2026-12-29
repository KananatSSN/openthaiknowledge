"""ข้อ 24 — cos(33π/5) = cos(3π/5) = −sin(π/10). arcsin reaches π/2 > 1, takes no 13/12, and cos⁻¹(−x) = π − cos⁻¹ x.

``check`` works out the numbers."""
from math import acos, asin, atan, cos, pi

PARAMS = {'n': 33}                              # cos(nπ/5) in statement 5
ANSWER = '5'
VARIANTS = [{'n': 31}]


def solve(n=33):
    return '5' if n % 10 in (3, 7) else 'ไม่มี'


def check(n=33):
    X = (-1, -0.4, 0.3, 1)
    one = all(-1 <= asin(x) <= 1 for x in X)
    try:
        two = asin(13 / 12) is not None
    except ValueError:
        two = False
    three = all(abs(acos(x) - acos(-x)) < 1e-9 for x in X)
    four = all(abs(atan(x) - 1 / (pi / 2 - atan(x))) < 1e-9 for x in X)
    five = abs(asin(cos(n * pi / 5)) + pi / 10) < 1e-9
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v) or 'ไม่มี'
