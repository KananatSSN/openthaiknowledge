"""ข้อ 18 — lim_{(x,y)→(0,2)}(√(x + 2y) − 2)/(x + 2y − 4): with u = x + 2y → 4, (√u − 2)/(u − 4) = 1/(√u + 2) → 1/4.

The answer is 1/4. Variants move the point to (0, y₀) with c = √(2y₀) in place of 2 (and c² in place of 4): 1/(2c).
``check`` evaluates near the point along several directions.
"""

import math

PARAMS = {"y0": 2.0}
ANSWER = 0.25
VARIANTS = [{"y0": 4.5}, {"y0": 0.5}, {"y0": 8.0}]
TOL = 1e-6


def solve(y0=2.0):
    return 1 / (2 * math.sqrt(2 * y0))


def check(y0=2.0):
    c = math.sqrt(2 * y0)
    vals = []
    for dx, dy in ((1.0, 0.0), (0.0, 1.0), (1.0, -0.3)):
        h = 1e-7
        x, y = h * dx, y0 + h * dy
        vals.append((math.sqrt(x + 2 * y) - c) / (x + 2 * y - c * c))
    return sum(vals) / len(vals)
