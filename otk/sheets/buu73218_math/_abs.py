"""Key features of y = |a x − b| + c (a sketch item): vertex (b/a, c), x-intercepts where |a x − b| = −c, y-intercept |b| + c.
``features`` computes them; ``features_numeric`` finds the vertex by golden-section search and the intercepts by bisection."""

import math


def features(a, b, c):
    xv = b / a
    xs = () if c > 0 else tuple(sorted({(b - c) / a, (b + c) / a}))
    return ((xv, c), xs, abs(b) + c)


def features_numeric(a, b, c):
    def y(x):
        return abs(a * x - b) + c

    lo, hi = -100.0, 100.0
    g = (math.sqrt(5) - 1) / 2
    for _ in range(300):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, m2) if y(m1) < y(m2) else (m1, hi)
    xv = (lo + hi) / 2
    roots = []
    if y(xv) < 0:
        for lo, hi in ((xv - 100.0, xv), (xv, xv + 100.0)):
            for _ in range(200):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if y(lo) * y(mid) > 0 else (lo, mid)
            roots.append((lo + hi) / 2)
    return ((xv, y(xv)), tuple(sorted(roots)), y(0.0))
