"""ข้อ 30 — the index of 2540 is 120, and 5% more is 126.

``check`` counts how much 100 baht of 2538 costs in each year."""
PARAMS = {'pay': 15000, 'real': 12500, 'up': 5}
ANSWER = 26
VARIANTS = [{'up': 10}, {'pay': 14000}]


def solve(pay=15000, real=12500, up=5):
    return 100 * pay / real * (1 + up / 100) - 100


def check(pay=15000, real=12500, up=5):
    i40 = next(i for i in range(100, 200) if real * i == pay * 100)
    return next(k / 100 for k in range(10000) if (100 + k / 100) * 100 == i40 * (100 + up))
