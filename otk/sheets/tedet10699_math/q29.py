"""ข้อ 29 — The weights 1, 3 and 9 reach every number up to 13.

``check`` tries only sums of 13; m is the 13."""
from itertools import combinations, product

PARAMS = {'m': 13}
ANSWER = 139
VARIANTS = [{'m': 12}]


def solve(m=13):
    ok = []
    for s in combinations(range(1, 10), 3):
        v = {abs(sum(a * b for a, b in zip(s, w))) for w in product((-1, 0, 1), repeat=3)} - {0}
        if v == set(range(1, m + 1)):
            ok.append(100 * s[0] + 10 * s[1] + s[2])
    return ok[0] if ok else None


def check(m=13):
    for a in range(1, 10):
        for b in range(a + 1, 10):
            c = m - a - b
            if not b < c < 10:
                continue
            reach = {0}
            for w in (a, b, c):
                reach = {x + y for x in reach for y in (-w, 0, w)}
            if all(k in reach for k in range(m + 1)):
                return int(f'{a}{b}{c}')
    return None

