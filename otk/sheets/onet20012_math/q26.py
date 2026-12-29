"""ข้อ 26 — The fine is 1,470,000 = 5,000(n² + 7n), so n² + 7n = 294 and n = 14.

``check`` adds the fines day by day."""
import math

PARAMS = {'profit': 5000000, 'left': 3530000, 'first': 40000, 'step': 10000}
ANSWER = 14
VARIANTS = [{'left': 4700000}, {'left': 4500000, 'step': 20000, 'first': 60000}, {'profit': 2000000, 'left': 1850000}]


def solve(profit=5000000, left=3530000, first=40000, step=10000):
    # (step/2)n² + (first − step/2)n = profit − left
    a, b = step / 2, first - step / 2
    return round((-b + math.sqrt(b * b + 4 * a * (profit - left))) / (2 * a), 9)


def check(profit=5000000, left=3530000, first=40000, step=10000):
    days, fine = 0, first
    while profit > left:
        days, profit, fine = days + 1, profit - fine, fine + step
    assert profit == left
    return days
