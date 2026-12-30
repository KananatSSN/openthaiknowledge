"""ข้อ 3 — S holds the divisors 2^a · 3^b of 12, so the products are 2^a · 3^b with a ≤ 4, b ≤ 2: 15 numbers, the divisors of 144.

The printed key says 11. ``check`` multiplies all pairs; n is the 12."""
PARAMS = {'n': 12}
ANSWER = 15
VARIANTS = [{'n': 30}]


def solve(n=12):
    return sum((n * n) % d == 0 for d in range(1, n * n + 1))


def check(n=12):
    S = [d for d in range(1, n + 1) if n % d == 0]
    return len({x * y for x in S for y in S})
