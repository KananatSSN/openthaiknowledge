"""ข้อ 48 — Only HTHT and THTH of the 16.

``check`` lists the tosses."""
from itertools import product

PARAMS = {'n': 4}
ANSWER = 1 / 8
VARIANTS = [{'n': 2}]


def solve(n=4):
    return 2 / 2 ** n


def check(n=4):
    v = [all(a != b for a, b in zip(t, t[1:])) for t in product('HT', repeat=n)]
    return sum(v) / len(v)
