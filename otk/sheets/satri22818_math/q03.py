"""ข้อ 3 — A = ห.ร.ม.(12, 18) = 6 and B = ค.ร.น.(72, 108) = 216; B ÷ A = 36 has 9 factors.

The answer is the number of factors. ``check`` counts divisors directly."""

PARAMS = {'a': (12, 18), 'b': (72, 108)}
ANSWER = 9
VARIANTS = [{'a': (12, 24)}, {'b': (72, 120)}, {'a': (8, 20), 'b': (40, 60)}]


def solve(a=(12, 18), b=(72, 108)):
    import math
    q = math.lcm(*b) // math.gcd(*a)
    n, p, cnt = q, 2, 1
    while n > 1:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        cnt *= e + 1
        p += 1
    return cnt


def check(a=(12, 18), b=(72, 108)):
    A = max(d for d in range(1, min(a) + 1) if all(x % d == 0 for x in a))
    B = next(m for m in range(max(b), 10 ** 6) if all(m % x == 0 for x in b))
    q = B // A
    return sum(1 for d in range(1, q + 1) if q % d == 0)
