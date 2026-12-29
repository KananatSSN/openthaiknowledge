"""ข้อ 43 — 1 − 6·5·4·3·2/6⁵ = 1 − 5/54.

``check`` lists the numbers."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 49 / 54
VARIANTS = [{'n': 4}]


def solve(n=5):
    p = 1
    for k in range(n):
        p *= (6 - k) / 6
    return 1 - p


def check(n=5):
    v = [len(set(t)) < n for t in product(range(6), repeat=n)]
    return sum(v) / len(v)
