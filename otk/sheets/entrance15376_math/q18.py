"""ข้อ 18 — √(a + 3) = 3 − √a squares to √a = 1, so a = 1; then test the four stated values.

``check`` finds a by halving."""
from math import sqrt

PARAMS = {'said': (2, 2, 4, 4)}
ANSWER = '4'
VARIANTS = [{'said': (1, 2, 4, 5)}, {'said': (2, 4, 2, 5)}]


def _pick(a, said):
    values = (sqrt(a), a + 3, sqrt(a + 3), sqrt(a) + 3)
    return ', '.join(str(i) for i, (v, s) in enumerate(zip(values, said), 1) if abs(v - s) < 1e-9)


def solve(said=(2, 2, 4, 4)):
    return _pick(((3 ** 2 - 3) / (2 * 3)) ** 2, said)


def check(said=(2, 2, 4, 4)):
    lo, hi = 0.0, 9.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if sqrt(mid + 3) < 3 - sqrt(mid) else (lo, mid)
    return _pick(lo, said)
