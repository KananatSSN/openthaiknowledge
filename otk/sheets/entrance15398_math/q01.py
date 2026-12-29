"""ข้อ 1 — {2, 4} is a subset of A other than A, so 3 holds. A ⊂ B is not A ∈ C, the interval in 2 is [5, 7), and 4 has only 4, 5, 6.

``check`` tests examples and a grid."""
from fractions import Fraction as F
from itertools import combinations

PARAMS = {'end': 6}                             # statement 2 says [5, end)
ANSWER = '3'
VARIANTS = [{'end': 7}]


def solve(end=6):
    return '2, 3' if end == 7 else '3'


def check(end=6):
    e, s = frozenset(), frozenset({1})
    one = not (e <= s and s in {s} and e not in {s})
    G = [F(k, 60) for k in range(-60, 600)]

    def b(n, x):
        return -F(1, n + 2) <= x < n + 3
    two = [x for x in G if (b(3, x) or b(4, x)) and not b(2, x)] == [x for x in G if 5 <= x < end]
    A = (2, 4, 8)
    P = {frozenset(c) for k in range(4) for c in combinations(A, k)}
    three = {frozenset({2, 4})} <= P - {frozenset(A)}
    four = [x for x in G if x.denominator == 1 and 4 <= x < 7] == [x for x in G if 4 <= x < 7]
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v)
