"""ข้อ 30 — The powers of 2, 3 and 5 give 1 · 1 · 1 for 5² and 3, and the powers of 2 the rest: 19 triples.

``check`` tries all divisors of 600; u is the 24 days of A and B."""
from math import lcm

PARAMS = {'u': 24}
ANSWER = 19
VARIANTS = [{'u': 12}]


def solve(u=24):
    ways = 1
    for p in (2, 3, 5):
        e = []
        for m in (u, 200, 600):
            k = 0
            while m % p == 0:
                m //= p
                k += 1
            e.append(k)
        r = range(max(e) + 1)
        ways *= sum(max(a, b) == e[0] and max(b, c) == e[1] and max(a, b, c) == e[2] for a in r for b in r for c in r)
    return ways


def check(u=24):
    d = [k for k in range(1, 601) if 600 % k == 0]
    return sum(lcm(a, b) == u and lcm(b, c) == 200 and lcm(a, b, c) == 600 for a in d for b in d for c in d)
