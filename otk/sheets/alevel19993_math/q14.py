"""ข้อ 14 — 20,000 baht grow at 0.5% a month and the other 30,000 at 0.1%: 20,000(1.005)⁶ + 30,000(1.001)⁶.

The two parts are compounded apart, as in the options. ``check`` adds the interest month by month."""
from fractions import Fraction

PARAMS = {'money': 50000, 'months': 6}
ANSWER = 20000 * 1.005 ** 6 + 30000 * 1.001 ** 6
VARIANTS = [{'money': 80000}, {'months': 12}, {'money': 15000}]


def solve(money=50000, months=6):
    low = min(money, 20000)
    return low * 1.005 ** months + (money - low) * 1.001 ** months


def check(money=50000, months=6):
    parts = [[Fraction(min(money, 20000)), Fraction(6, 1200)], [Fraction(max(0, money - 20000)), Fraction(12, 12000)]]
    for _ in range(months):
        for part in parts:
            part[0] += part[0] * part[1]
    return sum(p[0] for p in parts)
