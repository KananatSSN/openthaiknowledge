"""ข้อ 4 — a + b ในการสลับลำดับของข้อ 3: x runs over [0, √c], so a + b = √c = √(ln 3).

``check`` scans the region for the extreme x values.
"""

import math

PARAMS = {"m": 2.0, "c": math.log(3)}
ANSWER = math.sqrt(math.log(3))
VARIANTS = [{"m": 3.0}, {"c": 1.0}, {"c": 2.0}]
TOL = 1e-3


def solve(m=2.0, c=math.log(3)):
    return math.sqrt(c)


def check(m=2.0, c=math.log(3)):
    r, n = math.sqrt(c), 600
    xs = [x for i in range(n + 1) for j in range(n + 1)
          for x, y in [(r * i / n, m * r * j / n)] if y / m <= x <= r]
    return min(xs) + max(xs)
