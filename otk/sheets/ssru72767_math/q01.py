"""ข้อ 1 — f(x) = x³ + 1 is continuous at x₀ = 1: lim f = f(1) = 2 (|x³ − 1| = |x − 1||x² + x + 1| ≤ 7|x − 1| for |x − 1| < 1).

A proof by ε–δ; the answer records lim (x → x₀) f(x). ``solve`` evaluates f(x₀) exactly; ``check`` reads the limit off both sides
numerically (``ssru72761_math._ana``).
"""

from otk.sheets.ssru72761_math._ana import limit_at_point, numeric_at_point

PARAMS = {"x0": 1}
ANSWER = 2.0
VARIANTS = [{"x0": 0}, {"x0": 2}, {"x0": -1}]
TOL = 1e-6
NOTE = "A proof; recorded as the limit at x₀, which equals f(x₀)."


def solve(x0=1):
    return limit_at_point((1, 0, 0, 1), (1,), x0)


def check(x0=1):
    return numeric_at_point(lambda x: x ** 3 + 1, x0)
