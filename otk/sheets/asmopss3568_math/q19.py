"""ข้อ 19 — The sum is 345 and 69 must be the only mode, so the days are 1, 2, 69, 69, 204 at the extreme: 203.

``check`` goes through the possible days."""
PARAMS = {'m': 69}
ANSWER = 203
VARIANTS = [{'m': 30}]


def solve(m=69):
    return 5 * m - (1 + 2 + m + m) - 1


def check(m=69):
    best = 0
    for a in range(1, m + 1):
        for b in range(a, m + 1):
            for c in range(m, (4 * m - a - b) // 2 + 1):
                days = [a, b, m, c, 4 * m - a - b - c]
                if all(days.count(m) > days.count(x) for x in days if x != m):
                    best = max(best, days[-1] - a)
    return best
