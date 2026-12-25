"""ข้อ 45 — P(B − A) = 0.24 and the two one-sided parts add to 0.38, so P(A − B) = 0.14.

The values are in hundredths. ``check`` builds 100 equal outcomes."""
from fractions import Fraction

PARAMS = {'b': 30, 'both': 6, 'one': 38}
ANSWER = Fraction(7, 50)
VARIANTS = [{'one': 50}, {'both': 20}, {'b': 45, 'both': 15, 'one': 60}]


def solve(b, both, one):
    return Fraction(one - b + both, 100)


def check(b, both, one):
    B = set(range(b))
    for a in range(both, 101):
        A = set(range(b - both, b - both + a))
        if len((A | B) - (A & B)) == one and len(A & B) == both:
            return Fraction(len(A - B), 100)
    return None
