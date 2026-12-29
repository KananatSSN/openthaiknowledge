"""ข้อ 16 — the difference of squares is sin(3A − A) sin(3A + A)/(sin A cos A)² = 4 sin 4A/sin 2A = 8 cos 2A, so cos 2A = 2/8.

``check`` halves an interval of angles until the left side takes the given value."""
from math import cos, pi, sin

PARAMS = {'value': 2}
ANSWER = 0.25
VARIANTS = [{'value': 4}, {'value': -2}]


def solve(value=2):
    return value / 8


def check(value=2):
    def f(a):
        return (sin(3 * a) / sin(a)) ** 2 - (cos(3 * a) / cos(a)) ** 2
    lo, hi = 1e-3, pi / 2 - 1e-3        # f falls from 8 to −8
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > value else (lo, mid)
    return cos(2 * lo)
