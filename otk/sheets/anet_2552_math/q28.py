"""ข้อ 28 — the three parts add to P(A ∪ B) = 0.45, so the rest is 0.55.

``parts`` are the three probabilities. ``check`` counts 100 equal outcomes."""
from fractions import Fraction

PARAMS = {'parts': (Fraction(3, 20), Fraction(3, 20), Fraction(3, 20))}
ANSWER = Fraction(11, 20)
VARIANTS = [{'parts': (Fraction(1, 5), Fraction(1, 10), 0)}, {'parts': (Fraction(1, 4), Fraction(1, 4), Fraction(1, 2))},
            {'parts': (0, Fraction(3, 10), Fraction(1, 100))}]


def solve(parts):
    return 1 - sum(parts)


def check(parts):
    b, a, both = (int(100 * p) for p in parts)
    A = set(range(a + both))
    B = set(range(a, a + both + b))
    return Fraction(len(set(range(100)) - (A | B)), 100)
