"""ข้อ 10 — From 30 March 8:50 to 1 April 8:50 are 2 days, and 5 hours 20 minutes more. The answer is (days, hours, minutes).

``check`` goes in steps of ten minutes; m is the time of leaving in minutes."""
PARAMS = {'m': 850}
ANSWER = (2, 5, 20)
VARIANTS = [{'m': 410}]


def solve(m=850):
    t = 2 * 1440 + m - 530
    return (t // 1440, t % 1440 // 60, t % 60)


def check(m=850):
    nights = 2                                                # 30 to 31 March, 31 March to 1 April
    t, n = 530, 0
    while t != nights * 1440 + m:
        t, n = t + 10, n + 1
    h, rest = divmod(n * 10, 60)
    return (h // 24, h % 24, rest)

