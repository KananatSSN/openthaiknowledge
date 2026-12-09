"""ข้อ 19 — y = (log₁₀(c sin x))^{√x} (c = 1 as printed). Since sin x ≤ 1, log₁₀(sin x) ≤ 0: the base is never positive, so y
is not defined as a real function (the transcriber's answer is the formal derivative). Where the base L = log₁₀(c sin x) is
positive (c > 10), y′ = y(ln L/(2√x) + √x cot x/(L ln 10)).

The answer is "undefined" as printed; for the variants, y′ at x = 1. ``check`` scans sin x on a grid for a positive base and
differences y numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 1.0}
ANSWER = "undefined"
VARIANTS = [{"c": 20.0}, {"c": 100.0}, {"c": 2.0}]
TOL = 1e-6
NOTE = "As printed, log₁₀(sin x) ≤ 0, so the power is undefined for real x; the transcriber's formula is the formal derivative."


def solve(c=1.0):
    if math.log10(c) <= 0:                  # the largest base, at sin x = 1
        return "undefined"
    x = 1.0
    L = math.log10(c * math.sin(x))
    y = L ** math.sqrt(x)
    return y * (math.log(L) / (2 * math.sqrt(x)) + math.sqrt(x) / math.tan(x) / (L * math.log(10)))


def check(c=1.0):
    best = max(math.log10(c * math.sin(k * math.pi / 2000)) for k in range(1, 2000))
    if best <= 1e-12:
        return "undefined"
    return deriv(lambda x: math.log10(c * math.sin(x)) ** math.sqrt(x), 1.0)
