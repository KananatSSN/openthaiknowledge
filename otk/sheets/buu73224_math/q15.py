"""ข้อ 15 — พื้นที่ระหว่าง y = 1 − x² และ y = x − 1 จาก x = 0 ถึง x = b (b = 2): they cross at x = 1;
∫₀¹(2 − x − x²) + ∫₁ᵇ(x² + x − 2) = 7/6 + 11/6 = 3.

The answer is 3. ``check`` integrates |difference| by Gauss quadrature on each side of the crossing.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 2.0}
ANSWER = 3.0
VARIANTS = [{"b": 1.5}, {"b": 3.0}, {"b": 2.5}]
TOL = 1e-10


def solve(b=2.0):
    right = (b ** 3 / 3 + b * b / 2 - 2 * b) - (1 / 3 + 1 / 2 - 2)
    return 7 / 6 + right


def check(b=2.0):
    def gap(x):
        return abs((1 - x * x) - (x - 1))

    return gauss(gap, 0.0, 1.0) + gauss(gap, 1.0, b)
