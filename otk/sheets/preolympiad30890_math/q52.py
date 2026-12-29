"""ข้อ 52 — (a − 1)(b − 1) = 1 needs a = b = 0 or 2; two different members cannot do it, so 0.

"พร้อมกัน" is read as drawing two different members of {0, …, n}. ``check`` lists the pairs."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'n': 9}
ANSWER = 0
VARIANTS = [{'n': 5}, {'n': 12}, {'n': 20}]


def solve(n=9):
    factors = [(u, 1 // u) for u in (-1, 1)]     # (a − 1)(b − 1) = 1
    good = [(u + 1, v + 1) for u, v in factors if u != v]
    return Fraction(len(good), n * (n + 1) // 2)


def check(n=9):
    pairs = list(combinations(range(n + 1), 2))
    return Fraction(sum(a * b == a + b for a, b in pairs), len(pairs))
