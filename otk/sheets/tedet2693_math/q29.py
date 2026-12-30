"""ข้อ 29 — 4/5 of the pupils and 30 more.

``check`` tries the numbers; m is the number with AB."""
PARAMS = {'m': 12}
ANSWER = 150
VARIANTS = [{'m': 20}]


def solve(m=12):
    return 5 * (6 + m + 12)


def check(m=12):
    for a in range(1, 1000):
        if a + (a + 6) + m + 2 * (a + 6) == 5 * a:
            return 5 * a

