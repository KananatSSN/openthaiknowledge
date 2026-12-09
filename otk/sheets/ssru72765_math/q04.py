"""ข้อ 4.1 — f(x) = x + c ln x on R⁺ (c = 1) is injective: f′ = 1 + c/x > 0 for c ≥ 0 (for c < 0, f′ changes sign at x = −c).

A "show that" item; the answer records the verdict. ``check`` samples f on (0, 40] and tests that its steps keep one sign.
"""

import math

PARAMS = {"c": 1.0}
ANSWER = "injective"
VARIANTS = [{"c": 0.0}, {"c": 3.0}, {"c": -2.0}]
NOTE = "A 'show that' item; recorded as the verdict."


def solve(c=1.0):
    return "injective" if c >= 0 else "not injective"


def check(c=1.0):
    ys = [x / 100 + c * math.log(x / 100) for x in range(1, 4001)]
    steps = [b - a for a, b in zip(ys, ys[1:])]
    return "injective" if all(s > 0 for s in steps) or all(s < 0 for s in steps) else "not injective"
