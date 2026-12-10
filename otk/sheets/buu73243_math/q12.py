"""ข้อ 12 — Σn(x + c)^{n+1}/Rⁿ (c = 3, R = 5): by the ratio test |x + c| < R, so −8 < x < 2; at both ends |terms| = nR → ∞, so
neither end is included.

The answer is (left end, right end, left included?, right included?). ``check`` takes the radius from the root test at n = 10¹²
and looks at the terms' size at each end at n = 10⁹.
"""

import math

from otk.sheets.buu73246_math._conv import root

PARAMS = {"c": 3.0, "R": 5.0}
ANSWER = (-8.0, 2.0, False, False)
VARIANTS = [{"c": 0.0}, {"R": 1.0}, {"c": -2.0, "R": 3.0}]
TOL = 1e-4


def solve(c=3.0, R=5.0):
    return (-c - R, -c + R, False, False)


def check(c=3.0, R=5.0):
    radius = round(1 / root(lambda n: math.log(n) - n * math.log(R), 10 ** 12), 6)
    n = 10 ** 9
    log_end = math.log(n) + (n + 1) * math.log(radius) - n * math.log(R)      # |term| at either end
    included = log_end < -13.8
    return (-c - radius, -c + radius, included, included)
