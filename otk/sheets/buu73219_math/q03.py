"""ข้อ 3 — กราฟของ y = √(c − x) (x ≤ 1), (x − 1)² (x > 1) (c = 2): the left branch falls to (1, √(c − 1)) = (1, 1) (closed
dot), the right parabola starts from (1, 0) (open), so the graph jumps at x = 1; the y-intercept is √c.

A sketch with no printed answer; recorded as (y-intercept, f(1), lim_{x→1⁺} f) = (√2, 1, 0).
``check`` evaluates the pieces numerically.
"""

import math

PARAMS = {"c": 2.0}
ANSWER = (math.sqrt(2), 1.0, 0.0)
VARIANTS = [{"c": 5.0}, {"c": 1.0}, {"c": 10.0}]
TOL = 1e-7
NOTE = "A sketch, with no printed answer; recorded as the y-intercept, f(1) and the right-hand limit at 1."


def solve(c=2.0):
    return (math.sqrt(c), math.sqrt(c - 1), 0.0)


def check(c=2.0):
    def f(x):
        return math.sqrt(c - x) if x <= 1 else (x - 1) ** 2

    return (f(0.0), f(1.0), f(1 + 1e-9))
