"""ข้อ 12 — below 100 the numbers with 12 divisors are 60, 72, 84, 90 and 96, so n₂ − n₁ = 96 − 60 = 36.

The answer is max − min of the n < limit with exactly t divisors. ``solve`` counts divisors from the
prime factorisation; ``check`` counts them by trial division."""

PARAMS = {'limit': 100, 't': 12}
ANSWER = 36
VARIANTS = [{'t': 6}, {'limit': 200, 't': 8}, {'limit': 500, 't': 16}]


def _tau(n):
    out, p = 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        out *= e + 1
        p += 1
    return out * (2 if n > 1 else 1)


def solve(limit=100, t=12):
    S = [n for n in range(1, limit) if _tau(n) == t]
    return S[-1] - S[0]


def check(limit=100, t=12):
    S = [n for n in range(1, limit) if sum(1 for d in range(1, n + 1) if n % d == 0) == t]
    return max(S) - min(S)
