"""ข้อ 10 — the minute hand gains 5.5° a minute and must catch up 180°: 180/5.5 = 32 8/11 minutes after 6:00.

The answer is the minutes after the hour. ``check`` bisects the hands' angles."""

from fractions import Fraction

PARAMS = {'h': 6}
ANSWER = 360 / 11
VARIANTS = [{'h': 2}, {'h': 9}, {'h': 5}]
TOL = 1e-6


def solve(h=6):
    return float(Fraction(30 * h, Fraction(11, 2)) % 60)


def check(h=6):
    gap = lambda m: (6 * m - (30 * h + 0.5 * m)) % 360
    lo, hi = 0.0, 60.0
    for t in range(0, 600):
        a, b = t / 10, (t + 1) / 10
        if gap(a) > 180 and gap(b) < 180 or gap(a) == 0:
            lo, hi = a, b
            break
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(mid) > 180 else (lo, mid)
    return lo
