"""ข้อ 22 — a = Q₁ = 10 and b = 119 − 95 = 24. The mean deviation is 6, 6/17 ≈ 0.35; (24 − 10)/(24 + 10) = 7/17 ≈ 0.41.

``total`` and ``q1`` are the 7·17 = 119 and 10. The answer is the two coefficients. ``check`` tries whole a and b."""
from fractions import Fraction

PARAMS = {'total': 119, 'q1': 10}
ANSWER = (Fraction(6, 17), Fraction(7, 17))
VARIANTS = [{'total': 120}, {'total': 118}, {'q1': 11}]


def solve(total, q1):
    b = total - 85 - q1
    m = Fraction(total, 7)
    return sum(abs(x - m) for x in (8, q1, 12, 17, 22, b, 26)) / total, Fraction(b - q1, b + q1)


def check(total, q1):
    for a in range(8, 13):
        for b in range(22, 27):
            data = sorted((8, a, 12, 17, 22, b, 26))
            low, high = data[1], data[5]                  # places 2 and 6 of 7
            if sum(data) == total and low == q1:
                m = Fraction(sum(data), 7)
                return sum(abs(x - m) for x in data) / 7 / m, Fraction(high - low, high + low)
    return None
