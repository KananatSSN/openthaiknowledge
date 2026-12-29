"""ข้อ 40 — 145 and 155 are 1.25 from the mean: 78.88%; 36 is z = −2, so 0.3115 lies above the mean, z < 0.89.

``check`` uses the normal curve."""
from math import erf, sqrt

PARAMS = {'low': 36}
ANSWER = '4'
VARIANTS = [{'low': 38}]


def _pick(a, b):
    truth = ((62.3, 40), (78.88, 40), (62.3, 42), (78.88, 42))
    return ', '.join(str(i) for i, (p, q) in enumerate(truth, 1) if abs(a - p) < 0.05 and b < q) or 'ไม่มี'


def solve(low=36):
    rest = 2 * 0.3944 - {36: 0.4773, 38: 0.3413}[low]
    return _pick(200 * 0.3944, 40 + 2 * 0.89 if rest < 0.3133 else 43)


def check(low=36):
    def area(z):
        return erf(z / sqrt(2)) / 2
    a = 2 * area(5 / 4)
    lo, hi = 0.0, 10.0
    for _ in range(100):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if area(z) + area((40 - low) / 2) < a else (lo, z)
    return _pick(100 * a, 40 + 2 * lo)
