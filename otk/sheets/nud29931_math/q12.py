"""ข้อ 12 — A * B = (A·B)/(A/B) = B²: 2/5 * 4/5 = 16/25, so (y − x)/(2y) = 9/50 = 18% (option 2).

The answer is the percentage. ``solve`` uses B²; ``check`` evaluates the definition.
"""

from fractions import Fraction

PARAMS = {"A": Fraction(2, 5), "B": Fraction(4, 5)}
ANSWER = 18.0
VARIANTS = [{"B": Fraction(1, 2)}, {"A": Fraction(3, 7)}, {"B": Fraction(2, 3)}]
TOL = 1e-12


def solve(A=Fraction(2, 5), B=Fraction(4, 5)):
    r = B * B
    return float((r.denominator - r.numerator) / Fraction(2 * r.denominator) * 100)


def check(A=Fraction(2, 5), B=Fraction(4, 5)):
    r = (A * B) / (A / B)
    x, y = r.numerator, r.denominator
    return float(Fraction(y - x, 2 * y) * 100)
