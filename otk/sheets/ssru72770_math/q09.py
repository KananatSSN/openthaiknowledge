"""ข้อ 9 — lim (x → x₀⁻) c/√(x₀ − x) = +∞ ((x₀, c) = (2, 1)): given M, take δ = (c/M)².

A proof by definition; the answer records the limit. ``solve`` uses the sign of c; ``check`` evaluates at x₀ − h for h = 10⁻¹⁴,
10⁻¹⁶, 10⁻¹⁸ (``ssru72761_math._ana.classify``).
"""

import math

from otk.sheets.ssru72761_math._ana import classify

PARAMS = {"x0": 2.0, "c": 1.0}
ANSWER = "+inf"
VARIANTS = [{"x0": 0.0}, {"c": -3.0}, {"x0": -5.0, "c": 0.1}]
NOTE = "A proof by definition; recorded as the limit."


def solve(x0=2.0, c=1.0):
    return "+inf" if c > 0 else "-inf"


def check(x0=2.0, c=1.0):
    return classify([c / math.sqrt(h) for h in (10.0 ** -14, 10.0 ** -16, 10.0 ** -18)])
