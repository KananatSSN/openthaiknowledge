"""ข้อ 27 — 60, 72, 84, 90 and 96.

``check`` counts the divisors of each number; h is the bound 100."""
PARAMS = {'h': 100}
ANSWER = 5
VARIANTS = [{'h': 150}]


def solve(h=100):
    own = [0] * (h + 1)
    for d in range(1, h + 1):
        for k in range(d, h + 1, d):
            own[k] += 1
    return own.count(12)


def check(h=100):
    def divisors(n):
        total, p = 1, 2
        while n > 1:
            k = 1
            while n % p == 0:
                n //= p
                k += 1
            total *= k
            p += 1
        return total
    return sum(divisors(n) == 12 for n in range(1, h + 1))

