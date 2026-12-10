"""ข้อ 48 — lim_{(x,y)→(a,a)} (xⁿ − yⁿ)/(x − y) = n aⁿ⁻¹ (n = 3, a = 1): 3. ``check`` evaluates along several directions near (a, a)."""

import math

PARAMS = {"n": 3, "a": 1.0}
ANSWER = 3.0
VARIANTS = [{"n": 4}, {"a": 2.0}, {"n": 5, "a": -1.0}]
TOL = 1e-6


def solve(n=3, a=1.0):
    return n * a ** (n - 1)


def check(n=3, a=1.0):
    vals = []
    for ang in (0.1, 1.0, 2.0, 4.0):
        x, y = a + 1e-7 * math.cos(ang), a + 1e-7 * math.sin(ang)
        vals.append((x ** n - y ** n) / (x - y))
    return sum(vals) / len(vals)
