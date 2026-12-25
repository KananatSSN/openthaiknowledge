"""ข้อ 2 — outside A is 5/6 and outside both ½, so B − A has 5/6 − ½ = 1/3.

``not_a`` and ``neither`` are the two chances. ``check`` counts 60 equal outcomes."""
from fractions import Fraction

PARAMS = {'not_a': Fraction(5, 6), 'neither': Fraction(1, 2)}
ANSWER = Fraction(1, 3)
VARIANTS = [{'neither': Fraction(1, 3)}, {'not_a': Fraction(3, 4)}, {'not_a': Fraction(1, 2), 'neither': 0}]


def solve(not_a, neither):
    return not_a - neither


def check(not_a, neither):
    S = set(range(60))
    A = set(range(int(60 * (1 - not_a))))
    none = set(sorted(S - A)[:int(60 * neither)])
    B = S - none
    return Fraction(len(B - A), 60)
