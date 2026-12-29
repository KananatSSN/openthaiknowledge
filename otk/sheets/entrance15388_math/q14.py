"""ข้อ 14 — the tangent of the sum is 2/x² = 1, so x = ±√2.

``check`` finds the positive root by halving; the left side is the same for −x."""
from math import atan, sqrt

PARAMS = {'t': 1}                               # the right side is tan⁻¹ t
ANSWER = '3'
VARIANTS = [{'t': 0.25}]
_O = ((-4, 0), (-3, 1), (-2, 2), (-1, 3))


def _pick(x):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a < -x and x < b) or 'ไม่มี'


def solve(t=1):
    return _pick(sqrt(2 / t))


def check(t=1):
    lo, hi = 1e-6, 100.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if atan(1 + x) + atan(1 - x) > atan(t) else (lo, x)
    return _pick(lo)
