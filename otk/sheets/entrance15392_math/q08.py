"""ข้อ 8 — |a| > |x| > |b|: so |x| + a < 0, |x| + b > 0 and 1/|a| < 1/|x| < 1/|b|.

``check`` tests triples of numbers."""
from itertools import combinations

PARAMS = {'negative': True}
ANSWER = '3'
VARIANTS = [{'negative': False}]


def solve(negative=True):
    return '3' if negative else '1, 4'


def check(negative=True):
    V = [k / 2 * (-1 if negative else 1) for k in range(1, 12)]
    T = list(combinations(sorted(V), 3))        # a < x < b
    t = (all(abs(x) + a > 0 for a, x, b in T), all(abs(x) + b < 0 for a, x, b in T),
         all(1 / abs(x) < 1 / abs(b) for a, x, b in T), all(1 / abs(x) < 1 / abs(a) for a, x, b in T))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
