"""ข้อ 2 — กราฟของ y = m x + 1 (x < 1), √x (x ≥ 1) (m = −2): the line has y-intercept 1 and ends at an open dot (1, m + 1) = (1, −1);
the root curve starts at the filled dot (1, 1), so the graph jumps at x = 1.

A sketch with no printed answer; recorded as (y-intercept, open-dot height, filled-dot height). ``check`` evaluates the pieces.
"""

import math

PARAMS = {"m": -2.0}
ANSWER = (1.0, -1.0, 1.0)
VARIANTS = [{"m": 0.0}, {"m": 3.0}, {"m": -0.5}]
TOL = 1e-9
NOTE = "A sketch, with no printed answer; recorded as the key features that fix it."


def solve(m=-2.0):
    return (1.0, m + 1, 1.0)


def check(m=-2.0):
    def y(x):
        return m * x + 1 if x < 1 else math.sqrt(x)

    return (y(0.0), y(1 - 1e-12), y(1.0))
