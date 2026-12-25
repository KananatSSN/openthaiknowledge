"""ข้อ 23 — aₙ = (2ⁿ⁺¹ − 1)/9ⁿ, so the sum is 2·(2/9)/(7/9) − (1/9)/(8/9) = 4/7 − 1/8 = 25/56.

2 is ``p`` and 3²ⁿ is qⁿ. ``check`` adds 200 terms."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 9}
ANSWER = Fraction(25, 56)
VARIANTS = [{'p': 3}, {'q': 4}, {'p': 5, 'q': 16}]


def solve(p, q):
    return (Fraction(p * p, q - p) - Fraction(1, q - 1)) / (p - 1)


def check(p, q):
    total, top = 0.0, 1.0
    for n in range(1, 201):
        top += p ** n
        total += top / q ** n
    return total
