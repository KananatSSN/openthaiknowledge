"""ข้อ 21 — A = 40.

``check`` lists the divisors; m is the 20."""
from math import prod

PARAMS = {'m': 20}
ANSWER = 90
VARIANTS = [{'m': 18}]


def solve(m=20):
    def factor(n):
        out, p = {}, 2
        while n > 1:
            while n % p == 0:
                out[p] = out.get(p, 0) + 1
                n //= p
            p += 1
        return out
    A = m
    while prod(e + 1 for e in factor(A).values()) != 8:
        A += m
    return prod((p ** (e + 1) - 1) // (p - 1) for p, e in factor(A).items())


def check(m=20):
    for n in range(m, 10000, m):
        d = [k for k in range(1, n + 1) if n % k == 0]
        if len(d) == 8:
            return sum(d)
    return None

