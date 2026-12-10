"""ข้อ 6 — Z_m × Z_n with gcd(m, n) = 1 is cyclic of order mn, so its subgroups match the divisors: τ(16·81) = τ(2⁴3⁴) = 25.

The answer is the count. ``check`` collects the distinct cyclic subgroups ⟨g⟩ by brute force (every subgroup of a cyclic group is
cyclic).
"""

PARAMS = {"m": 16, "n": 81}
ANSWER = 25
VARIANTS = [{"m": 4, "n": 9}, {"m": 8, "n": 3}, {"m": 5, "n": 7}]


def solve(m=16, n=81):
    N = m * n
    return sum(1 for d in range(1, N + 1) if N % d == 0)


def check(m=16, n=81):
    subs = set()
    for x in range(m):
        for y in range(n):
            S, a, b = set(), 0, 0
            while (a, b) not in S:
                S.add((a, b))
                a, b = (a + x) % m, (b + y) % n
            subs.add(frozenset(S))
    return len(subs)
