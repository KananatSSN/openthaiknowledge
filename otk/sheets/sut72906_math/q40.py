"""ข้อ 40 — lim_{(x,y)→(a,a)} (e^{2x} − eˣ − e^{2y} + eʸ)/(eˣ − eʸ) = eˣ + eʸ − 1 → 2eᵃ − 1 = 3 (a = ln 2).

``check`` evaluates along several directions near (a, a).
"""

import math

PARAMS = {"a": math.log(2)}
ANSWER = 3.0
VARIANTS = [{"a": 0.0}, {"a": 1.0}, {"a": math.log(3)}]
TOL = 1e-6


def solve(a=math.log(2)):
    return 2 * math.exp(a) - 1


def check(a=math.log(2)):
    vals = []
    for ang in (0.1, 1.0, 2.0, 4.0):
        x, y = a + 1e-7 * math.cos(ang), a + 1e-7 * math.sin(ang)
        vals.append((math.exp(2 * x) - math.exp(x) - math.exp(2 * y) + math.exp(y)) / (math.exp(x) - math.exp(y)))
    return sum(vals) / len(vals)
