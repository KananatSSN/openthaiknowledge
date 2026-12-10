"""ข้อ 2.6 — the largest equal bag is ห.ร.ม.(48, 72, 60) = 12: 4 + 6 + 5 = 15 bags.

The answer is the fewest bags. ``check`` tries bag sizes."""

PARAMS = {'n': (48, 72, 60)}
ANSWER = 15
VARIANTS = [{'n': (48, 72, 64)}, {'n': (30, 45, 60)}, {'n': (12, 18)}]


def solve(n=(48, 72, 60)):
    import math
    g = math.gcd(*n)
    return sum(x // g for x in n)


def check(n=(48, 72, 60)):
    g = max(d for d in range(1, min(n) + 1) if all(x % d == 0 for x in n))
    return sum(x // g for x in n)
