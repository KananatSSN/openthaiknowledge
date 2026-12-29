"""ข้อ 9 — (10 − k²)x² − 2kx − 41 = 0 has roots when k² ≤ 41/4, so k = 3.

``check`` follows both branches of the curve and looks for a crossing."""
from math import cosh, sinh, sqrt

PARAMS = {'b2': 40}
ANSWER = '1'
VARIANTS = [{'b2': 200}]
_O = ((2.5, 5), (5, 7.5), (7.5, 10), (10, 12.5))


def _pick(k):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a < k <= b)


def solve(b2=40):
    return _pick(max(k for k in range(1, 100) if 4 * k * k <= 1 + b2))


def check(b2=40):
    def meets(k):
        for s in (2, -2):
            v = [sqrt(b2) * sinh(t / 50) - k * s * cosh(t / 50) - 1 for t in range(-400, 401)]
            if any(a * b <= 0 for a, b in zip(v, v[1:])):
                return True
        return False
    return _pick(max(k for k in range(1, 30) if meets(k)))
