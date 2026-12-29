"""ข้อ 48 — AB = AD cos(A/2), BC = CE cos(C/2) and tan A = BC/AB fix A; the area is 519.23, nearest to 519.

``check`` searches for the ratio of the legs with the bisector lengths instead."""
from math import cos, hypot, pi, sqrt, tan

PARAMS = {'ce': 25}
ANSWER = 519
VARIANTS = [{'ce': 30}]


def solve(ce=25):
    ad, lo, hi = 36 * sqrt(2), 0.0, pi / 4 - 1e-9
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if tan(2 * t) < ce * cos(pi / 4 - t) / (ad * cos(t)) else (lo, t)
    return round(ad * cos(lo) * ce * cos(pi / 4 - lo) / 2)


def check(ce=25):
    ad = 36 * sqrt(2)

    def bisectors(a):
        # AB = 1, BC = a
        b = hypot(1, a)
        return hypot(1, a / (b + 1)), hypot(a, a / (a + b))
    lo, hi = 1e-6, 1e6
    for _ in range(200):
        a = sqrt(lo * hi)
        x, y = bisectors(a)
        lo, hi = (a, hi) if y / x < ce / ad else (lo, a)
    return round(lo * (ad / bisectors(lo)[0]) ** 2 / 2)
