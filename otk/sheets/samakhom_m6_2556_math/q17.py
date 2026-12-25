"""ข้อ 17 — different primes share no factor with their sum; p = q needs 2p | p², so p = 2 and p + q = 4.

``k`` = 1 is a factor on pq, odd: then p + q may also divide k. ``check`` tries the primes below 200."""
PARAMS = {'k': 1}
ANSWER = 4
VARIANTS = [{'k': 5}, {'k': 9}, {'k': 21}]


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def solve(k):
    # p ≠ q: p + q is odd here, so one of them is 2
    return max([4] + [s for s in range(5, k + 1) if k % s == 0 and prime(s - 2)])


def check(k):
    P = [n for n in range(200) if prime(n)]
    return max(p + q for p in P for q in P if k * p * q % (p + q) == 0)
