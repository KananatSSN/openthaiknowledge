"""ข้อ 8 — walking east b after north-east a: (a/√2 + b, a/√2 + c) has length √(a² + b² + c² + √2 ab + √2 ac).

The paper prints "ตะวันตก" (west), which gives −√2 ab and is not an option; the answer, as in the key, is for east.
``check`` walks the three legs with numbers for a, b and c."""
from math import cos, hypot, pi, sin, sqrt

PARAMS = {'side': 1}                            # east 1, west −1
ANSWER = '2'
VARIANTS = [{'side': -1}]


def solve(side=1):
    return '2' if side > 0 else 'ไม่มี'


def check(side=1):
    left = {1, 2, 3, 4}
    for a, b, c in ((1, 2, 3), (5, 1, 2), (2, 7, 1)):
        x, y = a * cos(pi / 4) + side * b, a * sin(pi / 4) + c
        s = a * a + b * b + c * c
        options = (sqrt(s), sqrt(s + sqrt(2) * a * b + sqrt(2) * a * c), sqrt(s + a * b + a * c), a + sqrt(b * b + c * c))
        left &= {i for i, o in enumerate(options, 1) if abs(o - hypot(x, y)) < 1e-9}
    return ', '.join(map(str, sorted(left))) or 'ไม่มี'
