"""ข้อ 5 — each week is 5 × 2 + 2 × 5 = 20 letters, so 4 weeks give 80.

The answer is the letters. ``check`` counts day by day."""

PARAMS = {'weeks': 4, 'weekday': 2, 'weekend': 5}
ANSWER = 80
VARIANTS = [{'weeks': 6}, {'weekend': 3}, {'weekday': 1, 'weekend': 4}]


def solve(weeks=4, weekday=2, weekend=5):
    return weeks * (5 * weekday + 2 * weekend)


def check(weeks=4, weekday=2, weekend=5):
    return sum(weekday if d % 7 < 5 else weekend for d in range(7 * weeks))
