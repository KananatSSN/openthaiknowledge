"""ข้อ 14 — 66 = 60 + 6 (option 2).

The answer is (tens value, ones value), keeping a zero ones place as 0. ``check`` takes tens away one at a time."""

PARAMS = {'n': 66}
ANSWER = (60, 6)
VARIANTS = [{'n': 70}, {'n': 59}, {'n': 13}]


def solve(n=66):
    t, o = divmod(n, 10)
    return (t * 10, o)


def check(n=66):
    t = 0
    while n >= 10:
        n -= 10
        t += 10
    return (t, n)
