"""ข้อ 3 — 2023 = 7·17² has n = 2 prime factors and 7920 = 2⁴·3²·5·11 has m = 4: 5n − m = 6 (option 1).

The answer is 5n − m. ``solve`` factors by trial division; ``check`` tests each number up to N for being a prime divisor.
"""

PARAMS = {"A": 2023, "B": 7920}
ANSWER = 6
VARIANTS = [{"A": 2024}, {"B": 2310}, {"A": 30, "B": 64}]


def _count(n):
    out, p = 0, 2
    while p * p <= n:
        if n % p == 0:
            out += 1
            while n % p == 0:
                n //= p
        p += 1
    return out + (n > 1)


def solve(A=2023, B=7920):
    return 5 * _count(A) - _count(B)


def check(A=2023, B=7920):
    def cnt(n):
        return sum(1 for d in range(2, n + 1) if n % d == 0 and all(d % k for k in range(2, int(d ** 0.5) + 1)))
    return 5 * cnt(A) - cnt(B)
