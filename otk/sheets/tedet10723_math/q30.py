"""ข้อ 30 — CD = CB, so the foot of C is 4 from B: a² = 16 · 20.

``check`` finds C by bisection with the reflected circle; b is the 8."""
from math import cos, pi

PARAMS = {'b': 8}
ANSWER = 320
VARIANTS = [{'b': 6}]


def solve(b=8):
    return (12 + b / 2) * (12 + b)


def check(b=8):
    r = (12 + b) / 2
    lo, hi = 1e-6, pi / 4                    # the angle CAB
    for _ in range(200):
        t = (lo + hi) / 2
        # the reflected circle has its centre at r(cos 2t, sin 2t) from A and meets AB again at 2r cos 2t
        lo, hi = (t, hi) if 2 * r * cos(2 * t) > 12 else (lo, t)
    return round((2 * r * cos(t)) ** 2, 6)
