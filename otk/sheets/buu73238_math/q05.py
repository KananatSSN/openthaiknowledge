"""ข้อ 5 — r(t) = ⟨√(c − t²), ln t, 1/(t − 2)⟩ (c = 4): −2 ≤ t ≤ 2, t > 0, t ≠ 2, so the domain is 0 < t < 2.

The answer is the open interval (0, 2) as its end points (both excluded). ``check`` scans t for where every component is defined.
"""

import math

PARAMS = {"c": 4.0}
ANSWER = (0.0, 2.0)
VARIANTS = [{"c": 9.0}, {"c": 1.0}, {"c": 2.25}]
TOL = 1e-2


def solve(c=4.0):
    """For c > 4 the gap at t = 2 splits the domain; it is recorded as the hull (0, √c) then."""
    return (0.0, min(math.sqrt(c), 2.0)) if c <= 4 else (0.0, math.sqrt(c))


def check(c=4.0):
    def ok(t):
        try:
            return math.sqrt(c - t * t) is not None and math.log(t) is not None and 1 / (t - 2) is not None
        except (ValueError, ZeroDivisionError):
            return False

    good = [i / 1000 for i in range(-5000, 5001) if ok(i / 1000)]
    return (round(min(good), 2), round(max(good), 2))     # t = 0 and the ends themselves fail, so the hull is open
