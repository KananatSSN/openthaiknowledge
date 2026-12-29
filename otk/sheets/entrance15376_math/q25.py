"""ข้อ 25 — ก √3 − √2 is the reciprocal of √3 + √2, so x = −1 and 1/2 > 1/3; ข 2ˣ = 4 gives x = 2, and log₂ 8 = 3.

``check`` solves both equations with logs and halving."""
from math import log, sqrt

PARAMS = {'sign': -1, 'add': 6}
ANSWER = 'ข'
VARIANTS = [{'sign': 1}, {'add': 2}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(sign=-1, add=6):
    # the right side is √3 + sign·√2 = (√3 + √2)^sign
    return _label(sign > 0, 2 ** 3 == 2 + add)


def check(sign=-1, add=6):
    x = log(sqrt(3) + sign * sqrt(2)) / log(sqrt(3) + sqrt(2))
    lo, hi = -10.0, 10.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 2 ** mid - 2 ** (2 - mid) - 3 < 0 else (lo, mid)
    return _label(2 ** x < 3 ** x, abs(log(lo + add) / log(lo) - 3) < 1e-9)
