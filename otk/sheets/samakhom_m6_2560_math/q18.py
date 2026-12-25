"""ข้อ 18 — the distances differ by 6 and multiply to 25, and F₁F₂² = 72: cos P = (36 + 50 − 72)/50, sin P = 24/25 and the area is 12.

``c`` is the 9 and ``v`` the 25. ``check`` moves P along the curve."""
import math

PARAMS = {'c': 9, 'v': 25}
ANSWER = 12
VARIANTS = [{'v': 41}, {'c': 1, 'v': 3}, {'c': 4, 'v': 10}]


def solve(c, v):
    cos = (4 * c + 2 * v - 8 * c) / (2 * v)
    return v * math.sqrt(1 - cos * cos) / 2


def check(c, v):
    r, f = math.sqrt(c), math.sqrt(2 * c)
    P = lambda t: (r * math.cosh(t), r * math.sinh(t))
    lo, hi = 0.0, 20.0
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if math.dist(P(t), (f, 0)) * math.dist(P(t), (-f, 0)) < v else (lo, t)
    return f * P(lo)[1]
