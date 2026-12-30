"""ข้อ 29 — k = 6 and k = 8.

``check`` tries all orders; m is the 5."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'m': 5}
ANSWER = 14
VARIANTS = [{'m': 6}]


def solve(m=5):
    return sum({a + b for a, b, c, d, e in permutations((1, -2, 3, -4, m)) if a + b == Fraction(c * d, e)})


def check(m=5):
    v = (1, -2, 3, -4, m)
    found = set()
    for i in range(5):
        for j in range(i):
            k = v[i] + v[j]
            rest = [v[t] for t in range(5) if t not in (i, j)]
            whole = rest[0] * rest[1] * rest[2]
            if any(k * e * e == whole for e in rest):
                found.add(k)
    return sum(found)

