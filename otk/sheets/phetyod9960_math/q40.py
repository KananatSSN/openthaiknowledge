"""ข้อ 40 — P(A ∩ B) = 1/6, so P(A′ ∪ B) = 1 − 1/3 = 2/3 and P(A′ ∩ B) = 1/6: 2/3 + 1/3 = 1.

``check`` builds events in a space of 12 equally likely points."""
from fractions import Fraction

PARAMS = {'union': 8}
ANSWER = 1
VARIANTS = [{'union': 9}]


def solve(union=8):
    a, b, u = Fraction(1, 2), Fraction(1, 3), Fraction(union, 12)
    return (1 - (u - b)) + 2 * (u - a)


def check(union=8):
    A = set(range(6))
    B = set(range(union - 4, union))
    assert len(A | B) == union
    space = set(range(12))
    return Fraction(len((space - A) | B) + 2 * len((space - A) & B), 12)
