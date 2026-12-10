"""ข้อ 6 — A = 21/2, B = 1/2 + 25/31 = 81/62 and C = 49/31: B/C ≈ 0.83, A/B ≈ 8.04, 1/B ≈ 0.77 and 1/C ≈ 0.63, the least (option 4).

The answer is the option. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'top': 20}
ANSWER = 4
VARIANTS = [{'top': 10}, {'top': 5}, {'top': 40}]


def solve(top=20):
    A = Fraction(top + 1, 2)
    B = Fraction(1, 2) + 1 / (1 + 1 / (4 + Fraction(1, 6)))
    C = (3 + Fraction(1, 4) + Fraction(5, 6)) / (2 + Fraction(3, 4) - Fraction(1, 6))
    v = [B / C, A / B, 1 / B, 1 / C]
    return v.index(min(v)) + 1


def check(top=20):
    A = 1.0
    for k in range(2, top + 1):
        A *= 1 + 1 / k
    B = 0.5 + 1 / (1 + 1 / (4 + 1 / 6))
    C = (3.25 + 5 / 6) / (2.75 - 1 / 6)
    v = [B / C, A / B, 1 / B, 1 / C]
    return v.index(min(v)) + 1
