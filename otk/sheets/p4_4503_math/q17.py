"""ข้อ 17 — 730 days × 100 baht = 73,000, less 68,000 leaves 5,000 baht (option 2).

The answer is what is left. ``check`` saves day by day."""

PARAMS = {'per_day': 100, 'days': 730, 'cost': 68000}
ANSWER = 5000
VARIANTS = [{'days': 800}, {'cost': 70000}, {'per_day': 50, 'days': 365, 'cost': 12000}]


def solve(per_day=100, days=730, cost=68000):
    return per_day * days - cost


def check(per_day=100, days=730, cost=68000):
    t = 0
    for _ in range(days):
        t += per_day
    return t - cost
