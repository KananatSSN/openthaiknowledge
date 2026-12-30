"""ข้อ 21 — (1 − x)(1 − y)(1 − z) = −2; with positive numbers they are 2, 2 and 3.

``check`` tries positive numbers; s is the sum 9."""
from itertools import product

PARAMS = {'s': 9}
ANSWER = 7
VARIANTS = [{'s': 12}]


def solve(s=9):
    n = (s - 3) // 3                             # the product of x − 1, y − 1 and z − 1 is n
    assert all(n % d for d in range(2, n))       # a prime, so the factors are 1, 1 and n
    return 1 + 1 + n + 3


def check(s=9):
    op = lambda a, b: 1 - (1 - a) * (1 - b)
    out = {x + y + z for x, y, z in product(range(1, 12), repeat=3) if op(op(x, y), z) + op(op(y, z), x) + op(op(z, x), y) == s}
    return out.pop() if len(out) == 1 else None

