"""ข้อ 21 — 50 minutes a day for two weeks (14 days) is 700 minutes.

The answer is minutes a day × 7 × weeks. ``check`` adds day by day."""

PARAMS = {'mins': 50, 'weeks': 2}
ANSWER = 700
VARIANTS = [{'weeks': 3}, {'mins': 45}, {'mins': 35, 'weeks': 4}]


def solve(mins=50, weeks=2):
    return mins * 7 * weeks


def check(mins=50, weeks=2):
    t = 0
    for _ in range(7 * weeks):
        t += mins
    return t
