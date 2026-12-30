"""ข้อ 27 — 2⁸¹ + 2⁶⁴ = 2⁶⁴(2¹⁷ + 1) = 2⁶⁴ · 3 · 43691: 2 + 3 + 43691 = 43696.

``check`` factors the sum itself; e is the exponent 3⁴."""
PARAMS = {'e': 81}
ANSWER = 43696
VARIANTS = [{'e': 72}]


def solve(e=81):
    n, total, p = 2 ** (e - 64) + 1, 2, 3
    while n > 1:
        if n % p == 0:
            total += p
            while n % p == 0:
                n //= p
        p += 2
    return total


def check(e=81):
    n, primes, p = (1 << e) + (1 << 64), [], 2
    while p * p <= n:
        if n % p == 0:
            primes.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return sum(primes) + (n if n > 1 else 0)
