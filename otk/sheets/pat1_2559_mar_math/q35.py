"""ข้อ 35 — aₙ has ratio 1/3, so a₁ = 2 · 81 = 162; bₙ has first term 81 and ratio 1/6: 81 · 6/5 = 97.2.

q and p are the 3 and 2, and a5 is a₅. ``check`` steps back from a₅ and adds 80 terms."""
from fractions import Fraction

PARAMS = {'q': 3, 'p': 2, 'a5': 2}
ANSWER = Fraction(486, 5)
VARIANTS = [{'a5': 5}, {'q': 2}, {'q': 4, 'p': 3, 'a5': 1}]


def solve(q, p, a5):
    return Fraction(a5 * q ** 4, p) / (1 - Fraction(1, p * q))


def check(q, p, a5):
    a = a5
    for _ in range(4):
        a *= q
    total = 0.0
    for n in range(1, 81):
        total += a / p ** n
        a /= q
    return total
