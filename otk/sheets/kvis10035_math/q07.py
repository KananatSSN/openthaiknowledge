"""ข้อ 7.1 — square ABCD of side s = 6√5, E the midpoint of AB: CE = √(s² + (s/2)²) = s√5/2 = 15.

The answer is CE. ``check`` uses coordinates.
"""

import math

PARAMS = {"s": 6 * math.sqrt(5)}
ANSWER = 15.0
VARIANTS = [{"s": 4.0}, {"s": 10.0}, {"s": 2 * math.sqrt(5)}]
TOL = 1e-9


def solve(s=6 * math.sqrt(5)):
    return s * math.sqrt(5) / 2


def check(s=6 * math.sqrt(5)):
    C, E = (s, 0.0), (s / 2, s)
    return math.dist(C, E)
