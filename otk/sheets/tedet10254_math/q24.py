"""ข้อ 24 — Rabbit, monkey, bear.

``check`` follows both men minute by minute; t lists the times of A and B."""
from itertools import permutations

PARAMS = {'t': ((9, 7), (4, 8), (6, 5))}
ANSWER = 25
VARIANTS = [{'t': ((9, 7), (4, 8), (6, 9))}]


def solve(t=((9, 7), (4, 8), (6, 5))):
    best = 999
    for order in permutations(t):
        a = b = 0
        for x, y in order:
            a += x
            b = max(a, b) + y
        best = min(best, b)
    return best


def check(t=((9, 7), (4, 8), (6, 5))):
    # the longest chain: A until some doll, B from that doll on
    return min(max(sum(x for x, _ in w[:k + 1]) + sum(y for _, y in w[k:]) for k in range(3)) for w in permutations(t))

