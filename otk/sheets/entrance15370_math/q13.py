"""ข้อ 13 — sin 3A = −1 at A = 90° and 210°, so the cosines are 0 and −√3/2.

``check`` finds the greatest values degree by degree."""
from math import cos, pi, sin

PARAMS = {'sign': -1}                           # 5 + sign · 3 sin 3A
ANSWER = '2'
VARIANTS = [{'sign': 1}]
_h = 3 ** 0.5 / 2
_O = ((-0.5, 0, _h), (-_h, -0.5, 0), (0, 0.5, _h), (-_h, 0.5, _h))


def _pick(cs):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(any(abs(c - v) < 1e-9 for v in o) for c in cs)) or 'ไม่มี'


def solve(sign=-1):
    return _pick([0, -_h] if sign < 0 else [_h, -_h])   # +1: 30° and 150°


def check(sign=-1):
    v = {a: 5 + sign * 3 * sin(3 * a * pi / 180) for a in range(241)}
    top = max(v.values())
    return _pick([cos(a * pi / 180) for a in v if top - v[a] < 1e-9])
