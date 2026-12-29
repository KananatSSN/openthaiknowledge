"""ข้อ 7 — A′ ∪ B′ is everything outside A ∩ B.

``check`` adds the three regions."""
from fractions import Fraction as F

PARAMS = {'a': F(5, 10), 'b': F(3, 10), 'both': F(1, 10)}
ANSWER = 0.9
VARIANTS = [{'both': F(2, 10)}, {'both': F(1, 4)}]


def solve(a=F(5, 10), b=F(3, 10), both=F(1, 10)):
    return 1 - both


def check(a=F(5, 10), b=F(3, 10), both=F(1, 10)):
    return (a - both) + (b - both) + (1 - a - b + both)
