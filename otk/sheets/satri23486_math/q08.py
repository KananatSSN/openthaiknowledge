"""ข้อ 8 — a = ห.ร.ม.(96, 264, 72) = 24 and b = ค.ร.น.(84, 98) = 588: 25a − b = 12.

The answer is 25a − b. ``check`` tries every candidate."""

PARAMS = {'g': (96, 264, 72), 'lc': (84, 98), 'k': 25}
ANSWER = 12
VARIANTS = [{'k': 30}, {'lc': (84, 90)}, {'g': (96, 264, 80)}]


def solve(g=(96, 264, 72), lc=(84, 98), k=25):
    import math
    return k * math.gcd(*g) - math.lcm(*lc)


def check(g=(96, 264, 72), lc=(84, 98), k=25):
    a = max(d for d in range(1, min(g) + 1) if all(x % d == 0 for x in g))
    b = next(m for m in range(max(lc), 10 ** 6) if all(m % x == 0 for x in lc))
    return k * a - b
