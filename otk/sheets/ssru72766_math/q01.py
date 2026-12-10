"""ข้อ 1 — (a + b + 1)² ≤ m(a² + b² + 1) (m = 3): the difference is (a − b)² + (a − 1)² + (b − 1)² ≥ 0, least value 0 at a = b = 1.

A proof item; the answer records the least value of m(a² + b² + 1) − (a + b + 1)². ``solve`` uses the minimiser a = b = 1/(m − 2) of the
positive-definite quadratic (m > 2): m − 1 − 2/(m − 2); ``check`` evaluates over an exact grid on −3…3, step 1/4.
"""

from fractions import Fraction

PARAMS = {"m": 3}
ANSWER = 0.0
VARIANTS = [{"m": 4}, {"m": 6}, {"m": Fraction(5, 2)}]
NOTE = "A proof; recorded as the least value of the difference of the two sides (0, so the inequality holds and is sharp)."


def solve(m=3):
    m = Fraction(m)
    return float(m - 1 - 2 / (m - 2))


def check(m=3):
    g = [Fraction(i, 4) for i in range(-12, 13)]
    return float(min(m * (a * a + b * b + 1) - (a + b + 1) ** 2 for a in g for b in g))
