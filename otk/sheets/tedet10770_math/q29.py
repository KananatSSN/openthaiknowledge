"""ข้อ 29 — Five times 3 minutes and once 5 minutes.

``check`` builds the orders step by step; t is the time."""
from math import comb

PARAMS = {'t': 20}
ANSWER = 6
VARIANTS = [{'t': 19}]


def solve(t=20):
    return sum(comb(a + b, b) for a in range(1, t) for b in range(1, t) if 3 * a + 5 * b == t)


def check(t=20):
    rows, count = [()], 0
    while rows:
        rows = [(*x, k) for x in rows for k in (3, 5) if sum(x) + k <= t]
        count += sum(sum(x) == t and len(set(x)) == 2 for x in rows)
    return count

