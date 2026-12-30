"""ข้อ 29 — Lift A needs 60 s for a round and lift B 20 s for each floor above the first.

``check`` runs both lifts; m is the 10 minutes."""
from math import lcm

PARAMS = {'m': 10}
ANSWER = 11
VARIANTS = [{'m': 8}]


def solve(m=10):
    return next(n for n in range(2, 25) if lcm(60, 20 * (n - 1)) == 60 * m)


def check(m=10):
    def rounds(n):                               # starts of lift B from the first floor
        t, out = 0, set()
        while t < 60 * m:
            for _ in range(2 * (n - 1)):
                t += 5 + 5
            out.add(t)
        return out
    a = set(range(60, 60 * m + 1, 60))
    return next(n for n in range(2, 25) if min(a & rounds(n), default=0) == 60 * m)

