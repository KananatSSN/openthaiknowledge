"""ข้อ 11 — พื้นที่ระหว่าง y = x³ กับ y = −x จาก x = −a ถึง b (a = 2, b = 3): x³ + x = x(x² + 1) changes sign only at 0, so
the area is [−x⁴/4 − x²/2]₋ₐ⁰ + [x⁴/4 + x²/2]₀ᵇ = (a⁴/4 + a²/2) + (b⁴/4 + b²/2) = 6 + 99/4 = 123/4.

The answer is 123/4. ``check`` integrates |x³ + x| by Gauss quadrature on each side of 0.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 2.0, "b": 3.0}
ANSWER = 123 / 4
VARIANTS = [{"a": 1.0}, {"b": 2.0}, {"a": 0.5, "b": 1.5}]
TOL = 1e-10


def solve(a=2.0, b=3.0):
    return a ** 4 / 4 + a * a / 2 + b ** 4 / 4 + b * b / 2


def check(a=2.0, b=3.0):
    return gauss(lambda x: abs(x ** 3 + x), -a, 0.0) + gauss(lambda x: abs(x ** 3 + x), 0.0, b)
