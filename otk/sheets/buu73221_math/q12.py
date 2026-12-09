"""ข้อ 12 — พื้นที่แรเงาระหว่าง y = x², y = x และ x = −1 ถึง x = 1: ∫₋₁⁰(x² − x)dx + ∫₀¹(x − x²)dx = 5/6 + 1/6 = 1.

The paper asks for the integrals without evaluating them; the answer records their value, 1. ``check`` integrates
|x − x²| by Gauss quadrature on each side of 0.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 1.0}
ANSWER = 1.0
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-10
NOTE = "The paper asks for the integral expression only; the recorded answer is its value."


def solve(a=1.0):
    """Left end x = −a: ∫₋ₐ⁰(x² − x)dx = a³/3 + a²/2."""
    return a ** 3 / 3 + a * a / 2 + 1 / 6


def check(a=1.0):
    return gauss(lambda x: x * x - x, -a, 0.0) + gauss(lambda x: x - x * x, 0.0, 1.0)
