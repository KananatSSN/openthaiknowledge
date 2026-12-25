"""ข้อ 22 — with r red squares the others use both colours in 2⁸⁻ʳ − 2 ways: Σ C(8, r)(2⁸⁻ʳ − 2) over odd r is 3024.

``n`` is the 8. ``check`` lists the colourings."""
from itertools import product
from math import comb

PARAMS = {'n': 8}
ANSWER = 3024
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 6}]


def solve(n):
    return sum(comb(n, r) * (2 ** (n - r) - 2) for r in range(1, n, 2))


def check(n):
    return sum(c.count('R') % 2 == 1 and 'Y' in c and 'B' in c for c in product('RYB', repeat=n))
