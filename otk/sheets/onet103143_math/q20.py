"""ข้อ 20 — aₙ = 2 − n/2, so a₄₀ + a₄₂ = −18 − 19 = −37, twice a₄₁.

``check`` steps through the sequence."""
from fractions import Fraction

PARAMS = {'first': Fraction(3, 2), 'second': 1, 'places': (40, 42)}
ANSWER = -37
VARIANTS = [{'places': (10, 20)}, {'second': 2}]


def solve(first=Fraction(3, 2), second=1, places=(40, 42)):
    return float(2 * first + (sum(places) - 2) * (second - first))


def check(first=Fraction(3, 2), second=1, places=(40, 42)):
    terms, step = [Fraction(first)], second - first
    while len(terms) < max(places):
        terms.append(terms[-1] + step)
    return float(terms[places[0] - 1] + terms[places[1] - 1])
