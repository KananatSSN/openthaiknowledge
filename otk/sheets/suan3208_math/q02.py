"""ข้อ 2 — ค.ร.น.(42, 45, 60) = 1260 and ห.ร.ม.(522, 2030) = 58: 1260 − 58 = 1202.

The answer is A − B. ``check`` steps through multiples and divisors."""

PARAMS = {'lc': (42, 45, 60), 'gc': (522, 2030)}
ANSWER = 1202
VARIANTS = [{'lc': (42, 45)}, {'gc': (522, 2040)}, {'lc': (12, 18), 'gc': (48, 36)}]


def solve(lc=(42, 45, 60), gc=(522, 2030)):
    import math
    return math.lcm(*lc) - math.gcd(*gc)


def check(lc=(42, 45, 60), gc=(522, 2030)):
    a = next(m for m in range(max(lc), 10 ** 6) if all(m % x == 0 for x in lc))
    b = next(d for d in range(min(gc), 0, -1) if all(x % d == 0 for x in gc))
    return a - b
