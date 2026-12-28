"""ข้อ 14 — (a + b)³ − a³ − b³ = 3ab(a + b) = 3·52·3·55 = 2²·3²·5·11·13, with 72 divisors.

``check`` counts divisors of the printed number."""
import math

PARAMS = {'a': 52, 'b': 3}
ANSWER = 72
VARIANTS = [{'a': 10}, {'a': 20, 'b': 5}, {'a': 7, 'b': 6}]


def solve(a=52, b=3):
    n, count, p = 3 * a * b * (a + b), 1, 2
    while n > 1:
        k = 0
        while n % p == 0:
            n, k = n // p, k + 1
        count, p = count * (k + 1), p + 1
    return count


def check(a=52, b=3):
    n = (a + b) ** 3 - a ** 3 - b ** 3
    r = math.isqrt(n)
    return 2 * sum(n % d == 0 for d in range(1, r + 1)) - (r * r == n)
