"""ข้อ 2 — A is x < 0 or x > 1, B = {−1, 1} and C = {1}: −1 is in A and 1 is in C, so B ⊂ A ∪ C.

``b`` and ``c`` are the 1 and 2 of B and C. The answer lists the true options.
``check`` uses numbers in quarters."""
from fractions import Fraction

PARAMS = {'b': 1, 'c': 2}
ANSWER = 'B ⊂ A ∪ C'
VARIANTS = [{'b': 4}, {'c': 1}, {'c': 4}]


def solve(b=1, c=2):
    r = round(b ** 0.5)
    B, C = {-r, r}, set(range(1, c))             # x² = b and 0 < x < c

    def in_a(x):
        return x < 0 or x > 1
    options = {'B ⊂ A ∪ C': all(in_a(x) or x in C for x in B), 'B ∩ C ⊂ A': all(in_a(x) for x in B & C),
               'A ∩ B ⊂ C': all(x in C for x in B if in_a(x)), 'A ⊂ B ∪ C': False,
               'C ⊂ A ∩ B': all(in_a(x) and x in B for x in C)}
    return ', '.join(o for o, t in options.items() if t)


def check(b=1, c=2):
    grid = [Fraction(k, 4) for k in range(-40, 41)]
    A = {x for x in grid if x * (x - 1) > 0}
    B = {x for x in grid if x.denominator == 1 and x * x == b}
    C = {x for x in grid if x.denominator == 1 and x * (x - c) < 0}
    options = {'B ⊂ A ∪ C': B <= A | C, 'B ∩ C ⊂ A': B & C <= A, 'A ∩ B ⊂ C': A & B <= C,
               'A ⊂ B ∪ C': A <= B | C, 'C ⊂ A ∩ B': C <= A & B}
    return ', '.join(o for o, t in options.items() if t)
