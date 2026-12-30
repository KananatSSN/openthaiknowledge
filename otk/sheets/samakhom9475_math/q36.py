"""ข้อ 36 — (1) is a half disc of radius 2, area 2π; (2) is ∫(2 − x²) = 5/3: both statements are false.

``check`` adds strips; v is the value claimed in (2)."""
from math import pi, sqrt

PARAMS = {'v': 1 / 3}
ANSWER = 'ไม่มี'
VARIANTS = [{'v': 5 / 3}]


def solve(v=1 / 3):
    return '2' if abs(v - 5 / 3) < 1e-9 else 'ไม่มี'


def check(v=1 / 3):
    n = 20000
    one = sum(sqrt(4 - (-2 + 4 * (k + 0.5) / n) ** 2) for k in range(n)) * 4 / n
    two = sum(1 + sqrt(abs(x ** 4 - 2 * x * x + 1)) for x in ((k + 0.5) / n for k in range(n))) / n
    return ', '.join(k for k, ok in (('1', abs(one - pi) < 1e-4), ('2', abs(two - v) < 1e-4)) if ok) or 'ไม่มี'
