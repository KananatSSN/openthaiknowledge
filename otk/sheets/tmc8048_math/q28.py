"""ข้อ 28 — a whole: 15 values with two points each, 30; the same for b; 12 points have both whole: 30 + 30 − 12 = 48.

``check`` counts whole a and whole b separately with exact squares; n is the 50."""
from math import isqrt

PARAMS = {'n': 50}
ANSWER = 48
VARIANTS = [{'n': 25}]


def solve(n=50):
    r = isqrt(n)
    one = sum(1 if a * a == n else 2 for a in range(-r, r + 1))
    both = sum(isqrt(n - a * a) ** 2 == n - a * a and (1 if a * a == n else 2) for a in range(-r, r + 1))
    return 2 * one - both


def check(n=50):
    # a point is stored as (sign and square) of both coordinates
    pts = set()
    for a in range(-n, n + 1):
        rest = n - a * a
        if rest >= 0:
            s = (a > 0) - (a < 0)
            for t in ((1, -1) if rest else (0,)):
                pts |= {(s, a * a, t, rest), (t, rest, s, a * a)}
    return len(pts)
