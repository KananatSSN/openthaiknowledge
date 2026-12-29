"""ข้อ 15 — Each student has 3 floors, 27 cases in all, and 3 of them put everyone on one floor: 1/9.

``check`` lists the cases."""
from fractions import Fraction
from itertools import product

PARAMS = {'floors': 4, 'students': 3}
ANSWER = Fraction(1, 9)
VARIANTS = [{'floors': 5}, {'students': 4}, {'floors': 7, 'students': 2}]


def solve(floors=4, students=3):
    return Fraction(1, (floors - 1) ** (students - 1))


def check(floors=4, students=3):
    cases = list(product(range(2, floors + 1), repeat=students))
    return Fraction(sum(len(set(c)) == 1 for c in cases), len(cases))
