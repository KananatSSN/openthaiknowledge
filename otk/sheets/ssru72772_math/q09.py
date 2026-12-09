"""ข้อ 9 — lim (x → x₀⁺) √(x² − x₀²) = 0 (x₀ = 1): √(x² − 1) = √((x − 1)(x + 1)) < √(3δ) for 1 < x < 1 + δ ≤ 2, so δ = min(1, ε²/3).

A proof by definition; the answer records the limit. ``check`` evaluates at x = x₀ + h for h = 10⁻¹⁴, 10⁻¹⁶, 10⁻¹⁸, computing
x² − x₀² as h(2x₀ + h) to avoid cancellation (``ssru72761_math._ana.classify``).
"""

import math

from otk.sheets.ssru72761_math._ana import classify

PARAMS = {"x0": 1.0}
ANSWER = 0.0
VARIANTS = [{"x0": 2.0}, {"x0": 0.5}, {"x0": 10.0}]
TOL = 1e-6
NOTE = "A proof by definition; recorded as the limit."


def solve(x0=1.0):
    return 0.0


def check(x0=1.0):
    return classify([math.sqrt(h * (2 * x0 + h)) for h in (1e-14, 1e-16, 1e-18)])
