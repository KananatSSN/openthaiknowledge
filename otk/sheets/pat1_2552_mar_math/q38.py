"""ข้อ 38 — (3/7)(2/6) + (2/7)(1/6) = 8/42 = 4/21.

``beds`` are the 3, 2, 2 and ``which`` the houses that count (from 1). ``check`` lists the pairs of beds."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'beds': (3, 2, 2), 'which': (1, 3)}
ANSWER = Fraction(4, 21)
VARIANTS = [{'which': (1,)}, {'which': (1, 2, 3)}, {'beds': (4, 1, 2)}]


def solve(beds, which):
    n = sum(beds)
    return sum(Fraction(beds[k - 1] * (beds[k - 1] - 1), n * (n - 1)) for k in which)


def check(beds, which):
    rooms = [k for k, n in enumerate(beds, 1) for _ in range(n)]
    pairs = list(permutations(rooms, 2))
    return Fraction(sum(a == b and a in which for a, b in pairs), len(pairs))
