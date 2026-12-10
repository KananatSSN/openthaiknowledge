"""ข้อ 18 — 54 rows of 68 is 3,672 palms; 1,397 die, leaving 2,275 (option 4).

The answer is what is left. ``check`` counts row by row."""

PARAMS = {'rows': 54, 'per': 68, 'dead': 1397}
ANSWER = 2275
VARIANTS = [{'dead': 1500}, {'rows': 60}, {'rows': 25, 'per': 40, 'dead': 333}]


def solve(rows=54, per=68, dead=1397):
    return rows * per - dead


def check(rows=54, per=68, dead=1397):
    t = 0
    for _ in range(rows):
        t += per
    return t - dead
