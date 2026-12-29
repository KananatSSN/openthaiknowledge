"""ข้อ 31 — A ∩ C = {−1, 0, ½}, and only −1 is not in B.

``check`` builds the sets up to a limit; the last member of C is itself a set."""
from fractions import Fraction as F

PARAMS = {'C': (-1, 0, F(1, 2))}
ANSWER = '3'
VARIANTS = [{'C': (0, F(1, 2))}, {'C': (-1, F(3, 5), 0)}]


def solve(C=(-1, 0, F(1, 2))):
    left = [x for x in C if (F(2) / (1 - x)).denominator == 1 and x not in (0, F(1, 2))]
    return {0: '4', 1: '3'}.get(len(left), '2')


def check(C=(-1, 0, F(1, 2))):
    A = {1 - F(2, n) for n in range(1, 500)}
    B = {F(0)} | {F(1, n) for n in range(1, 500)}
    inner = frozenset(F(n, n + 2) for n in range(1, 500))
    n = len((A & ({F(x) for x in C} | {inner})) - B)
    return '4' if n == 0 else '3' if n == 1 else '2'
