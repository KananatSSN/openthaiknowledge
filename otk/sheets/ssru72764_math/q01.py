"""ข้อ 1 — a² + b² + c ≥ a + b (c = 1/2): a² + b² + c − a − b = (a − 1/2)² + (b − 1/2)² + c − 1/2, least value c − 1/2 = 0 at a = b = 1/2.

A proof item; the answer records the least value of the difference. ``solve`` completes the square; ``check`` evaluates over an exact
grid on −3…3 (step 1/4).
"""

from fractions import Fraction

PARAMS = {"c": 0.5}
ANSWER = 0.0
VARIANTS = [{"c": 1.0}, {"c": 0.0}, {"c": 2.25}]
NOTE = "A proof; recorded as the least value of a² + b² + c − a − b (0, so the inequality holds and is sharp)."


def solve(c=0.5):
    return float(Fraction(c) - Fraction(1, 2))


def check(c=0.5):
    g = [Fraction(i, 4) for i in range(-12, 13)]
    return float(min(a * a + b * b + Fraction(c) - a - b for a in g for b in g))
