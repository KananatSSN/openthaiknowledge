"""ข้อ 8 — 11 and 13 must go, and the product of the other 13 numbers has odd powers of 2 and 5: removing 10 leaves 12.

``check`` runs through all subsets with the parities of the prime exponents; N is the 15."""
PARAMS = {'N': 15}
ANSWER = 12
VARIANTS = [{'N': 13}]


def solve(N=15):
    # largest number of elements: remove a smallest set whose product has the parity of N!
    from itertools import combinations
    from math import factorial, isqrt, prod
    for out in range(N):
        for s in combinations(range(1, N + 1), out):
            v = factorial(N) // prod(s)
            if isqrt(v) ** 2 == v:
                return N - out
    return 0


def check(N=15):
    primes = (2, 3, 5, 7, 11, 13)
    best = {0: 0}
    for n in range(1, N + 1):
        code, v = 0, n
        for i, p in enumerate(primes):
            while v % p == 0:
                v //= p
                code ^= 1 << i
        new = dict(best)
        for k, size in best.items():
            new[k ^ code] = max(new.get(k ^ code, 0), size + 1)
        best = new
    return best[0]
