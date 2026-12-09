"""ข้อ 1 — กราฟของ y = (2x + 100)² − 1 (x < −48), |x + d| + h (x ≥ −48) (d = 47, h = 2): the parabola's vertex is (−50, −1) and it
rises to an open dot (−48, 15); the V starts at the filled dot (−48, |d − 48| + h) = (−48, 3) and has its corner at (−d, h) = (−47, 2).

A sketch with no printed answer; recorded as (parabola vertex, open-dot height, filled-dot height, corner).
``check`` finds the vertex and corner by golden-section search and evaluates the pieces at −48.
"""

import math

PARAMS = {"d": 47.0, "h": 2.0}
ANSWER = ((-50.0, -1.0), 15.0, 3.0, (-47.0, 2.0))
VARIANTS = [{"d": 45.0}, {"h": -1.0}, {"d": 40.0, "h": 5.0}]
TOL = 1e-6
NOTE = "A sketch, with no printed answer; recorded as the key features that fix it."


def _f(x, d, h):
    return (2 * x + 100) ** 2 - 1 if x < -48 else abs(x + d) + h


def solve(d=47.0, h=2.0):
    return ((-50.0, -1.0), 15.0, abs(d - 48) + h, (-d, h))


def check(d=47.0, h=2.0):
    def argmin(lo, hi):
        g = (math.sqrt(5) - 1) / 2
        for _ in range(200):
            m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
            lo, hi = (lo, m2) if _f(m1, d, h) < _f(m2, d, h) else (m1, hi)
        x = (lo + hi) / 2
        return (round(x, 6), _f(x, d, h))

    return (argmin(-60.0, -48.000001), _f(-48 - 1e-12, d, h), _f(-48.0, d, h), argmin(-48.0, 0.0))
