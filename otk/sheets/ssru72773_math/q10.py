"""ข้อ 10 — (x² + n)/(nx³ + x) → 1/x³ uniformly on [a, b] = [1, 2], so the integrals converge to ∫₁² x⁻³ dx = (1/a² − 1/b²)/2 = 3/8.

The answer is the limit. ``check`` integrates by Simpson's rule at n = 10⁹.
"""

from otk.sheets.ssru72762_math.q09 import _simpson

PARAMS = {"a": 1.0, "b": 2.0}
ANSWER = 0.375
VARIANTS = [{"b": 3.0}, {"a": 2.0, "b": 4.0}, {"a": 0.5}]
TOL = 1e-6
NOTE = "The paper asks to prove the limit exists and evaluate it; recorded as its value."


def solve(a=1.0, b=2.0):
    return (1 / a ** 2 - 1 / b ** 2) / 2


def check(a=1.0, b=2.0):
    n = 10 ** 9
    return _simpson(lambda x: (x * x + n) / (n * x ** 3 + x), a, b, 2000)
