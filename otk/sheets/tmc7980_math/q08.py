"""ข้อ 8 — 2, 3, …, 11 contains 2, 3, 5, 7 and 11; from 3 on at most five of the ten numbers are odd and one of them is a multiple of 3.

``check`` counts primes in all windows up to 20000; n is the ten."""
PARAMS = {'n': 10}
ANSWER = 5
VARIANTS = [{'n': 20}]


def solve(n=10):
    def prime(v):
        return v > 1 and all(v % d for d in range(2, int(v ** 0.5) + 1))
    return max(sum(prime(v) for v in range(s, s + n)) for s in range(1, 31))


def check(n=10):
    top = 20000
    sieve = [False, False] + [True] * top
    for p in range(2, 150):
        if sieve[p]:
            for q in range(p * p, top + 2, p):
                sieve[q] = False
    now = best = sum(sieve[1:n + 1])
    for s in range(2, top - n):
        now += sieve[s + n - 1] - sieve[s - 1]
        best = max(best, now)
    return best
