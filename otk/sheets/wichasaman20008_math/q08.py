"""ข้อ 8 — weights 1, 1, 1, 1, 2: (4·86 + 2x)/6 = 90 gives x = (540 − 344)/2 = 98.

k earlier tests averaging ``mean4``, the last weighted w, wanted ``target``. ``check`` bisects the weighted mean in x."""
from fractions import Fraction

PARAMS = {'k': 4, 'mean4': 86, 'w': 2, 'target': 90}
ANSWER = 98
TOL = 1e-9
VARIANTS = [{'target': 88}, {'k': 3, 'mean4': 70, 'target': 75}, {'w': 3, 'target': 89}]


def solve(k=4, mean4=86, w=2, target=90):
    return Fraction(target * (k + w) - k * mean4, w)


def check(k=4, mean4=86, w=2, target=90):
    scores = [mean4] * k
    g = lambda x: (sum(scores) + w * x) / (k + w) - target
    lo, hi = -1000.0, 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    return (lo + hi) / 2
