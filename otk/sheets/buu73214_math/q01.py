"""ข้อ 1 — จุดวิกฤตของ f = a x⁴ + b x³ + c (3, −8, 6): f′ = 12x³ − 24x² = 12x²(x − 2), so x = 0 and x = 2.

The answer is the sorted critical points (0, 2). ``check`` takes numpy's roots of f′ (``_poly``).
"""

from ._poly import critical, critical_numeric

PARAMS = {"a": 3.0, "b": -8.0, "c": 6.0}
ANSWER = (0.0, 2.0)
VARIANTS = [{"b": 4.0}, {"a": 1.0}, {"a": -2.0, "b": 6.0}]
TOL = 1e-6


def solve(a=3.0, b=-8.0, c=6.0):
    return critical(a, b)


def check(a=3.0, b=-8.0, c=6.0):
    return critical_numeric(a, b, c)
