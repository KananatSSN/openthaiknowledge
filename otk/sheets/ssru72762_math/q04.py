"""ข้อ 4.1 — f(x) = x − ce^(−x) (c = 1) is injective: f′ = 1 + ce^(−x) > 0 for c ≥ 0, so f is strictly increasing (for c < 0, f′ changes sign).

A "show that" item; the answer records the verdict. ``check`` samples f on [−20, 20] and looks for a repeated value (non-monotonic
steps).
"""

import math

PARAMS = {"c": 1.0}
ANSWER = "injective"
VARIANTS = [{"c": 0.0}, {"c": 3.0}, {"c": -1.0}]
NOTE = "A 'show that' item; recorded as the verdict."


def solve(c=1.0):
    return "injective" if c >= 0 else "not injective"


def check(c=1.0):
    ys = [x / 100 - c * math.exp(-x / 100) for x in range(-2000, 2001)]
    steps = [b - a for a, b in zip(ys, ys[1:])]
    return "injective" if all(s > 0 for s in steps) or all(s < 0 for s in steps) else "not injective"
