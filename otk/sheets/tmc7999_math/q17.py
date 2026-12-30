"""ข้อ 17 — The line CO meets the circle again at a distance 2R − 2 from D, so 7 · 6 = 2(2R − 2) and R = 11.5.

``check`` finds R from the distance of O to the chord AB; cd is the 2."""
from math import sqrt

PARAMS = {'cd': 2}
ANSWER = 11.5
TOL = 1e-6
VARIANTS = [{'cd': 3}]


def solve(cd=2):
    return (42 / cd + cd) / 2


def check(cd=2):
    lo, hi = 6.5, 1000.0
    for _ in range(200):                                    # O above the middle of AB, which is 0.5 from D
        r = (lo + hi) / 2
        od = sqrt(r * r - 6.5 ** 2 + 0.25)
        lo, hi = (r, hi) if r - od > cd else (lo, r)
    return r

