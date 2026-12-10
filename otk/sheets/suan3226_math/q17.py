"""ข้อ 17 — 4 weeks 4 days is 32 days; 32 × 35 = 1,120 minutes = 18 h 40 min.

The answer is (hours, minutes). ``check`` adds day by day."""

PARAMS = {'weeks': 4, 'days': 4, 'mins': 35}
ANSWER = (18, 40)
VARIANTS = [{'days': 6}, {'mins': 40}, {'weeks': 2, 'days': 0}]


def solve(weeks=4, days=4, mins=35):
    t = (7 * weeks + days) * mins
    return (t // 60, t % 60)


def check(weeks=4, days=4, mins=35):
    h, m = 0, 0
    for _ in range(7 * weeks + days):
        m += mins
        while m >= 60:
            m -= 60
            h += 1
    return (h, m)
