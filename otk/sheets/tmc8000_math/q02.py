"""ข้อ 2 — x⁵ − 1 = 1 gives x⁵ = 2, and 16 + 4 + 2 + 1 = 23 is a prime number.

``check`` finds x by bisection; c is the last 1."""
PARAMS = {'c': 1}
ANSWER = 'E'
VARIANTS = [{'c': 2}]


def solve(c=1):
    v = 2 ** 4 + 2 ** 2 + 2 + c
    good = (False, False, v % 2 == 0, v % 3 == 0, all(v % d for d in range(2, v)))
    return ', '.join(k for k, ok in zip('ABCDE', good) if ok)


def check(c=1):
    lo, hi = 1.0001, 2.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x ** 4 + x ** 3 + x * x + x + 1 < 1 / (x - 1) else (lo, x)
    v = lo ** 20 + lo ** 10 + lo ** 5 + c
    n = round(v)
    assert abs(v - n) < 1e-9
    divisors = sum(n % d == 0 for d in range(1, n + 1))
    return ', '.join(k for k, ok in zip('CDE', (n % 2 == 0, n % 3 == 0, divisors == 2)) if ok)
