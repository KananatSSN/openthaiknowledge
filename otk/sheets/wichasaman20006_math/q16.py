"""ข้อ 16 — centre (0, 2), c = √(9 + 16) = 5, F = (5, 2). The distance from a focus to either asymptote is b = 4, so
the radius is 4.

x²/a2 − (y − k)²/b2 = 1. ``check`` finds the nearest point of each asymptote to F by ternary search."""
import math

PARAMS = {'a2': 9, 'b2': 16, 'k': 2}
ANSWER = 4
TOL = 1e-7
VARIANTS = [{'a2': 16, 'b2': 9}, {'a2': 4, 'b2': 5, 'k': 1}, {'a2': 1, 'b2': 3, 'k': 5}]


def solve(a2=9, b2=16, k=2):
    return math.sqrt(b2)


def check(a2=9, b2=16, k=2):
    F = (math.sqrt(a2 + b2), k)
    assert F[0] > 0 and F[1] > 0
    s = math.sqrt(b2 / a2)
    dists = []
    for m in (s, -s):
        d = lambda t: math.hypot(t - F[0], k + m * t - F[1])
        lo, hi = -1000.0, 1000.0
        for _ in range(300):
            m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, m2) if d(m1) < d(m2) else (m1, hi)
        dists.append(d((lo + hi) / 2))
    assert abs(dists[0] - dists[1]) < 1e-9
    return dists[0]
