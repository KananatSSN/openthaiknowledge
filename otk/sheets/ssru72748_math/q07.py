"""ข้อ 7 — Z₆ × Z₇ ≅ Z₄₂ (gcd 1); its subrings are the additive subgroups dZ₄₂: τ(42) = 8.

The answer is the count. ``check`` collects the additive subgroups ⟨g⟩ and keeps those closed under multiplication.
"""

import math

PARAMS = {"m": 6, "n": 7}
ANSWER = 8
VARIANTS = [{"m": 4, "n": 9}, {"m": 2, "n": 15}, {"m": 5, "n": 8}]


def solve(m=6, n=7):
    assert math.gcd(m, n) == 1
    N = m * n
    return sum(1 for d in range(1, N + 1) if N % d == 0)


def check(m=6, n=7):
    subs = set()
    for x in range(m):
        for y in range(n):
            S, u, v = set(), 0, 0
            while (u, v) not in S:
                S.add((u, v))
                u, v = (u + x) % m, (v + y) % n
            subs.add(frozenset(S))
    return sum(1 for S in subs if all(((s[0] * t[0]) % m, (s[1] * t[1]) % n) in S for s in S for t in S))
