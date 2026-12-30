"""ข้อ 20 — Day 6 and day 10.

``check`` sorts the days; a is the 198 of day 6."""
PARAMS = {'a': 198}
ANSWER = 16
VARIANTS = [{'a': 178}]


def solve(a=198):
    t = (132, 127, 93, 105, 189, a, 83, 165, 140, 79, 106, 86, 97, 110)
    return t.index(max(t)) + 1 + t.index(min(t)) + 1


def check(a=198):
    t = (132, 127, 93, 105, 189, a, 83, 165, 140, 79, 106, 86, 97, 110)
    days = sorted(range(1, 15), key=lambda d: t[d - 1])
    return days[0] + days[-1]

