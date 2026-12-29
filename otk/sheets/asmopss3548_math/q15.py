"""ข้อ 15 — 1 − (3/4)⁵ = 781/1024, and 1024 − 781 = 3⁵.

``check`` lists the results of the throws."""
from itertools import product
from math import gcd

PARAMS = {'n': 5}
ANSWER = 243
VARIANTS = [{'n': 3}]


def solve(n=5):
    return 3 ** n


def check(n=5):
    rows = list(product(('HH', 'HT', 'TH', 'TT'), repeat=n))
    a = sum('HH' in r for r in rows)
    return (len(rows) - a) // gcd(a, len(rows))
