"""ข้อ 5 — 4022 = 2 · 2011 with 2011 prime, so the only different factors are 1, 2 and 2011: 2014.

``check`` tries all factors; n is the 4022."""
PARAMS = {'n': 4022}
ANSWER = 2014
VARIANTS = [{'n': 60}]


def solve(n=4022):
    divisors = [d for d in range(1, n + 1) if n % d == 0]
    return min(a + b + n // (a * b) for a in divisors for b in divisors if a < b < n // (a * b) and n % (a * b) == 0)


def check(n=4022):
    best = n + 10
    a = 1
    while a * a * a < n:
        if n % a == 0:
            b = a + 1
            while b * b < n // a:
                if n // a % b == 0:
                    best = min(best, a + b + n // a // b)
                b += 1
        a += 1
    return best

