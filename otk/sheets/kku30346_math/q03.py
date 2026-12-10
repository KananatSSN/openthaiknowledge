"""ข้อ 3 — 85/69 = 1 + 1/(4 + 1/(3 + 1/5)): A + B + C = 12.

The answer is A + B + C. ``solve`` runs the continued-fraction steps; ``check`` searches A, B, C."""

from fractions import Fraction

PARAMS = {'p': 85, 'q': 69}
ANSWER = 12
VARIANTS = [{'p': 43, 'q': 30}, {'p': 100, 'q': 77}, {'p': 29, 'q': 23}]


def solve(p=85, q=69):
    terms = []
    while q:
        terms.append(p // q)
        p, q = q, p % q
    return sum(terms[1:]) if len(terms) == 4 else None


def check(p=85, q=69):
    hits = {A + B + C for A in range(1, 60) for B in range(1, 60) for C in range(2, 60)
            if 1 + 1 / (A + 1 / (B + Fraction(1, C))) == Fraction(p, q)}
    return hits.pop() if len(hits) == 1 else None
