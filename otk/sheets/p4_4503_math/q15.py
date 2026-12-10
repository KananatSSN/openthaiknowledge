"""ข้อ 15 — 4 × 45,000 − 125,000 = 55,000 baht (option 3).

The answer is what is left. ``check`` adds month by month."""

PARAMS = {'pm': 45000, 'months': 4, 'cost': 125000}
ANSWER = 55000
VARIANTS = [{'months': 5}, {'cost': 150000}, {'pm': 30000, 'months': 6, 'cost': 95000}]


def solve(pm=45000, months=4, cost=125000):
    return pm * months - cost


def check(pm=45000, months=4, cost=125000):
    t = 0
    for _ in range(months):
        t += pm
    return t - cost
