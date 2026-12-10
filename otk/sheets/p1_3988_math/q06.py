"""ข้อ 6 — 18 = 10 + 8 is the expanded form (tens + ones) (option 3).

The answer is (tens value, ones value). ``check`` takes tens away one at a time."""

PARAMS = {'n': 18}
ANSWER = (10, 8)
VARIANTS = [{'n': 15}, {'n': 20}, {'n': 11}]


def solve(n=18):
    t, o = divmod(n, 10)
    return (t * 10, o)


def check(n=18):
    t = 0
    while n >= 10:
        n -= 10
        t += 10
    return (t, n)
