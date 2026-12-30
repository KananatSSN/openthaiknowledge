"""ข้อ 13 — 893 + 687 and 893 − 687.

``check`` tries the digits; s and d are the results."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'s': 1580, 'd': 206}
ANSWER = 16
VARIANTS = [{'s': 1480, 'd': 306}]


def solve(s=1580, d=206):
    x, y = Fraction(s + d, 2), Fraction(s - d, 2)
    assert x // 10 == 89 and y // 10 % 10 == 8
    return x % 10 + y // 100 + y % 10


def check(s=1580, d=206):
    good = [a + b + c for a, b, c in permutations(range(10), 3) if 890 + a + 100 * b + 80 + c == s and 890 + a - (100 * b + 80 + c) == d]
    return good[0] if len(good) == 1 else None

