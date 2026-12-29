"""ข้อ 23 — (w + 1)(w² + w + 1) = 0.

``check`` tests the options: every member is a root, and there are three."""
from math import sqrt

PARAMS = {'c': 2}                               # w³ + cw² + cw + 1
ANSWER = '3'
VARIANTS = [{'c': 0}]
_h = sqrt(3) / 2
_O = ((-0.5 + _h * 1j, -0.5 - _h * 1j), (-1, _h + 0.5j, _h - 0.5j), (-1, -0.5 + _h * 1j, -0.5 - _h * 1j), (_h + 0.5j, _h - 0.5j), (-1, 1 + 2j * _h, 1 - 2j * _h))


def solve(c=2):
    b = c - 1                                   # (w + 1)(w² + bw + 1)
    w = (-b + 1j * sqrt(4 - b * b)) / 2
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if len(o) == 3 and any(abs(w - v) < 1e-9 for v in o)) or 'ไม่มี'


def check(c=2):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if len(o) == 3 and all(abs(w ** 3 + c * w * w + c * w + 1) < 1e-9 for w in o)) or 'ไม่มี'
