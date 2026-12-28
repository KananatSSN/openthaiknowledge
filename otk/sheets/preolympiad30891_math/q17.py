"""ข้อ 17 — 10! = 2⁸·3⁴·5²·7 has 9·5·3·2 = 270 divisors; leaving out 1 gives 269.

``check`` counts divisors directly."""
import math

PARAMS = {'n': 10}
ANSWER = 269
VARIANTS = [{'n': 6}, {'n': 8}, {'n': 7}]


def solve(n=10):
    count = 1
    for p in range(2, n + 1):
        if all(p % d for d in range(2, p)):
            power, k = p, 0
            while power <= n:                    # Legendre's formula
                k, power = k + n // power, power * p
            count *= k + 1
    return count - 1


def check(n=10):
    f = math.factorial(n)
    r = math.isqrt(f)
    return sum(2 for d in range(1, r + 1) if f % d == 0) - (r * r == f) - 1
