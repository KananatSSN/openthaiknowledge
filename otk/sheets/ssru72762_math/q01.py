"""ข้อ 1 — f(x) = (x² − 1) + (x − 1)² = 2x² − 2x is continuous at x₀ = 1: lim f = f(1) = 0 (|f(x) − f(1)| = 2|x||x − 1|).

A proof by ε–δ; the answer records lim (x → x₀) f(x), which equals f(x₀). ``solve`` evaluates f(x₀) exactly; ``check`` reads the
limit off both sides numerically (``ssru72761_math._ana``).
"""

from otk.sheets.ssru72761_math._ana import limit_at_point, numeric_at_point

PARAMS = {"x0": 1}
ANSWER = 0.0
VARIANTS = [{"x0": 0}, {"x0": 3}, {"x0": -2}]
TOL = 1e-6
NOTE = "A proof; recorded as the limit at x₀, which equals f(x₀)."
F = (2, -2, 0)


def solve(x0=1):
    return limit_at_point(F, (1,), x0)


def check(x0=1):
    return numeric_at_point(lambda x: (x * x - 1) + (x - 1) ** 2, x0)
