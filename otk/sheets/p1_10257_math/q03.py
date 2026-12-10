"""ข้อ 3 — 5 weekdays × 10 words + 2 weekend days × 20 words = 90 words.

The answer is 5 × weekday + 2 × weekend. ``check`` walks through the seven days."""

PARAMS = {'weekday': 10, 'weekend': 20}
ANSWER = 90
VARIANTS = [{'weekday': 12}, {'weekend': 15}, {'weekday': 3, 'weekend': 8}]


def solve(weekday=10, weekend=20):
    return 5 * weekday + 2 * weekend


def check(weekday=10, weekend=20):
    t = 0
    for day in range(7):
        t += weekday if day < 5 else weekend
    return t
