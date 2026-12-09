"""ข้อ 7 — ∫₀ᵇ f((x − 1)/(x + 1))/(x + 1)² dx with u = (x − 1)/(x + 1), du = 2 dx/(x + 1)² (b = 2): = (1/2)∫₋₁^((b−1)/(b+1)) f(u) du =
(1/2)∫₋₁^(1/3) f. The given ∫₋₁⁰ f = 2020 fixes this only when b = 1 (then 1010); for b = 2 it is not determined.

The answer is the substitution's (factor, lower, upper). ``check`` confirms ∫₀ᵇ … = factor·∫ f over (lower, upper) by Simpson's rule for
three test functions f, searching the factor and limits among candidates.
"""

import math

from otk.sheets.ssru72762_math.q09 import _simpson

PARAMS = {"b": 2.0}
ANSWER = (0.5, -1.0, 1 / 3)
VARIANTS = [{"b": 1.0}, {"b": 3.0}, {"b": 0.5}]
TOL = 1e-9
NOTE = ("The paper asks to 'estimate' the integral given ∫₋₁⁰ f = 2020, but the substitution leads to (1/2)∫₋₁^(1/3) f, which that "
        "datum does not determine (the transcriber gives no answer). Recorded as the substitution's factor and limits.")


def solve(b=2.0):
    return (0.5, -1.0, (b - 1) / (b + 1))


def check(b=2.0):
    tests = [lambda t: 1.0, lambda t: t, lambda t: math.exp(t)]
    lhs = [_simpson(lambda x, f=f: f((x - 1) / (x + 1)) / (x + 1) ** 2, 0.0, b, 400) for f in tests]
    found = []
    for factor in (0.25, 0.5, 1.0, 2.0):
        for lo in (-1.0, 0.0):
            hi = (b - 1) / (b + 1)
            if all(abs(v - factor * _simpson(f, lo, hi, 400)) < 1e-8 for v, f in zip(lhs, tests)):
                found.append((factor, lo, hi))
    return found[0] if len(found) == 1 else None
