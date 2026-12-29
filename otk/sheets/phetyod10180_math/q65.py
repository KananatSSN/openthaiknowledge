"""ข้อ 65 — X has 5⁴ − 5 · 4 · 3 · 2 = 505 members and Y all 4⁵ = 1024 maps: 1529.

``check`` lists the maps."""
from itertools import product
from math import perm

PARAMS = {'a': 4, 'b': 5}
ANSWER = 1529
VARIANTS = [{'a': 3, 'b': 4}]


def solve(a=4, b=5):
    return b ** a - perm(b, a) + a ** b - perm(a, b)


def check(a=4, b=5):
    return sum(len(set(f)) < m for m, n in ((a, b), (b, a)) for f in product(range(n), repeat=m))
