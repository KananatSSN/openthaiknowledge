"""ข้อ 24 — N = (71 − 1)⁵ = 2⁵ · 5⁵ · 7⁵, with 6³ = 216 divisors.

``check`` factors the evaluated number; x is the 71."""
PARAMS = {'x': 71}
ANSWER = 216
VARIANTS = [{'x': 13}]


def solve(x=71):
    count, m, p = 1, x - 1, 2
    while m > 1:
        e = 0
        while m % p == 0:
            m //= p
            e += 5
        count *= e + 1
        p += 1
    return count


def check(x=71):
    N = x ** 5 - 5 * x ** 4 + 10 * x ** 3 - 10 * x ** 2 + 5 * x - 1
    primes = {}
    p = 2
    while p * p <= N:
        while N % p == 0:
            primes[p] = primes.get(p, 0) + 1
            N //= p
        p += 1
    if N > 1:
        primes[N] = primes.get(N, 0) + 1
    count = 1
    for e in primes.values():
        count *= e + 1
    return count
