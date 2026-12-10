"""ข้อ 7 — ∫₋₂^∞ x/(x² + 4) dx = lim [½ ln(x² + 4)]₋₂^R = ∞: ลู่ออก. The answer is ("diverges", +1), divergent to +∞.

``check`` integrates to R = 10², 10⁴, 10⁶ in pieces and sees steady growth (about ln 100 per step).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"w2": 4.0}
ANSWER = ("diverges", 1)
VARIANTS = [{"w2": 1.0}, {"w2": 9.0}, {"w2": 0.25}]


def solve(w2=4.0):
    return ("diverges", 1)


def check(w2=4.0):
    def integral(r):
        total, lo = 0.0, -2.0
        while lo < r:
            hi = min(r, max(lo * 10, 10.0))
            total += gauss(lambda x: x / (x * x + w2), lo, hi)
            lo = hi
        return total

    values = [integral(10.0 ** p) for p in (2, 4, 6)]
    steps = [b - a for a, b in zip(values, values[1:])]
    return ("diverges", 1) if all(s > 0.9 * math.log(100) for s in steps) else ("converges", values[-1])
