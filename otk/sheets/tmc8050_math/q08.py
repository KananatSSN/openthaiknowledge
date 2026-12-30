"""ข้อ 8 — 8!/(2! 2! 4!) = 420.

``check`` lists the answer rows; the plan is how often each letter is used."""
from itertools import product
from math import factorial

PARAMS = {'plan': (2, 2, 4)}
ANSWER = 420
VARIANTS = [{'plan': (3, 3, 2)}]


def solve(plan=(2, 2, 4)):
    out = factorial(sum(plan))
    for k in plan:
        out //= factorial(k)
    return out


def check(plan=(2, 2, 4)):
    return sum(tuple(t.count(k) for k in range(3)) == plan for t in product(range(3), repeat=sum(plan)))
