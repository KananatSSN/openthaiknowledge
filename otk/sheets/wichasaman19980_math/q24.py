"""ข้อ 24 — aₙ = aₙ₊₁ − aₙ₋₁, so each term is 1/aₙ₋₁ − 1/aₙ₊₁ and the sum is 1/a₁ + 1/a₂ = 4/3.

``check`` adds the first 80 terms."""
from fractions import Fraction

PARAMS = {'a1': 1, 'a2': 3}
ANSWER = Fraction(4, 3)
VARIANTS = [{'a2': 2}, {'a1': 2, 'a2': 5}, {'a1': 4, 'a2': 1}]


def solve(a1=1, a2=3):
    return Fraction(1, a1) + Fraction(1, a2)


def check(a1=1, a2=3):
    total, prev, cur = Fraction(0), a1, a2
    for _ in range(80):
        nxt = prev + cur
        total += Fraction(cur, prev * nxt)
        prev, cur = cur, nxt
    return total
