"""ข้อ 16 — 28 packets at 5 a bag need 6 bags (5 full and one with 3).

The answer is the fewest bags, rounding up. ``check`` fills bag after bag."""

PARAMS = {'n': 28, 'per': 5}
ANSWER = 6
VARIANTS = [{'n': 30}, {'per': 4}, {'n': 41, 'per': 6}]


def solve(n=28, per=5):
    return -(-n // per)


def check(n=28, per=5):
    bags = 0
    while n > 0:
        n -= per
        bags += 1
    return bags
