"""ข้อ 8 — 2564 = 2² · 641, so there are 3 · 2 = 6 divisors. The printed key says 12.

``check`` counts the divisors directly; n is the 2564."""
PARAMS = {'n': 2564}
ANSWER = 6
VARIANTS = [{'n': 2565}]


def solve(n=2564):
    t, p = 1, 2
    while n > 1:
        e = 0
        while n % p == 0:
            n, e = n // p, e + 1
        t, p = t * (e + 1), p + 1
    return t


def check(n=2564):
    return sum(n % d == 0 for d in range(1, n + 1))

