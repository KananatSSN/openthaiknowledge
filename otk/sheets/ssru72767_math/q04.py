"""ข้อ 4.1 — f(x) = eˣ − ce⁻ˣ (c = 1) is injective: f′ = eˣ + ce⁻ˣ > 0 for c ≥ 0 (for c < 0, f′ changes sign).

A "show that" item; the answer records the verdict. ``check`` samples f on [−20, 20] and tests that its steps keep one sign.
"""

import math

PARAMS = {"c": 1.0}
ANSWER = "injective"
VARIANTS = [{"c": 0.0}, {"c": 3.0}, {"c": -1.0}]
NOTE = "A 'show that' item; recorded as the verdict."


def solve(c=1.0):
    return "injective" if c >= 0 else "not injective"


def check(c=1.0):
    ys = [math.exp(x / 100) - c * math.exp(-x / 100) for x in range(-2000, 2001)]
    steps = [b - a for a, b in zip(ys, ys[1:])]
    return "injective" if all(s > 0 for s in steps) or all(s < 0 for s in steps) else "not injective"
