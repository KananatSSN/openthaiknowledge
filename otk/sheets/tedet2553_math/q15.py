"""ข้อ 15 — It rained both by day and by night on 2 days; 40 − 12 days fit.

``check`` tries the numbers of days of each kind; d is the 40 days."""
PARAMS = {'d': 40}
ANSWER = 28
VARIANTS = [{'d': 44}]


def solve(d=40):
    both = 20 + 14 - 32
    return d - (14 - both)


def check(d=40):
    for both in range(15):
        day, night = 20 - both, 14 - both
        if both + day + night == 32:
            dry = d - 32
            return both + day + dry
    return None

