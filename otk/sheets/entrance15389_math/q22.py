"""ข้อ 22 — the sum is logₓ 10!, below 0 for 0 < x < 1 and at most 1 from 10! on.

``check`` adds the nine terms for sample numbers."""
from math import factorial, log

PARAMS = {'rhs': 1}
ANSWER = '3'
VARIANTS = [{'rhs': 0}]


def solve(rhs=1):
    return '3' if rhs else '1'


def check(rhs=1):
    n = factorial(10)
    xs = [0.1, 0.5, 0.9, 1.1, 2, 10, 1000, n - 1, n, n + 1, 10 * n]
    ok = {x for x in xs if sum(log(k) / log(x) for k in range(2, 11)) <= rhs + 1e-12}
    said = (lambda x: x < 1, lambda x: x >= n, lambda x: x < 1 or x >= n, lambda x: x != 1)
    return ', '.join(str(i) for i, s in enumerate(said, 1) if {x for x in xs if s(x)} == ok)
