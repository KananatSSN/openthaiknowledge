"""ข้อ 34 — Q₃ − Q₁ = 12 and (Q₃ − Q₁)/(Q₃ + Q₁) = 0.6 give Q₃ + Q₁ = 20, and the mean is halfway: 10.

``qd`` and ``c`` are the 6 and 0.6. ``check`` tries Q₁ in tenths."""
from fractions import Fraction

PARAMS = {'qd': 6, 'c': Fraction(3, 5)}
ANSWER = 10
VARIANTS = [{'qd': 3}, {'c': Fraction(1, 5)}, {'qd': 5, 'c': Fraction(1, 4)}]


def solve(qd, c):
    return qd / c


def check(qd, c):
    for k in range(-1000, 5000):
        q1 = Fraction(k, 10)
        q3 = q1 + 2 * qd
        if q1 + q3 != 0 and (q3 - q1) / (q3 + q1) == c:
            return (q1 + q3) / 2
    return None
