"""ข้อ 8 — ∠ADC = 120°: 19² = 5² + c² + 5c, so c = 16.

``check`` places D at the origin and bisects along the side; the parameters are AC and AD."""
from math import cos, dist, pi, sin, sqrt

PARAMS = {'ac': 19, 'ad': 5}
ANSWER = 16
VARIANTS = [{'ac': 7, 'ad': 3}]


def solve(ac=19, ad=5):
    return (-ad + sqrt(ad * ad - 4 * (ad * ad - ac * ac))) / 2


def check(ac=19, ad=5):
    A = (ad * cos(pi / 3), ad * sin(pi / 3))
    lo, hi = 0.0, 100.0
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if dist(A, (-c, 0)) < ac else (lo, c)
    return round(lo, 9)
