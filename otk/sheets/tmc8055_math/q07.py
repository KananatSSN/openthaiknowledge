"""ข้อ 7 — Divisors are integers here, so 120 has 16 positive and 16 negative divisors; the positive ones add up to 360. Only statement 2 is right.

``check`` lists the divisors; n is the 120 and the claims stay 16 and 360."""
PARAMS = {'n': 120}
ANSWER = (False, True)
VARIANTS = [{'n': 128}]


def solve(n=120):
    count, total, m, p = 1, 1, n, 2
    while m > 1:
        e = 0
        while m % p == 0:
            m, e = m // p, e + 1
        count, total, p = count * (e + 1), total * (p ** (e + 1) - 1) // (p - 1), p + 1
    return (2 * count == 16, total == 360)


def check(n=120):
    divisors = [d for d in range(-n, n + 1) if d and n % d == 0]
    return (len(divisors) == 16, sum(d for d in divisors if d > 0) == 360)

