"""ข้อ 17 — the sine rule in ABD gives sin B; angle DAC = 180° − 60° − 30° − B, and the sine rule in ADC gives CD.

``check`` turns A about D until angle BAD is right, then drops a 60° line to BC."""
from math import acos, asin, cos, hypot, pi, radians, sin, tan

PARAMS = {'bd': 3, 'ad': 2, 'bad': 30, 'c': 60}
ANSWER = 2.177324215807269
VARIANTS = [{'bd': 4}, {'ad': 1}]


def solve(bd=3, ad=2, bad=30, c=60):
    b = asin(ad * sin(radians(bad)) / bd)
    return ad * sin(pi - radians(bad + c) - b) / sin(radians(c))


def check(bd=3, ad=2, bad=30, c=60):
    def spot(t):
        return ad * cos(t), ad * sin(t)

    def angle(t):
        x, y = spot(t)
        return acos((x * (x + bd) + y * y) / (ad * hypot(x + bd, y)))
    lo, hi = 1e-9, pi - 1e-9
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if angle(mid) < radians(bad) else (lo, mid)
    x, y = spot(lo)
    return x + y / tan(radians(c))
