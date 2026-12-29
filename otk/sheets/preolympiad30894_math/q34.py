"""ข้อ 34 — 2 + 3 = 5 shows ง; primes never end, 2 = 4·0 + 2 is prime, and 1 has no prime factor.

``N`` is the bound for the search. ``check`` counts primes on growing ranges."""

PARAMS = {'N': 30}
ANSWER = 'ง'
VARIANTS = [{'N': 12}, {'N': 50}, {'N': 100}]


def solve(N=30):
    primes = [p for p in range(2, N) if all(p % d for d in range(2, p))]
    number = 1
    for p in primes:
        number *= p
    finite = any((number + 1) % p == 0 for p in primes)          # Euclid
    none_4k2 = not any(p % 4 == 2 for p in primes)
    every_has = any(1 % p == 0 for p in primes)
    two = any(p + 2 in primes for p in primes)
    return ', '.join(k for k, t in zip('กขคง', (finite, none_4k2, every_has, two)) if t)


def check(N=30):
    def prime(n):
        return sum(n % d == 0 for d in range(1, n + 1)) == 2

    P = [n for n in range(1, 2 * N) if prime(n)]
    truth = (not any(prime(n) for n in range(2 * N, 4 * N)), all((p - 2) % 4 for p in P),
             all(any(n % p == 0 for p in P) for n in range(1, N)), any(prime(p + q) for p in P for q in P))
    return ', '.join(k for k, t in zip('กขคง', truth) if t)
