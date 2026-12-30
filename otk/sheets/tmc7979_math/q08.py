"""ข้อ 8 — 5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97: eleven primes.

``check`` uses that such a prime is a sum of two squares; limit is the 100."""
PARAMS = {'limit': 100}
ANSWER = 11
VARIANTS = [{'limit': 200}]


def solve(limit=100):
    return sum(all(n % d for d in range(2, int(n ** 0.5) + 1)) for n in range(5, limit, 4))


def check(limit=100):
    sieve = [True] * limit
    for p in range(2, limit):
        if sieve[p]:
            for m in range(p * p, limit, p):
                sieve[m] = False
    sums = {a * a + b * b for a in range(1, 15) for b in range(a + 1, 15)}
    return sum(sieve[n] and n in sums for n in range(3, limit))

