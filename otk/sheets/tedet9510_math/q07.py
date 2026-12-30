"""ข้อ 7 — 55 minutes: 40 and 50 fit.

``check`` works with clock times; e is the end of the break in minutes after 12."""
PARAMS = {'e': 40}
ANSWER = 2
VARIANTS = [{'e': 50}]


def solve(e=40):
    gap = 12 * 60 + e - (11 * 60 + 45)
    return sum(x <= gap for x in (60, 40, 65, 50, 70))


def check(e=40):
    count = 0
    for x in (60, 40, 65, 50, 70):
        h, m = divmod(11 * 60 + 45 + x, 60)
        count += (h, m) <= (12, e)
    return count

