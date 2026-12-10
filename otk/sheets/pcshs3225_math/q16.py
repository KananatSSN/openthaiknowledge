"""ข้อ 2.1 — 5! = 120 = 2³·3·5 has (3 + 1)(1 + 1)(1 + 1) = 16 divisors.

The answer is the number of divisors. ``check`` tries every number."""

PARAMS = {'n': 5}
ANSWER = 16
VARIANTS = [{'n': 6}, {'n': 4}, {'n': 7}]


def solve(n=5):
    import math
    m = math.factorial(n)
    count, p = 1, 2
    while m > 1:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        count *= e + 1
        p += 1
    return count


def check(n=5):
    import math
    m = math.factorial(n)
    return sum(1 for d in range(1, m + 1) if m % d == 0)
