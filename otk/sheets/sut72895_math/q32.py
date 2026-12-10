"""ข้อ 32 — lim_{(x,y)→(a,a)} (x⁴ − y⁴)/(x − y) = (x + y)(x² + y²) → 4a³ = 4 (a = 1).

``check`` evaluates along several directions very close to (a, a), off the line x = y.
"""

import math

PARAMS = {"a": 1.0}
ANSWER = 4.0
VARIANTS = [{"a": 2.0}, {"a": -1.0}, {"a": 0.5}]
TOL = 1e-6


def solve(a=1.0):
    return 4 * a ** 3


def check(a=1.0):
    vals = []
    for ang in (0.1, 1.0, 2.0, 4.0):
        x, y = a + 1e-7 * math.cos(ang), a + 1e-7 * math.sin(ang)
        vals.append((x ** 4 - y ** 4) / (x - y))
    return sum(vals) / len(vals)
