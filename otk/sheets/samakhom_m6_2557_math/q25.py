"""ข้อ 25 — with L = log N: x < L < 2x/(x − 1), which works only for x = 2: 100 < N < 10,000. There are 12 numbers 3ᵃ7ᵇ there.

``primes`` are the 3 and 7. ``check`` tests x up to 30 for each N in whole numbers."""
PARAMS = {'primes': (3, 7)}
ANSWER = 12
VARIANTS = [{'primes': (2, 5)}, {'primes': (3, 5)}, {'primes': (2, 7)}]


def solve(primes):
    p, q = primes
    count, a = 0, p
    while a * q < 10 ** 4:
        n = a * q
        while n < 10 ** 4:
            count += n > 100
            n *= q
        a *= p
    return count


def check(primes):
    p, q = primes
    N = [p ** a * q ** b for a in range(1, 24) for b in range(1, 12)]
    return sum(any(n ** (x - 1) < 10 ** (2 * x) and 10 ** x < n for x in range(2, 31)) for n in N)
