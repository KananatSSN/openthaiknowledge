"""ข้อ 8 — (1, 1) generates Z₃ × Z₄ (order 12), so the generators are k(1, 1) with gcd(k, 12) = 1: (1, 1), (2, 1), (1, 3), (2, 3);
the others are (2, 1), (1, 3), (2, 3).

The answer is the sorted tuple of the other generators. ``check`` tests every element's orbit by brute force.
"""

from math import gcd

PARAMS = {"m": 3, "n": 4}
ANSWER = ((1, 3), (2, 1), (2, 3))
VARIANTS = [{"m": 2, "n": 3}, {"m": 3, "n": 5}, {"m": 4, "n": 5}]


def solve(m=3, n=4):
    N = m * n
    return tuple(sorted({(k % m, k % n) for k in range(2, N) if gcd(k, N) == 1}))


def check(m=3, n=4):
    out = []
    for x in range(m):
        for y in range(n):
            S, a, b = set(), 0, 0
            while (a, b) not in S:
                S.add((a, b))
                a, b = (a + x) % m, (b + y) % n
            if len(S) == m * n and (x, y) != (1, 1):
                out.append((x, y))
    return tuple(sorted(out))
