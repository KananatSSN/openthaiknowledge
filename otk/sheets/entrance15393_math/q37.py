"""ข้อ 37 — Adding 1000 leaves the spread alone and doubling makes the variance 4 times as large.

``check`` works with a list of salaries."""
PARAMS = {'m': 2}                               # bonus = 1000 + m × salary
ANSWER = '3'
VARIANTS = [{'m': 1}]


def solve(m=2):
    return {2: '3', 1: '2'}[m]


def check(m=2):
    s = [9000, 11000, 12000, 20000]
    b = [1000 + m * x for x in s]

    def mean(v):
        return sum(v) / len(v)

    def var(v):
        return sum((x - mean(v)) ** 2 for x in v) / len(v)
    t = (mean(b) == 2 * mean(s), mean(b) == mean(s) + 1000, var(b) == 4 * var(s), var(b) == 2 * var(s))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
