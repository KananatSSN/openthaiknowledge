"""ข้อ 30 — singular means ad = bc. Over {−1, 0, 1}, a product is 0 in 5 of 9 cases, 1 in 2 and −1 in 2, so
5² + 2² + 2² = 33 of the 81 matrices are singular and 48/81 are invertible.

Entries from S. ``check`` lists every matrix."""
import itertools
from collections import Counter
from fractions import Fraction

PARAMS = {'S': (-1, 0, 1)}
ANSWER = Fraction(48, 81)
VARIANTS = [{'S': (0, 1)}, {'S': (-1, 1)}, {'S': (-2, -1, 0, 1, 2)}]


def solve(S=(-1, 0, 1)):
    prod = Counter(a * d for a in S for d in S)
    singular = sum(v * v for v in prod.values())
    n = len(S) ** 4
    return Fraction(n - singular, n)


def check(S=(-1, 0, 1)):
    good = sum(1 for a, b, c, d in itertools.product(S, repeat=4) if a * d - b * c != 0)
    return Fraction(good, len(S) ** 4)
