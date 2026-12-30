"""ข้อ 20 — Q(100) = 10 · (product of the other 23 primes below 100), and that product ends in 7: the remainder is 70.

``check`` multiplies the primes out; n is the 100 in Q(100)."""
PARAMS = {'n': 100}
ANSWER = 70
VARIANTS = [{'n': 90}]


def solve(n=100):
    end = 1
    for p in range(3, n):
        if p != 5 and all(p % d for d in range(2, p)):
            end = end * p % 10
    return 10 * end


def check(n=100):
    out, sieve = 1, [True] * n
    for p in range(2, n):
        if sieve[p]:
            out *= p
            for m in range(p, n, p):
                sieve[m] = False
    return int(str(out)[-2:])

