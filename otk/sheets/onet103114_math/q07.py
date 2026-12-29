"""ข้อ 7 — One senior grant goes with two junior ones: 14,000 baht for 3 grants, so at most 7 groups, 21 grants.

``check`` tries every number of senior grants."""

PARAMS = {'money': 100000, 'junior': 4000, 'senior': 6000, 'times': 2}
ANSWER = 21
VARIANTS = [{'money': 150000}, {'times': 3}, {'junior': 3000, 'senior': 8000}]


def solve(money=100000, junior=4000, senior=6000, times=2):
    return money // (times * junior + senior) * (times + 1)


def check(money=100000, junior=4000, senior=6000, times=2):
    return max(n + times * n for n in range(money // senior + 1) if n * senior + times * n * junior <= money)
