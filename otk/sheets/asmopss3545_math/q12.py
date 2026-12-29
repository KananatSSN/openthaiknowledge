"""ข้อ 12 — The pairs of days (1, 2), (3, 4), …, (11, 12) hold 2 + 8 + 32 + … + 2048 = 2730 baht. The key gives the last three digits, 730.

``check`` builds the daily amounts from the sums, for several first days."""
PARAMS = {'n': 12}
ANSWER = 2730
VARIANTS = [{'n': 10}]


def solve(n=12):
    return 2 * (4 ** (n // 2) - 1) // 3


def check(n=12):
    totals = set()
    for first in (0, 1, 5):
        days = [first]
        for k in range(1, n):
            days.append(2 ** k - days[-1])
        if n == 12:
            assert days[0] + days[-1] == 1366   # printed, and true for every first day
        totals.add(sum(days))
    assert len(totals) == 1
    return totals.pop()
