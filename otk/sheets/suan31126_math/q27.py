"""ข้อ 27 — unordered pairs of divisors of 20 with ค.ร.น. 20: 8 of them.

The answer is the count. ``check`` tries every pair of numbers up to 20."""

PARAMS = {'n': 20}
ANSWER = 8
VARIANTS = [{'n': 12}, {'n': 30}, {'n': 36}]


def solve(n=20):
    import math
    d = [x for x in range(1, n + 1) if n % x == 0]
    return sum(1 for i, a in enumerate(d) for b in d[i:] if math.lcm(a, b) == n)


def check(n=20):
    import math
    return len({tuple(sorted((a, b))) for a in range(1, n + 1) for b in range(1, n + 1) if a * b // math.gcd(a, b) == n})
