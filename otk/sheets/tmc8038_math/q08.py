"""ข้อ 8 — One of the two primes must be 2: 5, 7, 13, 19, 31 and 43 are 2 more than a prime.

``check`` adds all pairs of primes; limit is the 50."""
PARAMS = {'limit': 50}
ANSWER = 6
VARIANTS = [{'limit': 100}]


def prime(n):
    return n > 1 and all(n % d for d in range(2, n))


def solve(limit=50):
    return sum(prime(n) and prime(n - 2) for n in range(2, limit + 1))


def check(limit=50):
    primes = [p for p in range(2, limit + 1) if prime(p)]
    return len({p + q for p in primes for q in primes} & set(primes))

