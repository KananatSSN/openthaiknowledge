"""ข้อ 4.1 (digest 13) — lim_{(x,y)→(0,0)} 3xy³/√(x² + y⁴) = 0: |x|·y² ≤ (x² + y⁴)/2, so |f| ≤ (3/2)|y|√(x² + y⁴) → 0.

A "show that" item; the answer records the limit 0. ``check`` takes the largest |f| over circles of radius 10⁻⁶ (by angle) and
confirms it is below the bound.
"""

import math

PARAMS = {"c": 3.0}
ANSWER = 0.0
VARIANTS = [{"c": 1.0}, {"c": -2.0}, {"c": 10.0}]
TOL = 1e-9
NOTE = "A 'show that' item; recorded as the limit."


def solve(c=3.0):
    return 0.0


def check(c=3.0):
    rho = 1e-6
    worst = max(abs(c * x * y ** 3 / math.sqrt(x * x + y ** 4))
                for x, y in ((rho * math.cos(2 * math.pi * i / 3600), rho * math.sin(2 * math.pi * i / 3600)) for i in range(3600))
                if x or y)
    return 0.0 if worst < abs(c) * rho ** 2 else worst
