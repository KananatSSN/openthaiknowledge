"""ข้อ 7 — The product of the HCF and the LCM is ab; the other three relations fail for most pairs.

The answer lists the relations that hold for every a, b up to ``limit``. ``solve`` compares prime
exponents (min + max); ``check`` computes HCF and LCM by listing."""
import math

PARAMS = {'limit': 12}
ANSWER = 'ก'
VARIANTS = [{'limit': 8}, {'limit': 15}, {'limit': 20}]


def solve(limit=12):
    def power(n, p):
        k = 0
        while n % p == 0:
            n, k = n // p, k + 1
        return k

    primes = [p for p in range(2, limit + 1) if all(p % d for d in range(2, p))]
    product = all(min(power(a, p), power(b, p)) + max(power(a, p), power(b, p)) == power(a * b, p)
                  for a in range(1, limit + 1) for b in range(1, limit + 1) for p in primes)
    a, b = 2, 3                                  # x = 1, y = 6 refutes the other three
    x, y = math.gcd(a, b), math.lcm(a, b)
    rest = (x + y == a + b, x * b == y * a, x - y == a - b)
    return ', '.join(k for k, t in zip('กขคง', (product, *rest)) if t)


def check(limit=12):
    keep = [True] * 4
    for a in range(1, limit + 1):
        for b in range(1, limit + 1):
            x = max(d for d in range(1, a + 1) if a % d == b % d == 0)
            y = next(m for m in range(a, a * b + 1, a) if m % b == 0)
            facts = (x * y == a * b, x + y == a + b, x * b == y * a, x - y == a - b)
            keep = [k and f for k, f in zip(keep, facts)]
    return ', '.join(k for k, t in zip('กขคง', keep) if t)
