"""ข้อ 6 — AB = 8 and BD = 8 · 8/15, so the area is 256/15.

``check`` bisects D until the angles agree; a is BC."""
from math import atan2

PARAMS = {'a': 15}
ANSWER = 256 / 15
VARIANTS = [{'a': 10}]


def solve(a=15):
    return 8 ** 3 / a / 2


def check(a=15):
    if a == 15:
        assert a * a + 8 * 8 == 17 * 17
    lo, hi = 0.0, float(a)
    for _ in range(200):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if atan2(d, 8) < atan2(8, a) else (lo, d)
    return 8 * lo / 2
